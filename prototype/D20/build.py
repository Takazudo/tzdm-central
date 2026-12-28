"""Create checked comparison pages and their panel proofs from the C20 population."""
import json
from pathlib import Path
from prototype.shared.contract import digest
from prototype.shared.designs import check_design
from .fronts import adapter, ladder, panel, render, widths
from .notes import GUIDES, NOTES

ROOT = Path(__file__).resolve().parent
VIEWS = dict(visual_evidence="Bare", cut="Cut", plugged="Plugged", print="Print at 100%")
TRADE = {
    "P096": "Keep the two band strokes together. Play gives the input hand a separate starting height.",
    "P097": "The wider step to THROW marks the playing lane. Play also shifts its stroke down for a sideways approach.",
    "P098": "Reach straight across the match pair. Play exchanges the side of the polarity lever for a left-hand change.",
    "P099": "Follow the source, clock and return in one row. Play drops the return below the other two for live probing.",
    "P100": "Scan one ordered row for the result. Play isolates WAIT more strongly but turns the event order vertical.",
}


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def dimension(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def pair(c):
    key = c["key"]
    model, version = key.split("-")
    name, prior, lamps, cable = GUIDES[model]
    sketch = prior[("Core", "A", "B").index(version)]
    note = NOTES[key]
    folder = ROOT / key
    layouts, history, ladders = [], {"trials": []}, []
    for title, description in [("Compact", note.compact), ("Play", note.wide)]:
        play = title == "Play"
        hp, parts, intent = panel(key, play)
        report = adapter.diagnose(c, hp, parts, intent)
        if report.failures() or report.warnings:
            raise ValueError((key, title, report.failures(), report.warnings))
        margins, files = render(c, hp, parts, intent)
        location = ("Drop the left stack vertically. Read each socket at its right shoulder."
                    if play else "Fit the lower row first. Drop upper leads between the lower names.")
        grips = ", ".join(a[1:]+" with "+b[1:] for a, b in intent["pairs"])
        layout = dict(id=title, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=parts, margins=margins, grouping=description,
                      cable_path=location+" "+cable, reach=f"Pair {grips}. "+note.reject, generator_errors=[])
        layout["pass"] = True
        folder.mkdir(exist_ok=True)
        for view, content in files.items():
            dest = folder / f"{title}-{view}.svg"
            dest.write_bytes(content.encode("utf-8"))
            layout[view] = dest.relative_to(ROOT).as_posix()
        history[title] = intent
        layouts.append(layout)
        ladders.append(ladder(c, layout, intent))
    lower, rejected = ladders[0]
    history["lower_hp"] = lower
    save(folder/"study.json", history)
    small, large = [l["hp"] for l in layouts]
    reason = (f"Compact saves {large-small} HP against Play and {sketch-small} HP against "
              f"the {sketch} HP sketch. "+TRADE[model])
    row = dict(scope="proposal", version=1, key=key, family=c["family"], tests="NOT RUN", hold=True,
               circuit_sha256=digest(c), gesture=note.play, reject_test=note.reject, selection_reason=reason,
               selected="Compact", layouts=layouts, rejections=rejected,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    check_design(row, c)
    lines = [f"# {name} · {version}", "**Physical hold · hand and bench tests NOT RUN.**",
             note.play, note.compare, lamps, cable, "**Risk.** "+note.risk, "**Curation.** "+note.advice,
             "## Compare at the same height", reason, "**Try both.** "+note.reject]
    for layout in layouts:
        links = " · ".join(f"[{label}]({Path(layout[view]).name})" for view, label in VIEWS.items())
        lines += [f"### {layout['id']} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
                  layout["grouping"]+" "+layout["cable_path"].split(cable)[0].strip(),
                  layout["reach"].split(note.reject)[0].strip()+" Test both ends of travel.",
                  layout["width_source"], links]
    lines += [f"[Signal diagram](../../C20/{key}.md) · [Expanded parts](../../C20/{key}.csv) · "
              "[Signal paths and fader directions](study.json) · [Scale review](../review.md)",
              "## Check the front", "Both layouts use each listed part once. Switch states read top to bottom. "
              "No control name intersects the modeled straight leads. Check oblique bends separately."]
    rows = ["| ID | Ink | States | Role | Part |", "| --- | --- | --- | --- | --- |"]
    mpn = {ref: line["mpn"] for line in c["population"]["lines"] for ref in line["controls"]}
    for control in c["controls"]:
        ref = control["id"]
        states = " / ".join(control["states"]) or "—"
        rows.append(f"| {ref} | {control['label']} | {states} | {control['function']} | {mpn[ref]} |")
    lines += ["\n".join(rows), "## Limits in mm",
              "Each entry gives actual / required. Span is space remaining inside 105 mm. "
              "Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md)."]
    margins = [{m["check"]: m for m in l["margins"]} for l in layouts]
    rows = ["| Screen | Compact | Play |", "| --- | --- | --- |"]
    for check in sorted(margins[0].keys() | margins[1].keys()):
        cells = [dimension(m[check]) if check in m else "—" for m in margins]
        rows.append(f"| {check} | "+" | ".join(cells)+" |")
    lines += ["\n".join(rows), "## Width search",
              f"Rear area alone requires at least {lower} HP. Each trial reduces horizontal pitch at fixed "
              "height without scaling parts, fingers or letters. A failed row rules out that arrangement only."]
    for layout, (_, trials) in zip(layouts, ladders):
        rows = ["| HP | Failure | Actual / required mm |", "| --- | --- | --- |"]
        rows.extend(f"| {r['hp']} | {r['why']} | {dimension(r['limit'])} |" for r in trials)
        lines += ["### "+layout["id"], "\n".join(rows)]
    (folder/"README.md").write_text("\n\n".join(lines)+"\n", encoding="utf-8")
    return row


def build():
    circuits = json.loads((ROOT.parent/"C20/records.json").read_text(encoding="utf-8"))
    rows, blocked = [], []
    for c in circuits:
        failures = []
        for play in (False, True):
            hp, parts, intent = panel(c["key"], play)
            report = adapter.diagnose(c, hp, parts, intent)
            failures.extend(report.failures() + report.warnings)
        if failures:
            blocked.append(c["key"])
            print(c["key"], failures)
        else:
            rows.append(pair(c))
    save(ROOT/"records.json", rows)
    if blocked or len(rows) != 15:
        raise SystemExit(f"Incomplete D20. Failed panel screens for {blocked}")


if __name__ == "__main__":
    build()
