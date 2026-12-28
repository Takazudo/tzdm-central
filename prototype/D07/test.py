"""Compare the built fronts against the reviewed interfaces, quantities and study."""
from collections import Counter
from pathlib import Path
import json

from shapely.geometry import box

from prototype.shared.contract import require
from .fronts import adapter, panel
from .music import TRIALS

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent/"C07"
FINISH = dict(knobs="kb", black="i", red="o", rings="io", switchNut="t",
              switchRing="t", switchPost="t")
STATES = {"tHALF": ["NORM", "INV"], "tAC": ["DC", "AC"]}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_front(c, manifest):
    key = c["key"]
    parts = c["controls"]+c["supplemental"]
    ids = Counter(p["id"] for p in parts)
    lines = c["population"]["lines"]
    require(ids == Counter(p["id"] for p in manifest) ==
            Counter(k for line in lines for k in line["controls"]), key)
    for p in parts:
        ref = p["id"]
        entry, = [r for r in manifest if r["id"] == ref]
        line, = [r for r in lines if ref in r["controls"]]
        require(entry == dict(p, mpn=line["mpn"], code=line["order_code"]), (key, ref))
        require(p["instance"] in line["instances"] and
                len(line["controls"]) == line["qty"] == len(line["instances"]), ref)
        require(p["states"] == STATES.get(ref, []) and p["centre_zero"] == ref.startswith("b"), ref)
        require(bool(p["lamp"]) == ref.startswith("s"), ref)
    for name, kinds in FINISH.items():
        expected = {ref for ref in ids if ref[0] in kinds}
        accessories = [e for e in c["population"]["extras"] if e["id"] == name]
        require(len(accessories) == bool(expected), (key, name))
        if accessories:
            e, = accessories
            require(set(e["controls"]) == expected and e["qty"] == len(expected), name)
    return ids


def main():
    circuits = read(SOURCE/"records.json")
    manifest = read(SOURCE/"interfaces.json")
    designs = {d["key"]: d for d in read(ROOT/"records.json")}
    require(len(circuits) == len(designs) == 15 and manifest.keys() == designs.keys() == TRIALS.keys(), "scope")
    total = Counter()
    for c in circuits:
        key = c["key"]
        d = designs[key]
        ids = check_front(c, manifest[key])
        total.update(ref[0] for ref in ids)
        guide = (ROOT/d["comparison"]).read_text(encoding="utf-8")
        history = read(ROOT/d["width_history"])
        for field in ("gesture", "selection_reason", "reject_test"):
            require(d[field] in guide, (key, field))
        for layout in d["layouts"]:
            name = layout["id"]
            hp, pts, intent = panel(key, name == "Play")
            require((hp, pts, intent) == (layout["hp"], layout["parts"], history[name]), key)
            require(layout["grouping"] in guide and layout["cable_path"] in guide, key)
            require(ids.keys() <= {p for route in intent["signal"] for p in route}, key)
            report = adapter.diagnose(c, hp, pts, intent)
            require(not report.failures() and not report.warnings, (key, name, report.warnings))
            art, _ = adapter.build(c, hp, pts, intent)
            labels = adapter.art.labels(art)
            # Both the legend and the cable axis can move by 0.05 mm.
            leads = [box(j.x-2, j.y, j.x+2, art.h) for j in art.parts if j.kind in adapter.art.JACKS]
            ink = [adapter.art.text(x, y, s, size) for _, x, y, s, size in labels]
            distance = min(shape.distance(lead) for shape in ink for lead in leads)
            require(distance >= .1, (key, name, "lead-to-legend gap", distance))
            for p in c["controls"]:
                ref = p["id"]
                entries = [(q, y, s) for q, _, y, s, _ in labels if q.ref == ref]
                wanted = [p["label"]] + p["states"] + (["−", "+"] if p["centre_zero"] else [])
                require([s for _, _, s in entries] == wanted, (key, ref, wanted))
                if p["states"]:
                    toggle = entries[0][0]
                    require(entries[1][1] < toggle.y < entries[2][1], ref)
                    centre = adapter.art.Point(toggle.x, toggle.y)
                    for q, x, y, text, size in labels:
                        require(adapter.art.text(x, y, text, size).distance(centre) >= 4.05, q.ref)
    require(total == Counter(i=39, o=38, k=19, b=16, t=4, s=43), total)
    print(f"PASS {total.total()} roles with finishing sets, 30 path and label checks, no cable warnings")
    print(sum(len(d["rejections"]) for d in designs.values()), "narrower trials")


if __name__ == "__main__":
    main()
