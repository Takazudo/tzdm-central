"""Check individual drawings, joins and byte identity for the listed proposals.

The full-group acceptance gate remains prototype/shared/check.py --design D01.
"""
from importlib import import_module
from pathlib import Path
from collections import Counter

from prototype.shared.contract import decode, require, unique
from prototype.shared.groups import artifacts
from .fronts import adapter, panel

ROOT = Path(__file__).resolve().parent
verify = import_module("prototype.panel-tools.evidence").verify


def main():
    circuits = decode((ROOT.parent / "C01/records.json").read_text())
    designs = decode((ROOT / "records.json").read_text())
    unique((d["key"] for d in designs), "design")
    by_key = {c["key"]: c for c in circuits}
    count = 0
    for d in designs:
        key = d["key"]
        c = by_key[key]
        controls = c["controls"] + c["supplemental"]
        assignments = Counter(p["id"] for p in controls)
        lines = c["population"]["lines"]
        require(Counter(name for line in lines for name in line["controls"]) == assignments, key)
        for p in controls:
            line, = [item for item in lines if p["id"] in item["controls"]]
            require(p["instance"] in line["instances"], p["id"])
        artifacts(ROOT, d)
        history = decode((ROOT / d["width_history"]).read_text())
        for layout in d["layouts"]:
            name = layout["id"]
            hp, points, study = panel(key, name == "Play")
            require((hp, points, study) == (layout["hp"], layout["parts"], history[name]), key)
            require({x for path in study["signal"] for x in path} >= set(assignments), key)
            report = adapter.diagnose(c, hp, points, study)
            require(not report.warnings, f"{key} {name} legend coverage {report.warnings}")
        verify(ROOT, c, d)
        count += len(controls)
        print(key, len(controls), "front assignments, both layouts and eight drawings verified")
    print(len(designs), "of", len(circuits), "versions checked,", count, "assignments")
    print("Physical hold. Hardware tests NOT RUN.")


if __name__ == "__main__":
    main()
