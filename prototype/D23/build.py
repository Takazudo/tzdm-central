"""Run python3 -m prototype.D23.build to reproduce the study from C23."""
from pathlib import Path
import json

from prototype.shared.contract import digest
from .fronts import adapter, ladder, panel, render, widths
from .notes import BANKS, EXTRAS, NOTES, TRADE

ROOT = Path(__file__).resolve().parent


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def number(m):
    return f"{m['actual_mm']:g} / {m['required_mm']:g}"


def study(c):
    key = c["key"]
    model, variant = key.split("-")
    name, prior, size, compact, play, cable, response = BANKS[model]
    if key == "P111-A":
        compact = "Set protection from above, then descend through gain to input. Timing sits above the replies."
    if key == "P115-A":
        response = "The lamp identifies the address even if LAG cancels the opening. Only an actual close should fire SHUT."
    old = prior[("Core", "A", "B").index(variant)]
    gesture, benefit, reject, advice = NOTES[key]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    layouts, history, grips = [], {"trials": []}, []
    for i, (title, group) in enumerate(zip(("Compact", "Play"), (compact, play))):
        hp, pts, t = panel(key, bool(i))
        report = adapter.diagnose(c, hp, pts, t)
        if report.warnings:
            raise ValueError((key, title, report.warnings))
        margins, files = render(c, hp, pts, t)
        group = (group+" "+EXTRAS.get(key, ("", ""))[i]).strip()
        layout = dict(id=title, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=pts, margins=margins,
                      grouping=group, reach=group+" "+reject, cable_path=cable, generator_errors=[])
        layout["pass"] = True
        for view, svg in files.items():
            path = folder/f"{title}-{view}.svg"
            layout[view] = str(path.relative_to(ROOT))
            path.write_bytes(svg.encode())
        layouts.append(layout)
        history[title] = t
        m = report.limits["reach"]
        grips.append(f"{m['pair']} · {number(m)}")
    lower, fails = ladder(c, layouts[0], history["Compact"])
    history["lower_hp"] = lower
    save(folder/"study.json", history)
    narrow, wide = (l["hp"] for l in layouts)
    choice = (f"Compact at {narrow} HP saves {wide-narrow} HP against Play and "
              f"{old-narrow} HP against the earlier {old} HP sketch. "+TRADE[model])
    if narrow == old:
        choice = choice.replace(f"and 0 HP against the earlier {old} HP sketch", "and retains the sketch width")
    row = dict(scope="proposal", version=1, key=key, hold=True, tests="NOT RUN",
               family=c["family"], circuit_sha256=digest(c), gesture=gesture+" "+response, reject_test=reject,
               selection_reason=choice, selected="Compact", layouts=layouts, rejections=fails,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    count = len(c["controls"])
    census = " · ".join(f"{role} × {sum(p['id'].startswith(k) for p in c['controls'])}"
                        for k, role in zip("stkio", ("Slider", "Toggle", "Knob", "Input", "Output")))
    states = sorted({"/".join(p["states"]) for p in c["controls"] if p["states"]})
    switches = f" Lever up/down reads {states[0]}." if states else ""
    lines = [f"# {name} · {variant}", "", "**Proposed · physical hold · hand and bench tests unrun.**",
             "", row["gesture"], "", benefit, "",
             "Each red lamp follows the selected lane, independent of level. Set the clock and reset timing before playing. Use 0–5 V sources.",
             "", f"**Curation.** {advice}", ""]
    lines += ["## Compare at equal scale", "", choice, "", cable, "", f"**Try on both.** {reject}", ""]
    for layout in layouts:
        title = layout["id"]
        links = " · ".join(f"[{label}]({Path(layout[view]).name})" for view, label in
                           zip(("visual_evidence", "cut", "plugged", "print"), ("Bare", "Cut", "Plugged", "1:1 sheet")))
        lines += [f"**{title}.** {layout['grouping']}", "",
                  f"{layout['hp']} HP · {layout['width_mm']} × 128.5 mm · {layout['width_source']}",
                  "", links, ""]
    lines += [census + "." + switches, "", "[Common patch conditions](../README.md)", "", f"[Signal diagram and {count} front roles](../../C23/{key}.md) · "
              f"[Proposed parts](../../C23/{key}.csv) · [Paths and paired reaches](study.json) · "
              "[Drawing review](../review.md)", "",
              "Both fronts keep every circuit legend, including the switch states where fitted. "
              "No name intersects the modelled vertical leads. Check oblique cords by hand.",
              "", "## Limiting dimensions", "",
              "Each value gives actual / required in mm. Span is remaining room inside 105 mm. "
              "Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).", "",
              "| Screen | Compact | Play |", "| --- | --- | --- |"]
    maps = [{m["check"]: m for m in l["margins"]} for l in layouts]
    for check in sorted(maps[0].keys() | maps[1].keys()):
        entries = [f"{mm[check]['pair']} · {number(mm[check])}" if check in mm else "—" for mm in maps]
        lines.append(f"| {check} | "+" | ".join(entries)+" |")
    lines += ["", "## Narrower trials", "",
              f"Packing rear rectangles without gaps first fits by area at {lower} HP. "
              f"The straight bank alone needs {size} × 11.1 = {size*11.1:.1f} mm including the 0.10 mm gaps and 0.05 mm at each seam. "
              "The trials keep y and scale x centres only. Each result rejects one arrangement.", "",
              "| HP | Trial | Actual / required mm |", "| --- | --- | --- |"]
    lines += [f"| {r['hp']} | {r['why']} | {number(r['limit'])} |" for r in fails]
    (folder/"README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    return row, (f"| [{key}]({key}/README.md) | {count} | **{narrow}** | {wide} | {old-narrow} | "
                 f"{grips[0]} | {grips[1]} |")


def build():
    circuits = json.loads((ROOT.parent/"C23/records.json").read_text())
    records, summary = zip(*(study(c) for c in circuits))
    save(ROOT/"records.json", records)
    header = ["# Choosing a front", "", "Bold marks the preferred HP. Savings are against the earlier sketch. "
              "Grip entries show the limiting pair and actual / required distance in mm. "
              "Open each version for both views, cable and reach tasks, legends and all width rejections. "
              "See the [review](review.md) and [study notes](README.md). Physical hold applies.", "",
              "| Version | Front | Compact HP | Play HP | Saved | Compact grip | Play grip |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    (ROOT/"choices.md").write_text("\n".join(header+list(summary))+"\n", encoding="utf-8")


if __name__ == "__main__":
    build()
