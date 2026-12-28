"""Build the comparisons with python3 -m prototype.D07.build from the hub."""
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, ladder, panel, render, widths
from .music import SONGS, TRIALS

ROOT = Path(__file__).resolve().parent
VIEWS = {"visual_evidence": "Bare", "cut": "Cutouts", "plugged": "Plugged", "print": "1:1 sheet"}


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def result(m):
    return f"{m['actual_mm']:.4f} / {m['required_mm']:g}"


def clearance(m):
    return f"{m['pair']} · {result(m)}"


def layout(circuit, folder, title, grouping, cable, trial):
    hp, points, study = panel(circuit["key"], title == "Play")
    report = adapter.diagnose(circuit, hp, points, study)
    require(not report.warnings, (folder.name, title, report.warnings))
    margins, files = render(circuit, hp, points, study)
    row = dict(id=title, grouping=grouping, cable_path=cable, reach=trial.hands+" "+grouping,
               hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
               height_mm=128.5, parts=points, margins=margins, generator_errors=[])
    row["pass"] = True
    for kind, svg in files.items():
        path = folder/f"{title}-{kind}.svg"
        path.write_bytes(svg.encode())
        row[kind] = path.relative_to(ROOT).as_posix()
    return row, study


def compare(circuit):
    key = circuit["key"]
    model, change = key.split("-")
    song, trial = SONGS[model], TRIALS[key]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    history, layouts = {"trials": []}, []
    for title, grouping, cable in (("Compact", trial.compact, song.compact),
                                   ("Play", trial.play, song.play)):
        row, history[title] = layout(circuit, folder, title, grouping, cable, trial)
        layouts.append(row)
    lower, rejected = ladder(circuit, layouts[0], history["Compact"])
    history["lower_hp"] = lower
    save(folder/"study.json", history)
    old = song.sketch[("Core", "A", "B").index(change)]
    small, wide = [x["hp"] for x in layouts]
    reason = (f"Prefer Compact at {small} HP. {trial.compact} "
              f"It saves {wide-small} HP against Play and {old-small} HP against the {old} HP sketch. "
              f"Play offers a different reach. {trial.play}")
    design = dict(scope="proposal", version=1, key=key, family=circuit["family"], hold=True,
                  tests="NOT RUN", circuit_sha256=digest(circuit), layouts=layouts,
                  gesture=trial.patch, reject_test=trial.hands, selected="Compact",
                  selection_reason=reason, rejections=rejected, comparison=key+"/README.md",
                  width_history=key+"/study.json")
    count = len(circuit["controls"])
    lights = ", ".join(c["label"] for c in circuit["controls"] if c["lamp"])
    switches = [c for c in circuit["controls"] if c["states"]]
    text = [f"# {key} · {song.name}", "",
            "**Proposed instrument · physical hold · listening, hand and bench tests unrun.**", "",
            trial.patch, "", trial.listen, "",
            f"**Red sliders** · {lights}. Brightness follows the physical setting (0–2.3 mA target). "
            "An external command leaves that indication alone. "+song.lamps, ""]
    for s in switches:
        text.extend([f"**{s['label']}** · {s['states'][0]} above, {s['states'][1]} below. "
                     "Verify the open and grounded positions on a sample.", ""])
    text += ["**Curation.** "+trial.pick, "",
             "## Compare at equal height", "",
             f"[Signal flow and {count} front roles](../../C07/{key}.md) · "
             f"[Proposed parts](../../C07/{key}-bom.md) · [Instance list](../../C07/{key}.csv) · "
             f"[Electrical limits](../../C07/engineering.md#{model.lower()})", "",
             reason, "", "**Try on both** · "+trial.hands, ""]
    for row in layouts:
        text += [f"### {row['id']} · {row['hp']} HP", "",
                 f"{row['width_mm']} × 128.5 mm · {row['width_source']}", "",
                 row["cable_path"], "",
                 " · ".join(f"[{name}]({Path(row[field]).name})" for field, name in VIEWS.items()), ""]
    text += ["[Paths and finger pairs](study.json) · [Drawing review](../review.md) · "
             "[Comparison index](../README.md)", "",
             "Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. "
             "The straight leads miss the control names. Recheck with bent leads and the lower title in view.", "",
             "## Limiting pairs", "",
             "Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). "
             "Span is room left inside the 105 mm reach. Feature records the generator threshold.", "",
             "| Check | Compact | Play |", "| --- | --- | --- |"]
    limits = [{m["check"]: m for m in layout["margins"]} for layout in layouts]
    for name in sorted(set(limits[0]) | set(limits[1])):
        entries = [clearance(l[name]) if name in l else "—" for l in limits]
        text.append(f"| {name} | "+" | ".join(entries)+" |")
    text += ["", "## Narrower faces", "",
             f"At {lower} HP the rectangles first fit by total area, ignoring gaps. {song.reason} "
             "Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. "
             "It rules out that arrangement alone.", "",
             "| HP | Trial | Actual / required mm |", "| --- | --- | --- |"]
    text.extend(f"| {r['hp']} | {r['why']} | {result(r['limit'])} |" for r in rejected)
    (folder/"README.md").write_text("\n".join(text)+"\n", encoding="utf-8")
    last = rejected[-1]
    summary = (f"| [{key}]({key}/README.md) | {count} | **{small}** | {wide} | {old-small} | "
               f"{last['hp']} HP · {clearance(last['limit'])} | "
               + " | ".join(clearance(l["reach"]) for l in limits)+" |")
    return design, summary


def build():
    circuits = json.loads((ROOT.parent/"C07/records.json").read_text())
    designs, rows = zip(*(compare(c) for c in circuits))
    save(ROOT/"records.json", designs)
    intro = ["# Tone sources · width and reach", "",
             "Bold marks the preferred HP. Savings are relative to the earlier sketch. The last failed trial "
             "and each closest grip show actual / required gaps in mm. Open a version for the patch, every "
             "narrower trial, the full margin ledger, signal diagram and all eight sheets. "
             "See [drawing observations](review.md). Physical hold applies.", "",
             "| Version | Front parts | Compact | Play | HP saved | Last rejection | Compact grip | Play grip |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    (ROOT/"choices.md").write_text("\n".join(intro+list(rows))+"\n", encoding="utf-8")


if __name__ == "__main__":
    build()
