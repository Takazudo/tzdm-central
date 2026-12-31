"""D evidence rejects changed joins, direction, wiring and occupied positions."""
from copy import deepcopy
from pathlib import Path
from prototype.shared.contract import decode,digest
from prototype.shared.designs import check_design
from prototype.C41.checks import reject
from .fronts import adapter


def distinct_geometry(entries):
    # Ignore names, reference assignments, electrical roles, HP and record order.
    seen={}
    for key,layouts in entries:
        for layout in layouts:
            label=(key,layout["id"])
            centres=sorted((p["x"],p["y"]) for p in layout["parts"])
            for other,prior in seen.items():
                if len(prior)!=len(centres):
                    continue
                distance=max(max(abs(x-u),abs(y-v)) for (x,y),(u,v) in zip(centres,prior))
                if distance < 5:
                    raise ValueError(f"{other} and {label} have matching or near-identical centres")
            seen[label]=centres
    return len(seen)


def geometry_regression(parent):
    entries={}
    for n in range(41,47):
        for row in decode((parent/f"D{n}"/"records.json").read_text()):
            entries[row["key"]]=row["layouts"]
    assert len(entries)==90 and distinct_geometry(entries.items())==180
    # Reproduce the repeated Core pair Q found, even after assigning fresh IDs.
    copy=deepcopy(entries["P212-Core"])
    for layout in copy:
        layout["parts"].reverse()
        for i,p in enumerate(layout["parts"]):
            p["control"]=f"replacement{i}"
    reject(distinct_geometry,[("P212-Core",entries["P212-Core"]),("P217-Core",copy)])
    for layout in copy:
        layout["parts"][0]["y"]+=1
    reject(distinct_geometry,[("P212-Core",entries["P212-Core"]),("P222-Core",copy)])
    print("D41–46 · 180 distinct physical layouts, 90 distinct pairs")


def verify(file):
    root=Path(file).resolve().parent
    if root.name=="D41":
        geometry_regression(root.parent)
    data=decode((root/"records.json").read_text())
    circuits=decode((root.parent/("C"+root.name[1:])/"records.json").read_text())
    assert len(data)==15
    for d,c in zip(data,circuits,strict=True):
        assert d["circuit_sha256"]==digest(c)
        check_design(d,c)
        reject(check_design,dict(d,circuit_sha256="0"*64),c)
        study=decode((root/d["width_history"]).read_text())
        for layout in d["layouts"]:
            intent=study[layout["id"]]
            points=deepcopy(layout["parts"])
            bad=deepcopy(intent)
            bad["faders"][0].update(high=1,low=3)
            reject(adapter.build,c,layout["hp"],points,bad)
            bad=deepcopy(intent)
            bad["signal"][0].reverse()
            reject(adapter.build,c,layout["hp"],points,bad)
            jacks=[p for p in points if p["control"][0] in "io"]
            jacks[0].update(x=jacks[1]["x"],y=jacks[1]["y"])
            assert any(m["check"]=="plug" for m in adapter.diagnose(c,layout["hp"],points,intent).failures())
            assert all(m["actual_mm"]>=m["required_mm"] for m in layout["margins"])
            for view in ("visual_evidence","cut","print","plugged"):
                assert (root/layout[view]).read_bytes().startswith(b"<svg")
    print(root.name,"15 joins, 30 fronts and 120 views. Fault mutations passed.")
