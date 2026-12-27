"""Run with python3 -m prototype.D09.test alongside shared/check.py --design D09."""
import csv
import json
import re
from xml.etree import ElementTree

from .build import CIRCUITS, ROOT, VIEWS
from .fronts import adapter, front
from .playing import TAKES

MODELS = {
    "s": ("PTL30-10R0-103B2", "C17590043"),
    "k": ("PTV09A-4025F-B104", "C5830005"),
    "b": ("PTV09A-4225F-B103", "C5440403"),
    "t": ("2MS1T1B1M2QES-5", "C908280"),
    "i": ("HYCW-PJ301CM-146B", "C56407603"),
    "o": ("HYCW-PJ301CM-146B", "C56407603"),
}


def controls(c, manifest):
    key = c["key"]
    with (CIRCUITS / (key+".csv")).open(encoding="utf-8") as f:
        fitted = [r for r in csv.DictReader(f) if r["control"]]
    ids = {item["id"] for item in c["controls"]}
    assert len(fitted) == len(manifest) == len(ids) == len(c["controls"])
    assert {r["control"] for r in fitted} == ids
    for part in fitted:
        control = part["control"]
        role = control[0]
        item = next(x for x in c["controls"] if x["id"] == control)
        assert item["label"] == control[1:]
        assert item["instance"] == part["instance"]
        assert item["centre_zero"] == (role == "b")
        assert bool(item["lamp"]) == (role == "s")
        assert (part["mpn"], part["order_code"]) == MODELS[role]
        assert dict(item, mpn=part["mpn"], code=part["order_code"]) in manifest
    finish = {x["id"]: x for x in c["population"]["extras"]}
    for extra, kinds in (("knobs", "kb"), ("black", "i"), ("red", "o"), ("rings", "io"),
                         ("switchNut", "t"), ("switchRing", "t"), ("switchPost", "t")):
        group = {ref for ref in ids if ref[0] in kinds}
        if group:
            assert set(finish[extra]["controls"]) == group and finish[extra]["qty"] == len(group)
        else:
            assert extra not in finish
    return ids


def test():
    circuits = json.loads((CIRCUITS / "records.json").read_text())
    interfaces = json.loads((CIRCUITS / "interfaces.json").read_text())
    designs = json.loads((ROOT / "records.json").read_text())
    assert {d["key"] for d in designs} == TAKES.keys() == interfaces.keys()
    assert len(designs) == len({t.action for t in TAKES.values()}) == 15
    total = 0
    for c, d in zip(circuits, designs, strict=True):
        key = c["key"]
        assert d["key"] == key and d["reject_test"] == TAKES[key].reject
        ids = controls(c, interfaces[key])
        total += len(ids)
        history = json.loads((ROOT / d["width_history"]).read_text())
        text = (ROOT / d["comparison"]).read_text()
        assert all(f"| {label[1:]}" in text for label in ids)
        assert f"**Curation.** {TAKES[key].choice}" in text
        table = text.split("## Read the controls", 1)[1].split("## Calculated limits", 1)[0]
        for item in c["controls"]:
            assert f"| {item['role']} | {item['function']} |" in table
        if key.startswith("P041"):
            assert ("TRIG" in table) == ("iTRIG" in ids)
        if key.startswith("P043"):
            assert ("split" in table.lower()) == ("iSPLIT" in ids)
        compact, play = d["layouts"]
        assert d["selected"] == compact["id"] == "Compact" and compact["hp"] < play["hp"]
        assert [r["hp"] for r in d["rejections"]] == list(range(history["lower_hp"], compact["hp"]))
        if key == "P042-B":
            grip = next(m for m in compact["margins"] if m["check"] == "reach")
            assert grip["actual_mm"] >= 0.85
        for j, layout in enumerate(d["layouts"]):
            hp, points, intent = front(key, bool(j))
            assert hp == layout["hp"] and points == layout["parts"]
            assert intent == history[layout["id"]]
            assert ids <= {k for path in intent["signal"] for k in path}
            report = adapter.diagnose(c, hp, points, intent)
            assert not report.failures() and not report.warnings
            ports = sorted((p for p in points if p["control"][0] in "io"), key=lambda p: (p["y"], p["x"]))
            order = " → ".join(p["control"][1:] for p in ports)
            assert layout["cable_path"].endswith(order+".") and layout["cable_path"] in text
            for view in VIEWS:
                svg = ElementTree.parse(ROOT / layout[view])
                assert svg.getroot().get("height") == ("150mm" if view == "print" else "128.5mm")
                assert (svg.find(".//*[@id='print']") is None) == (view == "cut")
                if view == "print":
                    assert "h50" in svg.find(".//*[@id='reference']").get("d")
    for page in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)#]+)", page.read_text()):
            if not link.startswith("https://"):
                assert (page.parent / link).is_file(), (page, link)
    print(f"PASS {total} front instances, finish sets, 30 path and cable screens, 120 views and local links")


if __name__ == "__main__":
    test()
