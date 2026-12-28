"""Run individual drawing checks before the mandatory whole-group gate."""
from collections import Counter
from importlib import import_module
from math import hypot

from prototype.shared.contract import decode, require, unique
from prototype.shared.groups import artifacts
from .build import CIRCUITS, ROOT
from .fronts import adapter, panel
from .notes import SCORES

verify = import_module("prototype.panel-tools.evidence").verify


def front(circuit, interfaces):
    key = circuit["key"]
    controls = circuit["controls"] + circuit["supplemental"]
    parts = circuit["population"]
    ids = unique((p["id"] for p in controls), key)
    require(Counter(x for line in parts["lines"] for x in line["controls"]) == Counter(ids), key)
    for p in controls:
        ref = p["id"]
        expected, = [item for item in interfaces if item["id"] == ref]
        require(all(expected[k] == v for k, v in p.items()), f"{key} {ref} interface")
        line, = [line for line in parts["lines"] if ref in line["controls"]]
        require(p["instance"] in line["instances"] and line["qty"] == len(line["controls"]),
                f"{key} {ref} quantity")
        require(line["mpn"] == expected["mpn"] and line["order_code"] == expected["code"], ref)
    for name, kinds in (("knobs", "kb"), ("black", "i"), ("red", "o"), ("rings", "io"),
                        ("switchNut", "t"), ("switchRing", "t"), ("switchPost", "t")):
        expected = {ref for ref in ids if ref[0] in kinds}
        extras = [x for x in parts["extras"] if x["id"] == name]
        require(sum(x["qty"] for x in extras) == len(expected) and
                {ref for x in extras for ref in x["controls"]} == expected, f"{key} {name}")
    return controls


def check_gesture(key, layout, study):
    if key.startswith("P029-"):
        expected = (8 if key == "P029-A" else 7) if layout["id"] == "Compact" else 14
        require(layout["hp"] == expected and ["tX3", "sGLIDE"] in study["pairs"],
                f"{key} division during glide")
    # Independently check the two extension gestures, including the Play
    # layout where EDGE still sets the maximum H4 span.
    if key not in ("P027-B", "P028-B"):
        return
    a, b, throw = ("sLENGTH", "tODD", 3.2) if key == "P027-B" else ("sH4", "kMARK", 0)
    require([a, b] in study["pairs"], f"{key} missing hand test")
    parts = {p["control"]: p for p in layout["parts"]}
    x, y = parts[a], parts[b]
    far = hypot(x["x"]-y["x"], abs(x["y"]-y["y"])+15.25+throw)
    require(far <= 105 and f"{a[1:]} and {b[1:]} span {far:.2f} mm" in layout["reach"] and
            f"leaving {105-far:.2f} mm" in layout["reach"], f"{key} paired span")


def check(circuit, design, controls):
    key = design["key"]
    artifacts(ROOT, design)
    study = decode((ROOT/design["width_history"]).read_text())
    guide = (ROOT/design["comparison"]).read_text()
    # The viewer reads only the introduction and takes the labelled recommendation.
    intro, boundary, _ = guide.partition("\n## Compare ")
    require(boundary and "](" not in intro and
            ("**Curation.** " + SCORES[key][3]) in intro.strip().split("\n\n"), f"{key} public guide")
    for field in ("gesture", "reject_test", "selection_reason"):
        require(design[field] in guide, f"{key} {field}")
    for layout in design["layouts"]:
        name = layout["id"]
        check_gesture(key, layout, study[name])
        hp, points, intent = panel(key, name == "Play")
        require((hp, points, intent) == (layout["hp"], layout["parts"], study[name]), key)
        require(layout["grouping"] in guide and layout["cable_path"] in guide, key)
        require(not adapter.diagnose(circuit, hp, points, intent).warnings, f"{key} cable over ink")
        trace = {x for route in intent["signal"] for x in route}
        drawing, _ = adapter.build(circuit, hp, points, intent)
        labels = adapter.art.labels(drawing)
        for p in controls:
            ref = p["id"]
            marks = [(y-part.y, text) for part, _, y, text, _ in labels if part.ref == ref]
            require(ref in trace and marks[0][1] == p["label"], f"{key} {ref} path or name")
            if p["states"]:
                require(marks[1][0] < 0 < marks[2][0] and [t for _, t in marks[1:]] == p["states"],
                        f"{key} {ref} switch polarity")
            if p["centre_zero"]:
                require([t for _, t in marks[1:]] == ["−", "+"], f"{key} {ref} zero marks")
    verify(ROOT, circuit, design)
    print(key, len(controls), "assignments, finishes, both arrangements and eight views agree", flush=True)


def main():
    interfaces = decode((ROOT.parent/"C06/interfaces.json").read_text())
    designs = decode((ROOT/"records.json").read_text())
    keys = unique((d["key"] for d in designs), "D06")
    circuits = {c["key"]: c for c in CIRCUITS}
    controls = {k: front(c, interfaces[k]) for k, c in circuits.items()}
    for d in designs:
        check(circuits[d["key"]], d, controls[d["key"]])
    require(keys == circuits.keys() and len(keys) == 15, f"Remaining fronts {sorted(circuits.keys()-keys)}")
    print("Physical hold. Hardware tests NOT RUN.")


if __name__ == "__main__":
    main()
