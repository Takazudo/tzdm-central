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
    require(len(designs) == 15 and set(by_key) == {d["key"] for d in designs}, "D01 coverage")
    count = 0
    switches = 0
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
        guide = (ROOT / d["comparison"]).read_text()
        for field in ("gesture", "reject_test"):
            require(d[field] in guide, f"{key} playing guide and {field} disagree")
        history = decode((ROOT / d["width_history"]).read_text())
        for layout in d["layouts"]:
            name = layout["id"]
            group = layout["grouping"]
            require(f"**{name}.** {group}" in guide, f"{key} {name} grouping")
            require(layout["reach"] == group + " " + d["reject_test"], f"{key} {name} reach")
            hp, points, study = panel(key, name == "Play")
            require((hp, points, study) == (layout["hp"], layout["parts"], history[name]), key)
            require({x for path in study["signal"] for x in path} >= set(assignments), key)
            front, _ = adapter.build(c, hp, points, study)
            labels = adapter.art.labels(front)
            for p in controls:
                marks = [(part, y, text) for part, _, y, text, _ in labels if part.ref == p["id"]]
                require(marks and marks[0][2] == p["label"], f"{key} {name} {p['id']} name")
                if p["role"] == "two-state toggle":
                    (_, upper, first), (_, lower, second) = marks[1:]
                    require(upper < marks[0][0].y < lower and [first, second] == p["states"],
                            f"{key} {name} {p['id']} open and grounded throws")
                    switches += 1
            report = adapter.diagnose(c, hp, points, study)
            require(not report.warnings, f"{key} {name} legend coverage {report.warnings}")
        verify(ROOT, c, d)
        count += len(controls)
        print(key, len(controls), "front assignments, both layouts and eight drawings verified")
    require(count == 199 and switches == 14, "D01 assignment and lever count")
    print(len(designs), "of", len(circuits), "versions checked,", count, "assignments")
    print("Physical hold. Hardware tests NOT RUN.")


if __name__ == "__main__":
    main()
