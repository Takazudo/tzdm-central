"""Cross-check the accepted circuit manifest, front quantities and signal coverage."""
from collections import Counter
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, arrange

ROOT = Path(__file__).resolve().parent
OWNER = ROOT.parent/"C11"


def main():
    designs = json.loads((ROOT/"records.json").read_text())
    circuits = {c["key"]: c for c in json.loads((OWNER/"records.json").read_text())}
    manifest = json.loads((OWNER/"interfaces.json").read_text())
    require(len(designs) == len(circuits) == len(manifest) == 15, "scope")
    total = 0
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
        history = json.loads((ROOT/design["width_history"]).read_text())
        for layout in design["layouts"]:
            name = layout["id"]
            hp, parts, intent = arrange(key, name=="Play")
            require((hp, parts, intent)==(layout["hp"], layout["parts"], history[name]), key+name)
            require(Counter(p["control"] for p in parts)==ids, key)
            mapped = {x for path in intent["signal"] for x in path if x in ids}
            require(mapped == set(ids), f"{key} untraced {set(ids)-mapped}")
            report = adapter.diagnose(circuit, hp, parts, intent)
            require(not report.failures() and not report.warnings, key+name)
        print(key, len(ids), "controls, paths, quantities, legends, reach and cable coverage OK")
    require(total==153 and not circuits and not manifest, "incomplete interface audit")


if __name__ == "__main__":
    main()
