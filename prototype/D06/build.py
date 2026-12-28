"""Render and document both alternatives. Run from the root with -m prototype.D06.build."""
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, panel, widths, render, ladder

ROOT = Path(__file__).resolve().parent
CIRCUITS = json.loads((ROOT.parent / "C06/records.json").read_text())
VIEWS = {"visual_evidence": "Bare", "cut": "Cut", "plugged": "Plugged", "print": "1:1"}


def save(file, data):
    file.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def draw(circuit):
    key = circuit["key"]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    layouts, history = [], {"trials": []}
    for name in ("Compact", "Play"):
        hp, pts, intent = panel(key, name == "Play")
        history[name] = intent
        report = adapter.diagnose(circuit, hp, pts, intent)
        require(not report.warnings, f"{key} {name}: {report.warnings}")
        margins, images = render(circuit, hp, pts, intent)
        layout = dict(id=name, hp=hp, parts=pts, margins=margins, generator_errors=[],
                      width_mm=widths.WIDTHS[hp], width_source=widths.source(hp), height_mm=128.5)
        layout["pass"] = True
        for view, image in images.items():
            path = folder/f"{name}-{view}.svg"
            path.write_bytes(image.encode())
            layout[view] = path.relative_to(ROOT).as_posix()
        layouts.append(layout)
    history["lower_hp"], rejected = ladder(circuit, layouts[0], history["Compact"])
    save(folder/"study.json", history)
    print(key, "checked both fronts", flush=True)
    return dict(key=key, scope="proposal", version=1, tests="NOT RUN", hold=True,
                family=circuit["family"], circuit_sha256=digest(circuit), selected="Compact",
                layouts=layouts, rejections=rejected, comparison=key+"/README.md",
                width_history=key+"/study.json")


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def paired_reach(circuit, layout):
    # The summary reports only the most distant pair. Check the added hand
    # movement separately even when another stroke sets the overall limit.
    pair = {"P027-B": ["sLENGTH", "tODD"], "P028-B": ["sH4", "kMARK"]}.get(circuit["key"])
    if circuit["key"].startswith("P029-"):
        pair = ["tX3", "sGLIDE"]
    if not pair:
        return ""
    hp, points, study = panel(circuit["key"], layout["id"] == "Play")
    require(pair in study["pairs"], f"{circuit['key']} missing {pair}")
    report = adapter.diagnose(circuit, hp, points, dict(study, pairs=[pair]))
    room = report.limits["span"]["actual_mm"]
    require(room >= 0, f"{circuit['key']} excessive span")
    return (f"{pair[0][1:]} and {pair[1][1:]} span {105-room:.2f} mm at opposite stops, "
            f"leaving {room:.2f} mm within the proposed 105 mm reach.")


