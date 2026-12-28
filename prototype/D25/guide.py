"""Write the musician's guide and the two geometry ledgers for each version."""
import json
from .fronts import CIRCUITS, ROOT, adapter, panel, widths
from .notes import LAMPS, NAMES, NOTES

GROUPS = {
    121: ("Keep the five pitches together above RATE at left and TIDE at right.",
          "Stack RATE over TIDE on the right so the waterline has its own approach."),
    122: ("Keep each HIT under its pitch. Turn SPAN below the switches, to the right of RATE.",
          "Bracket the five HIT columns with RATE high on the left and SPAN beside step five."),
    123: ("Stack HI above LO. Keep the sorted limits next to each other on the left.",
          "Read from input to output across four taller gaps between paired tracks."),
    124: ("Read the two rows across from X. Both traded outputs sit in the same left column.",
          "Put LEFT and RIGHT on the far side from X. Match the four source pairs in the centre."),
    125: ("Read down each step from the note to its underline switch.",
          "Set the pattern across the top. Reach up from the jacks into the low ends of the six notes."),
}
REASONS = {
    121: "The left and right knobs leave a separate approach to TIDE without buying a side column.",
    122: "The HIT row stays continuous between the pitches and the two dials. Try Play if the thumb hides HIT3.",
    123: "Keeping the patch on one side leaves the right hand free to close a pair. Play buys 7 mm more between facing stops.",
    124: "The two banks share exact axes even by the cable column. Play sends the output bundle away from X.",
    125: "Putting each mark beneath its note keeps the underline visible while drawing pitches. Play leaves the low stops open to a hand arriving from below.",
}
EARLY = {121: (12,12,14), 122: (14,18,18), 123: (14,14,14), 124: (12,14,14), 125: (14,14,14)}


def cable_path(layout, n):
    sockets = [p for p in layout["parts"] if p["control"][0] in "io"]
    labels = lambda points: " → ".join(p["control"][1:] for p in points)
    if n in (123, 124):
        columns = sorted(set(p["x"] for p in sockets))
        stacks = " and ".join(labels(p for p in sockets if p["x"] == x) for x in columns)
        return f"Patch from the foot up. From left to right the strings read top down as {stacks}. Let leads fall straight past the offset names."
    stagger = len({p["y"] for p in sockets}) > 1
    route = "Fit the lower plugs before the staggered upper row." if stagger else "Start at the output end."
    return f"{route} Read left to right by jack axis, {labels(sockets)}. Drop leads below the bank so they cannot trail through a live stroke."


def closest(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def compare(d):
    key = d["key"]
    c = CIRCUITS[key]
    n = int(key[1:4])
    gesture, patch, test, recommendation = NOTES[key]
    compact, play = d["layouts"]
    hp = compact["hp"]
    old = EARLY[n][("Core","A","B").index(key[5:])]
    saved = f"Save {old-hp} HP against the {old} HP sketch." if old > hp else f"Retain the sketch width of {old} HP."
    reason = f"Compact saves {play['hp']-hp} HP against Play. {REASONS[n]}"
    d.update(gesture=gesture, reject_test=test, selection_reason=reason)
    parts = len(c["controls"])
    lines = [f"# {key} · {NAMES[n]}", "**Proposed patch · Physical hold · Hardware tests NOT RUN**",
             patch, LAMPS[n], "**Curation.** "+recommendation,
             f"## Compare both fronts at 4 px/mm", gesture, reason+" "+saved,
             f"Both use the same {parts} controls in the [signal diagram and interface table](../../C25/{key}.md). "
             "Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. "
             "Compare by column after inserting the last lead and again after lifting the fingers.",
             "Risk. "+c["behavior"]["failure"], "Proposed rejection test. "+test]
    if n == 122:
        lines.append("The bare, plugged and paper views show 3, 4 and 5 around SPAN. Compare the original proofs below. "
                     "Lift your hand to read the dial. Verify pointer alignment and calibration before relying on these positions.")
    for i, layout in enumerate(d["layouts"]):
        m = {item["check"]:item for item in layout["margins"]}
        mode = layout["id"]
        layout.update(grouping=GROUPS[n][i], cable_path=cable_path(layout,n),
                      reach=f"{test} Closest simultaneous grip or plug gap in mm (actual / required) is {closest(m['reach'])}.")
        links = " · ".join(f"[{label}]({layout[name].split('/')[-1]})" for label, name in
                          [("Bare","visual_evidence"),("Cut","cut"),("Plugged","plugged"),("1∶1","print")])
        lines += [f"### {mode} · {layout['hp']} HP · {layout['width_mm']} mm", layout["grouping"],
                  layout["cable_path"], links]
        if n == 122:
            lines.append(" · ".join(f"[Original SPAN proof · {label}]({mode}-span-{view}.svg)"
                                   for label, view in (("bare","visual_evidence"),("plugged","plugged"),("print","print"))))
        lines.append("| Test | Limiting pair · actual / required (mm) | Basis |\n|---|---|---|\n" +
                     "\n".join(f"| {k} | {closest(value)} | {value['basis']} |" for k,value in m.items()))
    history = json.loads((ROOT/d["width_history"]).read_text())
    lines += ["## Width search", f"At {history['lower_hp']} HP the total rear rectangles first fit by area alone. "
              "Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. "
              "The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. "
              "A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.",
              "| HP | Contracted trial | Limiting actual / required (mm) |\n|---|---|---|\n" +
              "\n".join(f"| {r['hp']} | {r['why']} | {closest(r['limit'])} |" for r in d["rejections"])]
    trials = []
    for i,layout in enumerate(d["layouts"]):
        for h in range(hp-1,layout["hp"]):
            result = adapter.diagnose(c, *panel(key, bool(i), h))
            fails = result.failures()
            limit = next((m for m in fails if m["check"] == "reach"), fails[0] if fails else None)
            verdict = (limit["check"]+" · "+closest(limit)) if limit else "Grip screen clear. Retain the wider spacing for comparison."
            trials.append(f"| {layout['id']} | {h} | {widths.WIDTHS[h]} | {verdict} |")
    lines += ["| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |\n|---|---|---|---|\n"+"\n".join(trials),
              "See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending."]
    return "\n\n".join(lines)+"\n"


def publish(designs):
    for d in designs:
        (ROOT/d["comparison"]).write_text(compare(d), encoding="utf-8")
    (ROOT/"records.json").write_text(json.dumps(designs, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
