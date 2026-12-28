"""Focused contract, contour and counterexample checks. Run with python3 -m prototype.D10.test."""
from collections import Counter
from copy import deepcopy
import json
from xml.etree import ElementTree

from .build import ROOT, SOURCE, check_front, digest
from .fronts import adapter, front
from .notes import MUSIC


def test():
    circuits = {c["key"]: c for c in json.loads((SOURCE/"records.json").read_text())}
    designs = {d["key"]: d for d in json.loads((ROOT/"records.json").read_text())}
    assert designs.keys() == circuits.keys() == MUSIC.keys()
    assert len({r["gesture"] for r in designs.values()}) == 15
    assert len({r["reject_test"] for r in designs.values()}) == 15
    assert Counter(x["id"][0] for c in circuits.values() for x in c["controls"]) == dict(
        s=53, i=49, o=33, k=16, b=12, t=3)
    assert sum(m["result"] < 0 for c in circuits.values() for m in c["calculations"]
               if m["subject"] == "Hot hold margin") == 12
    for key, d in designs.items():
        c = circuits[key]
        check_front(c)
        assert d["circuit_sha256"] == digest(c)
        assert d["gesture"] == MUSIC[key][0] and d["reject_test"] == MUSIC[key][2]
        page = (ROOT/d["comparison"]).read_text()
        assert all(text in page for text in MUSIC[key])
        study = json.loads((ROOT/d["width_history"]).read_text())
        assert [r["hp"] for r in d["rejections"]] == list(range(study["lower_hp"], d["layouts"][0]["hp"]))
        for layout in d["layouts"]:
            name = layout["id"]
            hp, points, intent = front(c, name=="Play")
            assert (hp, points, intent) == (layout["hp"], layout["parts"], study[name])
            assert not adapter.diagnose(c, hp, points, intent).warnings
            # One cut outline across four drawings. Three share the same print.
            cuts, ink = set(), set()
            for view in ("cut","visual_evidence","plugged","print"):
                svg = ElementTree.parse(ROOT/layout[view])
                cuts.add(svg.find(".//*[@id='metal']").get("d"))
                white = svg.find(".//*[@id='print']")
                if view=="cut":
                    assert white is None
                else:
                    ink.add(white.get("d"))
                if view=="print":
                    assert "h50" in svg.find(".//*[@id='reference']").get("d")
            assert len(cuts) == len(ink) == 1

    # Put the bridge plugs back in two straight rows and lose diagonal room.
    c = circuits["P048-B"]
    hp, points, intent = front(c, False)
    for p in points:
        if p["control"][0] in "io":
            p["y"] = 110 if p["y"] > 100 else 92
    bad = adapter.diagnose(c, hp, points, intent).limits["plug"]
    assert bad["actual_mm"] == -0.195 and bad["required_mm"] == 0.1

    # A displaced gate name must never mask the pressure input or tuning.
    c = circuits["P050-B"]
    hp, points, intent = front(c, False)
    next(p for p in points if p["control"]=="iTONGUE")["y"] = 88
    assert "label" in {m["check"] for m in adapter.diagnose(c, hp, points, intent).failures()}

    altered = deepcopy(circuits["P046-B"])
    next(x for x in altered["controls"] if x["id"]=="sPICK")["function"] = "Set burst gain"
    try:
        check_front(altered)
    except AssertionError:
        pass
    else:
        raise ValueError("wrong pickup role escaped the diagram check")
    print("PASS 166 roles, 30 drawing sets, twelve hot holds, straight-row, legend and pickup regressions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    test()
