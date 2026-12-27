"""Rebuild the two panel studies per option with python3 -m prototype.D08.build."""
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, evidence, renderer, surface, widths
from .notes import SCORES, INSTRUMENTS, LAMP_CHANGES, PATCH_NOTES

ROOT = Path(__file__).resolve().parent
CIRCUITS = ROOT.parent / "C08"
HOT = {"P037-B", "P038-Core", "P038-A", "P038-B", "P039-Core", "P039-A", "P040-A", "P040-B"}


def reconcile(circuit, interface, points, study):
    """Check physical counts, proposed sources and pin constraints across both owners."""
    key = circuit["key"]
    parts = circuit["population"]
    controls = {c["id"]: c for c in circuit["controls"]}
    needs = {n["id"]: n["terminals"] for n in parts["needs"]}
    fitted = {}
    require(interface["delta"] == circuit["delta"] and not circuit["supplemental"], key)
    for line in parts["lines"]:
        if line["controls"]:
            require(line["qty"] == len(line["controls"]) == len(line["instances"]), line["id"])
            for name in line["controls"]:
                require(name not in fitted and controls[name]["instance"] in line["instances"], name)
                fitted[name] = line
    require(len(points) == len(fitted) == len(interface["controls"]), key)
    require({p["control"] for p in points} == set(fitted) == set(controls), key)
    require(set(controls) <= {t for path in study["signal"] for t in path}, key + " missing trace")
    for panel in interface["controls"]:
        name = panel["id"]
        c = controls[name]
        line = fitted[name]
        require(panel == dict(c, proposed_part=line["mpn"], order_code=line["order_code"]), name)
        require(c["label"] == name[1:] and c["centre_zero"] == name.startswith("b"), name)
        if name.startswith("s"):
            pins = needs[c["instance"]]
            track = next(t for t in study["faders"] if t["control"] == name)
            require(all(piece in pins for piece in ["2 wiper", "B anode", "E cathode", "L "]), name)
            if "1 low" in pins:
                require(track["low"] == 1 and track["high"] == 3, name + " reversed audio")
            else:
                require("lower ground, upper +REF" in pins, name + " unexpected ends")
    require(study["faders"] == adapter.tracks(points), key + " track or lamp mismatch")


