"""Audit C22 legends, ordered switch states, instances and reach witnesses."""
import csv
import json
from collections import Counter
from pathlib import Path

from prototype.shared.contract import require
from .fronts import adapter, panel

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent/"C22"


def main():
    with (SOURCE/"interfaces.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    manifest = {(r["version"], r["source"]): r for r in rows}
    circuits = {c["key"]: c for c in json.loads((SOURCE/"records.json").read_text())}
    designs = json.loads((ROOT/"records.json").read_text())
    require(len(rows) == len(manifest) == 286 and len(designs) == len(circuits) == 15, "scope")
    require({d["key"] for d in designs} == circuits.keys(), "coverage")
    for d in designs:
        key = d["key"]
        c = circuits[key]
        controls = c["controls"] + c["supplemental"]
        lines = c["population"]["lines"]
        ids = Counter(p["id"] for p in controls)
        require(ids == Counter(k for line in lines for k in line["controls"]), key)
        for p in controls:
            ref = p["id"]
            r = manifest.pop((key, ref))
            line, = [l for l in lines if ref in l["controls"]]
            require(p["instance"] in line["instances"] and line["qty"] == len(line["instances"]), ref)
            for field in "label role priority function range normal load block instance lamp".split():
                require((p[field] or "") == r[field], (key, ref, field))
            require(line["mpn"] == r["mpn"] and line["order_code"] == r["order_code"], ref)
            require(p["states"] == list(filter(None, (r["up"], r["down"]))), ref)
        guide = (ROOT/d["comparison"]).read_text()
        intent = json.loads((ROOT/d["width_history"]).read_text())
        for field in ("gesture", "reject_test", "selection_reason"):
            require(d[field] in guide, key)
        for layout in d["layouts"]:
            name = layout["id"]
            hp, points, t = panel(key, name == "Play")
            require((hp, points, t) == (layout["hp"], layout["parts"], intent[name]), key)
            require(layout["grouping"] in guide and layout["cable_path"] in guide, key)
            require({x for path in t["signal"] for x in path} >= ids.keys(), key)
            art, _ = adapter.build(c, hp, points, t)
            labels = adapter.art.labels(art)
            for p in controls:
                marks = [(q, y, s) for q, _, y, s, _ in labels if q.ref == p["id"]]
                require([s for _, _, s in marks] == [p["label"]] + p["states"], p["id"])
                if p["states"]:
                    require(marks[1][1] < marks[0][0].y < marks[2][1], p["id"])
                    # A 4 mm radius covers both nut corners and the 7.87 mm washer.
                    for q, x, y, text, size in labels:
                        glyph = adapter.art.text(x, y, text, size)
                        centre = marks[0][0]
                        require(glyph.distance(adapter.art.Point(centre.x, centre.y)) >= 4.05, q.ref)
            report = adapter.diagnose(c, hp, points, t)
            require(not report.warnings and not report.failures(), (key, name))
    require(not manifest, "unmapped interface")
    print("PASS 15 versions, 286 front instances, 30 paths and label sets, no straight-lead warnings")


if __name__ == "__main__":
    main()
