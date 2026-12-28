"""Additional identity, pairing, guide and numbered artwork checks. Run as a module."""
import csv
import json
from copy import deepcopy

from prototype.shared.contract import digest
from prototype.site.check import advice
from .fronts import CIRCUITS, ROOT, SOURCE, panel
from .notes import NOTES
from .guide import compare
from .span import proof


def interfaces(circuit, rows):
    controls = {c["id"]: c for c in circuit["controls"]}
    assert len(controls) == len(rows) == len(circuit["controls"])
    assert set(controls) == {r["source"] for r in rows}
    lines = {}
    for line in circuit["population"]["lines"]:
        if not line["controls"]:
            continue
        assert line["board_role"] == "Front"
        assert len(line["controls"]) == line["qty"] == len(line["instances"])
        for ref in line["controls"]:
            assert ref not in lines
            lines[ref] = line
    assert controls.keys() == lines.keys()
    for row in rows:
        ref = row["source"]
        c = controls[ref]
        line = lines[ref]
        for field in ("label", "role", "priority", "function", "range", "normal", "load",
                      "lamp", "block", "instance"):
            assert (c[field] or "") == row[field], (ref, field)
        assert [row["up"], row["down"]] == (c["states"] or ["", ""])
        assert not c["centre_zero"] and c["instance"] in line["instances"]
        assert [row["mpn"], row["order_code"]] == [line["mpn"], line["order_code"]]
    return controls


def check(d, rows):
    key = d["key"]
    circuit = CIRCUITS[key]
    assert d["circuit_sha256"] == digest(circuit)
    controls = interfaces(circuit, rows)
    history = json.loads((ROOT/d["width_history"]).read_text())
    assert advice(ROOT/d["comparison"], d["selection_reason"]) == NOTES[key][3]
    fresh = deepcopy(d)
    assert compare(fresh) == (ROOT/d["comparison"]).read_text() and fresh == d
    assert d["selected"] == "Compact" and d["layouts"][0]["hp"] < d["layouts"][1]["hp"]
    for layout in d["layouts"]:
        mode = layout["id"]
        hp, points, intent = panel(key, mode == "Play")
        assert (hp, points, intent) == (layout["hp"], layout["parts"], history[mode])
        position = {p["control"]: p for p in points}
        assert position.keys() == controls.keys() and len(points) == len(position)
        ends = {path[i] for path in intent["signal"] for i in (0, -1)}
        assert ends == controls.keys()
        for p in points:
            name = p["control"]
            if name.startswith("t"):
                assert p["x"] == position["sV" + name[-1]]["x"]
        for a, b in intent["pairs"]:
            if a.startswith("s") and b.startswith("s"):
                assert position[a]["x"] == position[b]["x"]
        for track in intent["faders"]:
            p = position[track["control"]]
            assert controls[p["control"]]["lamp"]
            assert (track["high"], track["low"]) == ((1, 3) if p["rotation"] == 180 else (3, 1))
            assert (track["positive"], track["negative"], track["dummy"]) == ("B", "E", "L")
        if "kSPAN" in controls:
            assert intent["sectors"] == {"control": "kSPAN", "count": 3, "provisional": True}
            for kind, svg in proof(circuit, hp, points, intent):
                original = (ROOT/key/f"{mode}-span-{kind}.svg").read_bytes()
                assert svg.encode() == original == (ROOT/layout[kind]).read_bytes(), (key, mode, kind)
                assert svg.count("<desc>Provisional SPAN centres") == 1
            assert "Provisional SPAN" not in (ROOT/layout["cut"]).read_text()
    print(key, len(rows), "interfaces · two drawings and guide agree")


if __name__ == "__main__":
    designs = json.loads((ROOT/"records.json").read_text())
    with (SOURCE/"interfaces.csv").open(newline="") as f:
        source = list(csv.DictReader(f))
    assert list(CIRCUITS) == [d["key"] for d in designs]
    assert len(designs) == 15 and len(source) == 248
    for design in designs:
        check(design, [r for r in source if r["version"] == design["key"]])
