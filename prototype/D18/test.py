"""Audit the front guide, actual interfaces, control paths and drawing joins."""
import csv
import json
from collections import Counter
from xml.etree import ElementTree as ET

from prototype.shared.designs import check_design
from .build import ROOT, circuits
from .fronts import adapter, ladder, panel, widths
from .notes import NOTES


def audit(circuit, design, interface):
    key = circuit["key"]
    check_design(design, circuit)
    source = {r["id"]: r for r in interface}
    assert source.keys() == {x["id"] for x in circuit["controls"]}
    with (ROOT.parent / "C18" / f"{key}.csv").open(newline="", encoding="utf-8") as handle:
        fitted = [r for r in csv.DictReader(handle) if r["control"]]
    assert Counter(r["control"] for r in fitted) == Counter(source.keys())
    for part in fitted:
        role = source[part["control"]]
        assert (role["instance"], role["mpn"], role["code"], role["role"]) == (
            part["instance"], part["mpn"], part["order_code"], part["role"])
    for line in circuit["population"]["lines"]:
        if line["controls"]:
            assert len(line["controls"]) == line["qty"]
    guide = (ROOT / design["comparison"]).read_text(encoding="utf-8")
    assert all(note in guide for note in NOTES[key])
    assert design["gesture"] == NOTES[key][0] and design["reject_test"] == NOTES[key][2]
    history = json.loads((ROOT / design["width_history"]).read_text(encoding="utf-8"))
    for layout in design["layouts"]:
        mode = layout["id"]
        hp, placements, intent = panel(key, mode == "Play")
        assert (hp, placements, intent) == (layout["hp"], layout["parts"], history[mode])
        assert {x for path in intent["signal"] for x in path if x in source} == source.keys()
        assert all((s["high"], s["low"], s["positive"], s["negative"], s["dummy"]) ==
                   (3, 1, "B", "E", "L") for s in intent["faders"])
        report = adapter.diagnose(circuit, hp, placements, intent)
        assert not report.warnings and not report.failures()
        front, _ = adapter.build(circuit, hp, placements, intent)
        assert {part.ref for part in front.parts} == source.keys()
        for part in front.parts:
            r = source[part.ref]
            assert part.name == r["label"] == part.ref[1:]
            assert tuple(part.ends) == tuple(r["states"])
            assert part.bipolar == (part.ref in {"bTILT", "bBIAS"})
        for v in ("visual_evidence", "cut", "plugged", "print"):
            path = ROOT / layout[v]
            svg = ET.parse(path)
            assert path.name in guide
            if v == "print":
                assert svg.getroot().get("height") == "150mm"
                assert "h50" in svg.find(".//*[@id='reference']").get("d")
            else:
                assert float(svg.getroot().get("viewBox").split()[-1]) == 128.5
            assert (svg.find(".//*[@id='print']") is None) == (v == "cut")
        if mode == design["selected"]:
            assert ladder(circuit, layout, intent, history["trials"]) == (
                history["lower_hp"], design["rejections"])
    return len(source)


if __name__ == "__main__":
    designs = json.loads((ROOT / "records.json").read_text(encoding="utf-8"))
    interfaces = json.loads((ROOT.parent / "C18/interfaces.json").read_text(encoding="utf-8"))
    assert len(designs) == len(NOTES) == len(interfaces) == 15
    assert len({d["gesture"] for d in designs}) == len({d["reject_test"] for d in designs}) == 15
    total = sum(audit(c, d, interfaces[c["key"]]) for c, d in zip(circuits(), designs, strict=True))
    assert total == 144
    print("15 comparisons, 144 fitted front controls, 30 placement sets, 120 linked views. Hardware NOT RUN.")
    # Cross-check the other topology through the preferred width and below it.
    # A first physical screen is weaker than a generator and visual pass.
    for c, d in zip(circuits(), designs, strict=True):
        hp, p, t = panel(c["key"], True)
        floor = json.loads((ROOT / d["width_history"]).read_text())["lower_hp"]
        passing = []
        for n in range(floor, hp):
            reduced = [dict(x, x=round(x["x"] * widths.WIDTHS[n] / widths.WIDTHS[hp], 4)) for x in p]
            report = adapter.diagnose(c, n, reduced, t)
            if not report.failures() and not report.warnings:
                passing.append(n)
        assert all(n > d["layouts"][0]["hp"] for n in passing)
        print(c["key"], "additional Play pitches clearing initial screen (HP)", passing)
