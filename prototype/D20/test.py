"""Reconcile both arrangements against the actual part and its printed role."""
from collections import Counter
from importlib import import_module
import json

from panels import panel_art
from prototype.shared.contract import catalog
from prototype.shared.groups import artifacts
from .build import ROOT
from .fronts import adapter, ladder, panel
from .notes import NOTES

generator_panel = import_module("prototype.panel-tools.render").generator_panel
verify = import_module("prototype.panel-tools.evidence").verify
JACK = ("HOAUC", "HYCW-PJ301CM-146B", "C56407603")
PARTS = {"i": JACK, "o": JACK, "s": ("Bourns", "PTL30-10R0-103B2", "C17590043"),
         "k": ("Bourns", "PTV09A-4025F-B104", "C5830005"),
         "b": ("Bourns", "PTV09A-4225F-B103", "C5440403"),
         "t": ("Dailywell", "2MS1T1B1M2QES-5", "C908280")}


def audit(c, identity):
    controls = {v["id"]: v for v in c["controls"]}
    assert set(controls) == set(identity["controls"]) and not c["supplemental"]
    lines = c["population"]["lines"]
    assert Counter(k for line in lines for k in line["controls"]) == Counter(controls.keys())
    for line in lines:
        for ref in line["controls"]:
            assert (line["manufacturer"], line["mpn"], line["order_code"]) == PARTS[ref[0]]
            assert line["qty"] == len(line["controls"]) and controls[ref]["instance"] in line["instances"]
    finish = {e["id"]: e for e in c["population"]["extras"]}
    for part, kinds in (("knobs", "kb"), ("black", "i"), ("red", "o"), ("rings", "io"),
                        ("switchNut", "t"), ("switchPost", "t"), ("switchRing", "t")):
        expected = {ref for ref in controls if ref[0] in kinds}
        entry = finish.get(part, {"qty": 0, "controls": []})
        assert entry["qty"] == len(expected) and set(entry["controls"]) == expected
    for play in (False, True):
        hp, points, intent = panel(c["key"], play)
        front, _ = adapter.build(c, hp, points, intent)
        if c["key"].startswith(("P097-", "P098-")):
            polarity = "tPHASE" if c["key"].startswith("P097-") else "tFLIP"
            assert controls[polarity]["states"] == ["NOR", "INV"]
        if c["key"] == "P097-B" and play:
            phase = next(p for p in points if p["control"] == "tPHASE")
            assert (phase["x"], phase["y"]) == (28, 92)
            # The state-legend screen can stop render() before it checks MAIN
            # against the full PHASE hardware. Exercise that check independently.
            errors = panel_art.check(generator_panel(front))
            assert not errors, errors
        ink = panel_art.labels(front)
        assert {p for route in front.signal for p in route} == set(controls)
        nuts = panel_art.nut_colours(front)
        for ref, ctl in controls.items():
            words = [t for part, _, _, t, _ in ink if part.ref == ref]
            expected = [ctl["label"], *ctl["states"]]
            if ref == "bFINE":
                expected.extend(["−", "+"])
            assert words == expected, (ref, words, expected)
            if ref[0] in "io":
                assert nuts[ref] == ((190, 34, 44) if ref[0] == "o" else (34, 35, 39))
        for p in intent["faders"]:
            assert (p["positive"], p["negative"], p["dummy"]) == ("B", "E", "L")
            assert {p["high"], p["low"]} == {1, 3}


def main():
    circuits = json.loads((ROOT.parent/"C20/records.json").read_text())
    designs = json.loads((ROOT/"records.json").read_text())
    by_key = {d["key"]: d for d in designs}
    _, identities = catalog()
    assert len(by_key) == len(designs)
    assert {c["key"] for c in circuits} == set(NOTES) and len(circuits) == 15
    failed = []
    for c in circuits:
        key = c["key"]
        audit(c, identities[key])
        if key not in by_key:
            failed.append(key)
            for play in (False, True):
                args = panel(key, play)
                print(key, args[0], "HP, missing proof", adapter.diagnose(c, *args).failures())
            continue
        d = by_key[key]
        artifacts(ROOT, d)
        verify(ROOT, c, d)
        history = json.loads((ROOT/d["width_history"]).read_text())
        for layout in d["layouts"]:
            name = layout["id"]
            assert panel(key, name == "Play") == (layout["hp"], layout["parts"], history[name])
            assert not adapter.diagnose(c, layout["hp"], layout["parts"], history[name]).warnings
            ladder(c, layout, history[name])
        assert d["gesture"] == NOTES[key].play and d["reject_test"] == NOTES[key].reject
        print(key, "both fronts, eight proofs and narrower trials verified")
    if failed or set(by_key) != set(NOTES):
        raise SystemExit(f"Incomplete D20, missing {failed}")
    print("15 interfaces, 30 panels and 120 drawings. Physical tests NOT RUN.")


if __name__ == "__main__":
    main()
