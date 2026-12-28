"""Write the player guides and width ledger from the same checked measurements."""
from pathlib import Path
import json
from .notes import BANKS, NOTES

ROOT = Path(__file__).resolve().parent
BOUNDS = {
    "P116": "Six aligned fingers require 66.6 mm across the seams.",
    "P117": "Five count strips require 55.50 mm across the seams. Proposed 11 HP misses by 0.02 mm.",
    "P118": "Keeping dial and track on one axis requires 2 × 9.05 + 3 × 11.1 = 51.4 mm, even before considering diagonal pinches.",
    "P119": "Five simultaneous sweep corridors require 55.50 mm. Proposed 11 HP misses by 0.02 mm.",
    "P120": "The four tuning axes need 2 × 9.05 + 3 × 11.1 = 51.4 mm even with staggered grips.",
}
INDEX = ("# Compare articulation controls\n\n"
         "Compact is the preferred proposal in every row. Open a version for all views, the hand test, "
         "the circuit and the failed width trials. Grip entries give the closest pair and its gap in mm "
         "before the 0.10 mm reserve. [Review conditions](review.md) · [Playing notes](README.md)\n\n"
         "| Version | Front parts | Compact HP | Play HP | Saved vs sketch | Compact grip | Play grip |\n"
         "| --- | --- | --- | --- | --- | --- | --- |")


def measurement(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def write(circuits, designs):
    index = [INDEX]
    for circuit, row in zip(circuits, designs, strict=True):
        key = row["key"]
        model, version = key.split("-")
        title, earlier, lamps, compact, play, cables = BANKS[model]
        patch, difference, reject, advice, first, second = NOTES[key]
        layouts = row["layouts"]
        small, large = [layout["hp"] for layout in layouts]
        saved = earlier[("Core", "A", "B").index(version)] - small
        reason = (f"Choose Compact at {small} HP. It saves {large-small} HP against Play "
                  + (f"and {saved} HP against the first sketch. " if saved else "and keeps the sketch width. ")
                  + first + " " + BOUNDS[model])
        if model == "P117":
            reason += " At 11 HP the outer numbers also fall inside the 0.6 mm print margin."
        if key == "P120-A":
            reason += " Six plugs in a straight line need 60.6 mm including the two edge allowances. Play leaves more margin."
        row.update(gesture=patch, reject_test=reject, selection_reason=reason)
        folder = ROOT/key
        intent = json.loads((folder/"study.json").read_text())
        count = len(circuit["controls"])
        lines = [f"# {title} · {version}", "**Proposal · physical hold · hand and hardware tests NOT RUN.**",
                 patch, difference, lamps]
        if model == "P117":
            lines.append("Read 1 to 5 up the right side of each REP slot on the bare, plugged or print view. "
                         "Aim at a number and count HIT to check it. The boundaries depend on calibration and hysteresis.")
            if version == "A":
                lines.append("LEAN is the sixth sampled control alongside the five REP tracks. Align its pointer with the upper tick for even spacing. There is no click.")
        if model == "P116":
            lines.append("On Compact a straight cable drop can catch a lower plug. Check the bend with all six ENV leads fitted before relying on access to MIX and HIT.")
        lines += ["**Curation.** "+advice, "## Compare the two fronts", reason, cables,
                  "**Try both arrangements.** "+reject]
        maps = []
        grips = []
        for layout, group, detail in zip(layouts, (compact, play), (first, second), strict=True):
            name = layout["id"]
            layout.update(grouping=group+" "+detail, reach=detail+" "+reject, cable_path=cables)
            lines.extend([f"### {name} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
                          layout["grouping"], layout["width_source"]])
            links = {"visual_evidence":"Bare", "cut":"Cutouts", "plugged":"Plugged", "print":"Scale sheet"}
            if model == "P117":
                lines.append("Reference proofs · "+" · ".join(f"[{label}]({name}-marked-{view}.svg)"
                                        for view, label in links.items() if view != "cut"))
            lines.append(" · ".join(f"[{label}]({Path(layout[view]).name})" for view, label in links.items()))
            margins = {m["check"]: m for m in layout["margins"]}
            maps.append(margins)
            grip = margins["reach"]
            grips.append(f"{grip['pair']} · {grip['actual_mm']:g}")
        lines += [f"[Diagram and {count} front roles](../../C24/{key}.md) · [Proposed parts](../../C24/{key}.csv) · "
                  "[Signal paths and paired reaches](study.json) · [Review](../review.md)",
                  "Both arrangements retain the same legends, functions and switch order. No printed name intersects the vertical "
                  "4 mm lead model. Verify angled leads separately. Print without fitting and measure the 50 mm line before trying either reach.",
                  "## Clearance ledger", "Actual / required in mm. Span reports room left inside the 105 mm reach limit. "
                  "Feature reports the generator threshold. See the [measurement assumptions](../../panel-tools/README.md)."]
        table = ["| Check | Compact | Play |","| --- | --- | --- |"]
        for check in sorted(maps[0].keys() | maps[1].keys()):
            values = [measurement(m[check]) if check in m else "—" for m in maps]
            table.append(f"| {check} | "+" | ".join(values)+" |")
        lines += ["\n".join(table), "## Narrower trials",
                  f"Body area alone first fits the support rectangle at {intent['lower_hp']} HP. "
                  "Each trial scales x positions only. It retains all bodies and grips at full size. "
                  "Failure rules out this arrangement at that width. Other groupings remain possible."]
        fails = ["| HP | Trial | Pair · actual / required mm |","| --- | --- | --- |"]
        for trial in row["rejections"]:
            fails.append(f"| {trial['hp']} | {trial['why']} | {measurement(trial['limit'])} |")
        lines.append("\n".join(fails))
        (folder/"README.md").write_text("\n\n".join(lines)+"\n", encoding="utf-8")
        index.append(f"| [{key}]({key}/README.md) | {count} | {small} | {large} | {saved} | {grips[0]} | {grips[1]} |")
    (ROOT/"choices.md").write_text("\n".join(index)+"\n", encoding="utf-8")