def describe(circuit, design):
    from .notes import FAMILIES, SCORES
    key = circuit["key"]
    model, variant = key.split("-")
    title, widths_before, compact, play, cue, risk = FAMILIES[model]
    patch, benefit, reject, advice, first, second = SCORES[key]
    sketch = widths_before[("Core", "A", "B").index(variant)]
    small, large = design["layouts"]
    hp = small["hp"]
    choice = (f"Prefer Compact at {hp} HP. It saves {large['hp']-hp} HP against Play and "
              f"{sketch-hp} HP against the {sketch} HP sketch. "+{
                  "P026": "The paired ratio strokes stay adjacent and the lever clears their crossing path.",
                  "P027": "Both tuning knobs clear the attack stroke with the articulation leads fitted.",
                  "P028": "The uniform six-cap run clears both grips at the middle seam.",
                  "P029": "The division lever can be reached from the GLIDE end without crossing RANGE.",
                  "P030": "The lower stop and wider interval distinguish coupling from the pitch trio."
              }[model])
    if sketch == hp:
        choice = choice.replace(f"and 0 HP against the {hp} HP sketch", "and retains the sketch width")
    design.update(gesture=patch, reject_test=reject, selection_reason=choice)
    controls = circuit["controls"] + circuit["supplemental"]
    switches = [f"{p['label']} up {p['states'][0]}, down {p['states'][1]}" for p in controls if p["states"]]
    switches = " · ".join(switches) if switches else "No lever"
    body = [f"# {title} · {variant}", "", "**Proposed front · physical hold · hand and bench tests NOT RUN**",
            "", patch, "", benefit, "", cue, "",
            "The red fader lamps follow handle travel. They go dark at the foot and exclude external modulation. "
            "Check visibility at low settings. Brightness remains open.", "",
            risk, "", "**Curation.** "+advice, "", "## Compare both arrangements", "", reject, "", choice, "",
            f"{len(controls)} front controls and sockets · {switches}. Both drawings use the same names, states and roles.",
            "", f"[Diagram and interface](../../C06/{key}.md) · [Parts](../../C06/{key}-bom.md) · "
            "[Paths, polarity and simultaneous grips](study.json) · [Scale review](../review.md)", ""]
    tables = []
    for layout, group, extra in ((small, compact, first), (large, play, second)):
        points = layout["parts"]
        ports = [p for p in points if p["control"][0] in "io"]
        groups = {}
        for p in sorted(ports, key=lambda p: (p["y"], p["x"])):
            groups.setdefault(p["y"], []).append(p["control"][1:])
        chain = " → ".join(" / ".join(names) for names in groups.values())
        cable = (f"Trace top to bottom, left to right within a row ({chain}). "
                 "Let cords fall straight. Repeat with bent leads in reverse insertion order.")
        grouping = group+" "+extra
        span = paired_reach(circuit, layout)
        layout.update(grouping=grouping, cable_path=cable, reach=(span or grouping)+" "+reject)
        links = " · ".join(f"[{label}]({Path(layout[v]).name})" for v, label in VIEWS.items())
        body += [f"### {layout['id']} · {layout['hp']} HP", "",
                 (grouping+" "+span).strip(), "", cable, "",
                 f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", "", links, ""]
        tables.append({m["check"]: measure(m) for m in layout["margins"]})
    body += ["## Closest approaches", "",
             "Actual / required in mm. Span reports room left within the 105 mm reach. Feature is the generator threshold. "
             "See [motion and tolerance assumptions](../../panel-tools/README.md#width-and-motion-assumptions).",
             "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    for check in sorted(tables[0].keys() | tables[1].keys()):
        body.append(f"| {check} | "+" | ".join(t.get(check, "—") for t in tables)+" |")
    body += ["", "## Narrower trials", "",
             "Start where the summed rear rectangles could first fit by area on the 109.8 mm support. "
             "Keep the grouping and vertical positions fixed, scaling only horizontal centres. "
             "These measurements reject these arrangements only.", "",
             "| HP | Reason | Pair · actual / required mm |", "| --- | --- | --- |"]
    for r in design["rejections"]:
        body.append(f"| {r['hp']} | {r['why']} | {measure(r['limit'])} |")
    (ROOT/design["comparison"]).write_text("\n".join(body)+"\n", encoding="utf-8")
    return (f"| [{key}]({key}/README.md) | {len(controls)} | {switches} | {sketch} | **{hp}** | "
            f"{large['hp']} | {tables[0]['reach']} | {tables[1]['reach']} |")


def publish(designs):
    circuits = {c["key"]: c for c in CIRCUITS}
    table = ["# Compare the tone sources", "",
             "Compact is preferred in bold. The two limiting grip gaps show actual / required mm. "
             "Open a version for all narrower trials, circuit links, print sheets and the hand test. "
             "Every proposal is on physical hold. See the [visual review](review.md).", "",
             "| Version | Front count | Throws | Sketch HP | Compact | Play | Compact grip | Play grip |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for d in designs:
        table.append(describe(circuits[d["key"]], d))
    save(ROOT/"records.json", designs)
    (ROOT/"choices.md").write_text("\n".join(table)+"\n", encoding="utf-8")


if __name__ == "__main__":
    publish([draw(c) for c in CIRCUITS])
