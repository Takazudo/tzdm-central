"""Check front identity, reach witnesses, drawing roles and issue-specific traps."""
import json
from collections import Counter
from xml.etree import ElementTree as ET

from .build import CIRCUITS, ROOT, VIEWS, digest
from .fronts import REVISED, adapter, initial_bank, ladder, panel
from .playing import PLAY

CODES = dict(s="C17590043", b="C5440403", k="C5830005", t="C908280",
             i="C56407603", o="C56407603")
SWITCHES = {"tLEAD": ["A", "B"], "tOFF": ["ON", "OFF"], "tTURN": ["MAN", "AUTO"]}


def compare_trials(circuits):
    """Replay the first 60 misses. Moving controls can rescue a failed width."""
    original = json.loads((ROOT/"initial-trials.json").read_text())
    assert digest(original) == "b2c0f2e48bf3f0cf18fc230ac9d96766e0c638238ffc17423ad741c94abcdb3e"
    assert sum(len(t["rejections"]) for t in original.values()) == 60
    assert original.keys() == circuits.keys()
    assert REVISED == {"P058-Core", "P058-A", "P058-B", "P060-A", "P060-B"}
    for key, c in circuits.items():
        old = original[key]
        assert initial_bank(key, False) == (old["hp"], old["parts"], old["intent"])
        assert ladder(c, old, old["intent"]) == (old["lower_hp"], old["rejections"])
        if key not in REVISED:
            continue
        hp, parts, intent = panel(key, False)
        assert hp == old["hp"] - 1 == old["rejections"][-1]["hp"]
        assert intent["signal"] == old["intent"]["signal"]
        assert intent["pairs"] == old["intent"]["pairs"]
        assert intent["faders"] == old["intent"]["faders"]
        assert {(p["control"], p["group"]) for p in parts} == {
            (p["control"], p["group"]) for p in old["parts"]}
        report = adapter.diagnose(c, hp, parts, intent)
        assert not report.failures() and not report.warnings
        if key == "P058-B":
            from shapely.geometry import box
            from panels import panel_art as art
            candidate, _ = adapter.build(c, hp, parts, intent)
            oppose = next(p for p in parts if p["control"] == "iOPPOSE")
            lead = box(oppose["x"]-2, oppose["y"], oppose["x"]+2, 128.5)
            legend = next(art.text(x, y, text, size)
                          for part, x, y, text, size in art.labels(candidate) if part.ref == "oPASS")
            assert round(legend.distance(lead), 3) == 0.298
            assert report.limits["plug"]["actual_mm"] == 0.12
    print("Replayed 60 original contractions and 5 narrower alternatives")


def check():
    manifest = json.loads(CIRCUITS.with_name("interfaces.json").read_text())
    circuits = {c["key"]: c for c in json.loads(CIRCUITS.read_text())}
    rows = json.loads((ROOT/"records.json").read_text())
    assert len(rows) == len(PLAY) == 15
    assert {r["key"] for r in rows} == circuits.keys() == manifest.keys() == PLAY.keys()
    compare_trials(circuits)
    assert sum(len(r['rejections']) for r in rows) == 55
    counts = Counter()
    for row in rows:
        key = row["key"]
        c = circuits[key]
        assert not c["supplemental"] and row["circuit_sha256"] == digest(c)
        lines = {cid: l for l in c["population"]["lines"] for cid in l["controls"]}
        ids = {x["id"] for x in c["controls"]}
        assert set(lines) == ids
        diagram = (CIRCUITS.parent/f"{key}.md").read_text().split("flowchart LR")[1].split("```")[0]
        controls = []
        for ctl in c["controls"]:
            cid = ctl["id"]
            line = lines[cid]
            counts[cid[0]] += 1
            assert ctl["label"] == cid[1:] and cid[1:] in diagram
            assert ctl["centre_zero"] == (cid[0] == "b")
            assert ctl["states"] == SWITCHES.get(cid, [])
            assert (ctl["lamp"] is not None) == (cid[0] == "s")
            assert line["qty"] == len(line["controls"]) == len(line["instances"])
            assert ctl["instance"] in line["instances"]
            assert line["order_code"] == CODES[cid[0]]
            controls.append(dict(ctl, code=line["order_code"], mpn=line["mpn"]))
        assert controls == manifest[key]
        history = json.loads((ROOT/row["width_history"]).read_text())
        assert [r["hp"] for r in row["rejections"]] == list(range(history["lower_hp"], row["layouts"][0]["hp"]))
        assert row["selected"] == "Compact"
        guide = (ROOT/row["comparison"]).read_text()
        assert all(note in guide for note in PLAY[key])
        for i, layout in enumerate(row["layouts"]):
            hp, parts, intent = panel(key, bool(i))
            assert (hp, parts, intent) == (layout["hp"], layout["parts"], history[layout["id"]])
            assert ids == {cid for path in intent["signal"] for cid in path if cid in ids}
            report = adapter.diagnose(c, hp, parts, intent)
            assert not report.warnings and not report.failures(), key
            for kind in VIEWS:
                svg = ET.parse(ROOT/layout[kind]).getroot()
                tags = {x.get("id") for x in svg.iter()}
                assert "metal" in tags and ("print" in tags) == (kind != "cut")
                assert ("reference" in tags) == (kind == "print")
                if kind == "plugged":
                    assert sorted(x.text for x in svg.iter() if x.tag.endswith("}title") and not x.text.startswith("tzdm-")) == sorted(x[1:] for x in ids)
        if key == "P059-B":
            assert "sOPEN" not in ids and {"sRATE", "sSPAN"} <= ids
            assert ["sSPAN", "path", "oRAMP"] in history["Play"]["signal"]
    assert counts.total() == 153
    print("15 C12 manifests and diagrams, 30 front arrangements, 120 SVGs", dict(counts))


if __name__ == "__main__":
    check()