def write_json(file, data):
    file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def measurement(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def cable_path(points):
    """Describe the vertical projection of the fitted cords at the lower edge."""
    jacks = sorted((p for p in points if p["control"][0] in "io"), key=lambda p: p["x"])
    require(len(set(j["x"] for j in jacks)) == len(jacks), "coincident cord axes need review")
    order = [j["control"][1:] for j in jacks]
    routes = []
    for index, jack in enumerate(jacks):
        if jack["control"][0] != "i" or jack["y"] == max(j["y"] for j in jacks):
            continue
        left = [j["control"][1:] for j in jacks[:index] if j["y"] > jack["y"]]
        right = [j["control"][1:] for j in jacks[index+1:] if j["y"] > jack["y"]]
        if left and right:
            where = f"between {left[-1]} and {right[0]}"
        elif left:
            where = "right of " + left[-1]
        else:
            where = "left of " + right[0]
        routes.append(f"Drop {order[index]} {where}.")
    return " ".join(routes + ["Read the straight leads from left to right — " + ", ".join(order) + "."])


def compare(circuit, interface):
    key = circuit["key"]
    family, variant = key.split("-")
    instrument, score = INSTRUMENTS[family], SCORES[key]
    sketch = instrument.sketches[("Core", "A", "B").index(variant)]
    target = ROOT / key
    target.mkdir(exist_ok=True)
    layouts, history, trials = [], {"trials": []}, {}
    for name in ("Compact", "Play"):
        hp, points, intent = surface(key, name)
        reconcile(circuit, interface, points, intent)
        report = adapter.diagnose(circuit, hp, points, intent)
        require(not report.warnings, key + " covered legend " + str(report.warnings))
        margins, files = renderer.render(circuit, hp, points, intent)
        history[name] = intent
        paths = {kind: f"{key}/{name}-{kind}.svg" for kind in files}
        for kind, svg in files.items():
            (ROOT / paths[kind]).write_bytes(svg.encode())
        reach = getattr(score, name.lower())
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
                      height_mm=128.5, grouping=getattr(instrument, name.lower()),
                      cable_path=cable_path(points), reach=reach + " " + score.reject,
                      parts=points, margins=margins, generator_errors=[], **paths, **{"pass": True})
        layouts.append(layout)
        lower, trials[name] = evidence.ladder(circuit, layout, intent)
        history["lower_hp"] = lower

    selected = "Play" if key == "P037-B" else "Compact"
    hp = min(x["hp"] for x in layouts)
    reason = ("At equal width, give LOCK its own lane beside the matched edge inputs."
              if selected == "Play" else instrument.trade)
    reason = f"{selected} at {hp} HP saves {sketch-hp} HP against the {sketch} HP sketch. " + reason
    design = {field: circuit[field] for field in ("key", "family", "version", "scope", "hold", "tests")}
    design.update(circuit_sha256=digest(circuit), gesture=score.gesture + " " + score.listen,
                  reject_test=score.reject, selected=selected, selection_reason=reason, layouts=layouts,
                  rejections=trials[selected], comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    write_json(target / "study.json", history)
    evidence.distinct(circuit, layouts)
    text = [f"# {instrument.name} · {key}", "", "**Physical hold · hardware and hand tests NOT RUN.**",
            "", f"[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/{key}.md) · "
            f"[Parts](../../C08/{key}-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)",
            "", "## Try this phrase", "", PATCH_NOTES.get(key, circuit["patch"]), "", score.gesture, "", score.listen,
            "", "**Watch the lamps.** " + (instrument.lamps + " " + LAMP_CHANGES.get(key, "")).strip(), "", "**Try to disprove it.** " + score.reject,
            "", "**Curation.** " + score.verdict, ""]
    if key in HOT:
        text += ["**Power hold.** Exceeds the 96 mA hot screen." +
                 (" Also exceeds 120 mA." if family == "P038" else "") + " See the [rail budget](../../C08/README.md).", ""]
    text += ["## Choose a panel", "", reason, "",
             "Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, "
             "each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.",
             "", "| Compact | Play |", "| --- | --- |",
             "| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |", ""]
    for layout in layouts:
        name = layout["id"]
        pairs = ", ".join(" + ".join(p[1:] for p in pair) for pair in history[name]["pairs"])
        text += [f"### {name} · {layout['hp']} HP · {layout['width_mm']} mm", "",
                 layout["grouping"] + ". " + getattr(score, name.lower()), "",
                 f"Try together — {pairs}.", "", layout["cable_path"], "",
                 f"[Bare]({name}-visual_evidence.svg) · [Cutouts]({name}-cut.svg) · "
                 f"[Plugged]({name}-plugged.svg) · [Scale print]({name}-print.svg)", "",
                 "No generator errors or legend intersections with straight Ø4 leads. "
                 "Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.", ""]
    text += ["## Compare clearances", "", "Each cell gives the limiting pair and actual / required mm. "
             "Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).", "",
             "| Screen | Compact | Play |", "| --- | --- | --- |"]
    limits = [{m["check"]: measurement(m) for m in l["margins"]} for l in layouts]
    for check in sorted(set(limits[0]) | set(limits[1])):
        text.append(f"| {check} | {limits[0].get(check, 'No such pair')} | {limits[1].get(check, 'No such pair')} |")
    text += ["", "## Narrower trials", "",
             f"Body area alone rules out widths below {lower} HP with 109.8 mm support height and 0.1 mm side insets. "
             "For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. "
             "Only that arrangement fails. Other groupings remain possible. All dimensions in mm. "
             "[Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).", "",
             "| Bank | HP | Width | Failed screen | Limiting pair · actual / required |",
             "| --- | --- | --- | --- | --- |"]
    for name, failures in trials.items():
        for trial in failures:
            size, limit = trial["hp"], trial["limit"]
            text.append(f"| {name} | {size} | {widths.WIDTHS[size]} | {limit['check']} | {measurement(limit)} |")
    text += ["", "## Front register", "",
             "Quantities are for one option. The same legend and circuit instance serve both arrangements. "
             "Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.", "",
             "| ID | Legend | Function | Compact | Play | Fitted instance |",
             "| --- | --- | --- | --- | --- | --- |"]
    for c in circuit["controls"]:
        name = c["id"]
        label = c["label"] + (" · " + " → ".join(c["states"]) if c["states"] else "")
        points = [next(p for p in l["parts"] if p["control"] == name) for l in layouts]
        locations = " | ".join(f"{p['x']}, {p['y']}" for p in points)
        text.append(f"| {name} | {label} | {c['function']} | {locations} | {c['instance']} |")
    (target / "README.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    return design


def build():
    circuits = json.loads((CIRCUITS / "records.json").read_text())
    interfaces = json.loads((CIRCUITS / "interfaces.json").read_text())
    require({c["key"] for c in circuits} == SCORES.keys() == interfaces.keys(), "option set")
    designs = []
    for c in circuits:
        designs.append(compare(c, interfaces[c["key"]]))
        print(c["key"], designs[-1]["selection_reason"], flush=True)
    write_json(ROOT / "records.json", designs)


if __name__ == "__main__":
    build()
