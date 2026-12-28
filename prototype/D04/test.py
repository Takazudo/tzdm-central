"""Check both proposals against C04, including finishes and the musician's guide."""
import json
from collections import Counter
from pathlib import Path

from prototype.shared.contract import require, digest
from .fronts import adapter, panel
from .notes import MUSIC

ROOT = Path(__file__).parent
OWNER = ROOT.parent/"C04"
FITTINGS = dict(knobs="kb", black="i", red="o", rings="io", switchNut="t", switchRing="t", switchPost="t")
EXPECTED = {"C17590043":44, "C56407603":92, "C5830005":11, "C5440403":3, "C908280":9}


# Keep the controlled comparisons distinct from the later free-hand exercises.
STEPS = {
    "P016-A": ("second HIT at 200 ms", "Listen to the 240 ms stroke", "3.6–3.9 V",
               "LOSS lamp follows the ACC-driven wiper", "no immediate change at 200 ms"),
    "P016-B": ("300 ms", "RATIO at 0.5 and LOSS at 10%", "FLOOR to 30 ms",
               "TICK with LAST at 280 ms", "separate run"),
    "P018-A": ("LINE at 2.5 V", "SUB", "RESET", "ADD", "50 ms", "Release RESET",
               "at least 8 ms", "fresh A", "3.5 V", "lower LINE"),
    "P018-B": ("LEAK at minimum", "discharged", "20 ms apart", "hit two", "hit three",
               "separate run", "raise LEAK"),
}


def check_sequence(key, guide):
    rest = guide
    for phrase in STEPS.get(key, ()):
        _, found, rest = rest.partition(phrase)
        require(found, f"{key} missing or out of order: {phrase}")


def test():
    records = json.loads((ROOT/"records.json").read_text())
    circuits = json.loads((OWNER/"records.json").read_text())
    manifest = json.loads((OWNER/"interfaces.json").read_text())
    require(len(records) == len(circuits) == len(manifest) == 15, "version count")
    totals = Counter()
    for row, c in zip(records, circuits, strict=True):
        key = c["key"]
        require(row["key"] == key and row["circuit_sha256"] == digest(c), key)
        pop = c["population"]
        controls = {p["id"]: p for p in manifest[key]}
        require(len(controls) == len(c["controls"]) and not c["supplemental"], key)
        require(Counter(x for line in pop["lines"] for x in line["controls"]) == Counter(controls.keys()), key)
        for p in c["controls"]:
            line, = (l for l in pop["lines"] if p["id"] in l["controls"])
            require(line["qty"] == len(line["instances"]) and p["instance"] in line["instances"], p["id"])
            require(controls[p["id"]] == dict(p, mpn=line["mpn"], order_code=line["order_code"]), p["id"])
            totals[line["order_code"]] += 1
        extras = {x["id"]: x for x in pop["extras"] if x["category"] == "finish"}
        for item, letters in FITTINGS.items():
            ids = sorted(x for x in controls if x[0] in letters)
            extra = extras.pop(item, dict(qty=0, controls=[]))
            require(len(ids) == extra["qty"] and ids == sorted(extra["controls"]), key+" "+item)
        require(not extras, key+" unexpected finish")
        guide = (ROOT/row["comparison"]).read_text()
        check_sequence(key, guide)
        require(row["gesture"] == MUSIC[key][2] and row["reject_test"] == MUSIC[key][3], key+" cues")
        require(all(text in guide for text in (*MUSIC[key][:5], row["selection_reason"])), key+" guide")
        history = json.loads((ROOT/row["width_history"]).read_text())
        for layout in row["layouts"]:
            name = layout["id"]
            hp, points, study = panel(key, name == "Play")
            require((hp, points, study) == (layout["hp"], layout["parts"], history[name]), key+" placement")
            require(layout["grouping"] in guide and layout["cable_path"] in guide, key+" reading order")
            require(controls.keys() <= {k for path in study["signal"] for k in path}, key+" contour omission")
            face, _ = adapter.build(c, hp, points, study)
            labels = adapter.art.labels(face)
            nuts = adapter.art.nut_colours(face)
            for ref, p in controls.items():
                legends = [(y, text) for part, x, y, text, size in labels if part.ref == ref]
                require(legends[0][1] == p["label"], ref+" legend")
                if p["states"]:
                    y = next(pt["y"] for pt in points if pt["control"] == ref)
                    require(legends[1][0] < y < legends[2][0] and [t for _,t in legends[1:]] == p["states"], ref)
                if ref[0] in "io":
                    require(nuts[ref] == ((34,35,39) if ref[0] == "i" else (190,34,44)), ref+" nut")
                require(p["centre_zero"] == (ref == "bDEPTH"), ref+" detent")
            report = adapter.diagnose(c, hp, points, study)
            require(not report.failures() and not report.warnings, key+" "+name)
        print(key, len(controls), "roles and finishes, two fronts,", len(row["rejections"]), "rejections")
    require(totals == EXPECTED, "changed front mix")
    print("PASS", sum(totals.values()), "roles across alternatives. Physical hold.")


if __name__ == "__main__":
    test()
