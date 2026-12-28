"""Reproduce the comparison with python3 -m prototype.D04.build."""
import json
from pathlib import Path

from prototype.shared.contract import digest
from .fronts import panel, adapter, render, widths, ladder

ROOT = Path(__file__).parent
VIEWS = dict(visual_evidence="Bare", cut="Cutouts", plugged="Plugged", print="1:1 sheet")


def write(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+"\n", encoding="utf8")


def draw(circuit, directory):
    key = circuit["key"]
    layouts, study = [], {"trials": []}
    for name in ("Compact", "Play"):
        hp, points, intent = panel(key, name == "Play")
        report = adapter.diagnose(circuit, hp, points, intent)
        if report.warnings:
            raise ValueError((key, name, report.warnings))
        margins, images = render(circuit, hp, points, intent)
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=points, margins=margins, generator_errors=[])
        layout["pass"] = True
        for view, svg in images.items():
            filename = directory/f"{name}-{view}.svg"
            filename.write_bytes(svg.encode())
            layout[view] = f"{key}/{filename.name}"
        layouts.append(layout)
        study[name] = intent
    study["lower_hp"], failures = ladder(circuit, layouts[0], study["Compact"])
    write(directory/"study.json", study)
    return layouts, failures, study


def value(limit):
    return f"{limit['pair']} · {limit['actual_mm']:g} / {limit['required_mm']:g}"


def document(circuit, layouts, failures, study):
    from .notes import INSTRUMENTS, LAMP_NOTES, MUSIC
    key = circuit["key"]
    model, version = key.split("-")
    title, previous, lights, compact, play, trade = INSTRUMENTS[model]
    prior = previous[("Core", "A", "B").index(version)]
    patch, distinction, reach, check, advice, alternate = MUSIC[key]
    small, large = [l["hp"] for l in layouts]
    choice = (f"Compact keeps {small} HP, saving {large-small} HP against Play "
              f"and {prior-small} HP against the {prior} HP sketch. {trade}")
    row = dict(scope="proposal", version=1, key=key, family=circuit["family"], hold=True, tests="NOT RUN",
               circuit_sha256=digest(circuit), gesture=reach, reject_test=check, selected="Compact",
               selection_reason=choice, layouts=layouts, rejections=failures,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    lines = [f"# {title} · {version}", "", "**Proposed · physical hold · hand and hardware tests NOT RUN**",
             "", patch, "", distinction, "", "## Play it", "", reach, "", LAMP_NOTES.get(key, lights), "",
             f"**Try to break it.** {check}", "", f"**Curation.** {advice}", "", "## Compare at the same height", "", choice, ""]
    margins = []
    for layout, grouping in zip(layouts, (compact, play), strict=True):
        name = layout["id"]
        group, cable = grouping
        layout["grouping"] = f"{group} {alternate[0 if name == 'Compact' else 1]}"
        layout["reach"] = f"{reach} {layout['grouping']}"
        layout["cable_path"] = cable
        links = " · ".join(f"[{label}]({Path(layout[v]).name})" for v, label in VIEWS.items())
        lines.extend([f"### {name} · {layout['hp']} HP", "", layout["grouping"], "", cable, "",
                      f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", "", links, ""])
        margins.append({m["check"]: m for m in layout["margins"]})
    count = len(circuit["controls"])
    lines += ["## Reading the drawing", "", f"[Signal diagram and {count} controls](../../C04/{key}.md) · "
              f"[Parts by instance](../../C04/{key}.csv) · [Contour paths and track ends](study.json) · "
              "[Review and assumptions](../review.md)", "",
              "Both alternatives use the same labels, switch positions and fittings. "
              "The two columns give limiting pair and actual / required distance in mm. "
              "Span reports room left inside 105 mm. Feature is the generator threshold.", "",
              "| Screen | Compact | Play |", "| --- | --- | --- |"]
    for test in sorted(set(margins[0]) | set(margins[1])):
        cells = [value(m[test]) if test in m else "—" for m in margins]
        lines.append(f"| {test} | {' | '.join(cells)} |")
    lines += ["", "## Narrower trials", "",
              f"The rear envelopes first fit by area alone at {study['lower_hp']} HP. "
              "Keep the Compact heights and compress only the horizontal positions. "
              "Each failed trial rules out that arrangement alone.", "",
              "| HP | Width and failure | Limiting pair · actual / required mm |", "| --- | --- | --- |"]
    lines += [f"| {f['hp']} | {f['why']} | {value(f['limit'])} |" for f in failures]
    (ROOT/key/"README.md").write_text("\n".join(lines)+"\n", encoding="utf8")
    summary = (f"| [{key}]({key}/README.md) | {count} | **{small}** | {large} | {prior-small} | "
               f"{value(margins[0]['reach'])} | {value(margins[1]['reach'])} |")
    return row, summary


def build():
    circuits = json.loads((ROOT.parent/"C04/records.json").read_text())
    rows, index = [], ["# Which front fits?", "",
                       "Compact wins the width comparison throughout this set. Savings are relative to each initial sketch. "
                       "Grip cells show the limiting pair and actual / required gap in mm. "
                       "Follow a version to the four views, patch, complete margins and rejections. "
                       "See the [review](review.md) before comparing. All physical work remains on hold.", "",
                       "| Version | Controls | Compact HP | Play HP | Saved HP | Compact grip | Play grip |",
                       "| --- | --- | --- | --- | --- | --- | --- |"]
    for c in circuits:
        directory = ROOT/c["key"]
        directory.mkdir(exist_ok=True)
        row, entry = document(c, *draw(c, directory))
        rows.append(row)
        index.append(entry)
    write(ROOT/"records.json", rows)
    (ROOT/"choices.md").write_text("\n".join(index)+"\n", encoding="utf8")


if __name__ == "__main__":
    build()
