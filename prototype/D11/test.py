"""Cross-check the accepted circuit manifest, front quantities and signal coverage."""
from collections import Counter
import json
from math import log
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, arrange

ROOT = Path(__file__).resolve().parent
OWNER = ROOT.parent/"C11"


def check_drape(key, layout, guide):
    """Project each straight upper lead against each lower plug, independent of label ink."""
    plugs = [p for p in layout["parts"] if p["control"][0] in "io"]
    overlaps = [7 - abs(a["x"] - b["x"]) for a in plugs for b in plugs
                if a["y"] < b["y"] and abs(a["x"] - b["x"]) < 7]
    if overlaps:
        text = layout["cable_path"]
        require(text in guide and f"{max(overlaps):.2f} mm" in text and
                "unverified" in text and "outward" in text and "insertion order" in text,
                f"{key} {layout['id']} missing projected cable hold")
    return len(overlaps)


def main():
    designs = json.loads((ROOT/"records.json").read_text())
    circuits = {c["key"]: c for c in json.loads((OWNER/"records.json").read_text())}
    manifest = json.loads((OWNER/"interfaces.json").read_text())
    require(len(designs) == len(circuits) == len(manifest) == 15, "scope")
    total = 0
    crossings = {}
    for design in designs:
        key = design["key"]
        circuit = circuits.pop(key)
        require(digest(circuit) == design["circuit_sha256"], key)
        controls = circuit["controls"]
        require(not circuit["supplemental"], "unexpected extra hardware")
        ids = Counter(c["id"] for c in controls)
        total += len(controls)
        lines = [line for line in circuit["population"]["lines"] if line["controls"]]
        require(ids == Counter(cid for line in lines for cid in line["controls"]), key)
        witness = []
        for control in controls:
            cid = control["id"]
            line, = [line for line in lines if cid in line["controls"]]
            require(control["instance"] in line["instances"], cid)
            require(line["qty"] == len(line["instances"]) == len(line["controls"]), cid)
            require(control["label"] == cid[1:] and control["centre_zero"] == (cid[0]=="b"), cid)
            witness.append(dict(control, mpn=line["mpn"], code=line["order_code"]))
        require(manifest.pop(key)==witness, f"{key} front role, signal, lamp or part mismatch")
        guide = (ROOT/design["comparison"]).read_text().split("## Compare ", 1)[0]
        if key == "P055-Core":
            # C11 ideal rest, minimum SPEED and zero external contribution.
            start, end = (-log(1 - (3*q + 10)/35) for q in (0, 5))
            patch = design["gesture"]
            require(patch in guide and "SPEED to minimum" in patch and "PACE unpatched" in patch
                    and f"model predicts about {end-start:.3f} s" in patch, "P055 timing example")
        history = json.loads((ROOT/design["width_history"]).read_text())
        for layout in design["layouts"]:
            name = layout["id"]
            count = check_drape(key, layout, guide)
            if count:
                crossings[key, name] = count
            hp, parts, intent = arrange(key, name=="Play")
            require((hp, parts, intent)==(layout["hp"], layout["parts"], history[name]), key+name)
            require(Counter(p["control"] for p in parts)==ids, key)
            mapped = {x for path in intent["signal"] for x in path if x in ids}
            require(mapped == set(ids), f"{key} untraced {set(ids)-mapped}")
            report = adapter.diagnose(circuit, hp, parts, intent)
            require(not report.failures() and not report.warnings, key+name)
        print(key, len(ids), "controls, paths, quantities, legends, reach and cable legend checks OK")
    require(crossings == {("P051-Core", "Compact"): 4, ("P051-A", "Compact"): 5,
                          ("P052-A", "Compact"): 4, ("P052-B", "Compact"): 4},
            "review changed cable projections")
    print("17 projected cable/plug overlaps on four Compact fronts. Outward clearance and insertion unverified.")
    require(total==153 and not circuits and not manifest, "incomplete interface audit")


if __name__ == "__main__":
    main()
