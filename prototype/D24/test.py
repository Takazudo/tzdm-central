"""Check C24 identities, front counts, physical assignments and marked proofs."""
import csv
import json
from collections import Counter
from .build import ROOT, SOURCE
from .fronts import adapter, panel, widths
from .scale import proofs
from prototype.shared.contract import require


def table(name):
    with (SOURCE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    manifest = table("interfaces.csv")
    lookup = {(r["key"], r["id"]): r for r in manifest}
    circuits = json.loads((SOURCE / "records.json").read_text())
    designs = json.loads((ROOT / "records.json").read_text())
    require(len(manifest) == len(lookup) == 233 and len(designs) == len(circuits) == 15, "coverage")
    require(sum(c["population"]["fitted"] for c in circuits) == 3240, "C24 fitted instances")
    for c, design in zip(circuits, designs, strict=True):
        key = c["key"]
        controls = c["controls"] + c["supplemental"]
        ids = Counter(p["id"] for p in controls)
        lines = c["population"]["lines"]
        front = [r for r in table(key+".csv") if r["control"]]
        require(ids == Counter(r["control"] for r in front) ==
                Counter(k for line in lines for k in line["controls"]), key)
        for control in controls:
            ref = control["id"]
            interface = lookup.pop((key, ref))
            part, = [r for r in front if r["control"] == ref]
            line, = [l for l in lines if ref in l["controls"]]
            require(control["instance"] == part["instance"] in line["instances"], ref)
            require(int(part["group_qty"]) == line["qty"] == len(line["instances"]), ref)
            for field in "label role reason priority function range normal load block instance lamp".split():
                require((control[field] or "") == interface[field], (key, ref, field))
            require(interface["states"] == " / ".join(control["states"]), ref)
            require(not control["centre_zero"] and interface["centre_zero"] == "False", ref)
            for field in ("manufacturer", "mpn", "order_code"):
                require(line[field] == part[field] == interface[field], ref)
            require(part["package"] == line["package"] and line["assembly"] == "unresolved", ref)
        history = json.loads((ROOT / design["width_history"]).read_text())
        guide = (ROOT / design["comparison"]).read_text()
        require(all(design[k] in guide for k in ("gesture", "selection_reason", "reject_test")), key)
        for layout in design["layouts"]:
            name = layout["id"]
            hp, points, intent = panel(key, name == "Play")
            require((hp, points, intent) == (layout["hp"], layout["parts"], history[name]), key)
            # A valid block alone is insufficient. Match the control's own signal.
            for path in intent["signal"]:
                for ref, block, start in ((path[0], path[1], True), (path[-1], path[-2], False)):
                    source, destination = ("hands", block) if start else (block, "send")
                    require(any(e["source"] == source and e["destination"] == destination
                                and e["signal"] == ref[1:] for e in c["diagram"]["edges"]), (key, ref))
            require(set(ids) <= {k for path in intent["signal"] for k in path}, key)
            require(not adapter.diagnose(c, hp, points, intent).warnings, key)
            p, _ = adapter.build(c, hp, points, intent)
            for control in controls:
                part = p[control["id"]]
                require(part.name == control["label"] and list(part.ends) == control["states"], key)
            if key == "P120-B":
                require(["iDEFER", "path", "time", "oUP"] in intent["signal"], "presence sense")
            if key.startswith("P117-"):
                require(intent.get("sectors") == dict(bank="REP", count=5, lean=key == "P117-A",
                                                      provisional=True), (key, name, "scale"))
                if name == "Compact":
                    # The measured ink and hand are independent reasons to reject this trial.
                    narrow = [dict(pt, x=round(pt["x"] * widths.WIDTHS[11] / p.w, 4)) for pt in points]
                    failures = adapter.diagnose(c, 11, narrow, intent).failures()
                    require({"sector-edge", "reach"} <= {m["check"] for m in failures}, key)
                for view, svg in proofs(c, hp, points, intent):
                    file = f"{name}-marked-{view}.svg"
                    require(file in guide and (ROOT/key/file).read_bytes() ==
                            (ROOT/layout[view]).read_bytes() == svg.encode(), file)
            else:
                require("sectors" not in intent, (key, "unexpected scale"))
    require(not lookup, "unmatched interfaces")
    print("PASS · 233 C24 controls, 3240 fitted instances, 30 fronts, 18 standard views match proofs · physical hold")


if __name__ == "__main__":
    main()
