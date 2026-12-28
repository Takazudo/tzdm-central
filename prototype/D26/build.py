"""Regenerate D26 only. Run python3 -m prototype.D26.build from the project root."""
import json
from prototype.shared.contract import digest
from prototype.shared.designs import check_design
from .draw import draw, save
from .fronts import ROOT, CIRCUITS, panel
from .notes import MUSIC
from .scale import proofs

# Name, earlier sketch HP, visual cue, Compact, Play and the musical cost of narrowing.
BANK = {
    "P126": ("Pendulum", 16,
        "Watch the lit note for position and the separate L or R light for the last move. Reset previews 1 and R. The red jack nuts identify outputs even when no pulse is present.",
        "Follow each track down to its TURN lever, then look between bank and sockets for L and R.",
        "Catch the two high levers from above. Follow the longer tracks of the hand down past the voltage row to the two direction lights.",
        "Keep the direction lights near their outputs for a quick glance. Play gives a clearer approach to the endpoint pair from the top."),
    "P127": ("Bookmark", 14,
        "Read the illuminated fader as the sounding lane. Scan HOME from the left before calling. The return is heard at JUMP and has no dedicated lamp.",
        "The anchor row sits under the six notes. Find CALL and BACK together at bottom left.",
        "Read the top anchors first. The command pair is stacked directly below the clock pair on the left.",
        "The short downward path from pitch to anchor leaves room below for both command leads. Play favours a clean sweep across the top when the first enabled anchor is hard to spot."),
    "P128": ("Treadle", 12,
        "Follow the lit fader through the pause. TURN is a pulse on a completed change of direction. An empty FOOT runs forward at full travel. Insert CLK under reset, since even a stopped source replaces RATE.",
        "Set RATE and WIDTH over lanes 2 and 4. FOOT is the rightmost high socket under the row.",
        "Keep FOOT on the side below RST and bring the other hand straight up under V5. The knobs are farther apart above the notes.",
        "The short diagonal from WIDTH to V5 keeps both in reach. Play removes the patch bundle from the lower end of the stroke."),
    "P129": ("Remainder", 16,
        "Read the current pitch from the lit track. A silent lap keeps the address, so use HIT to hear participation. Lift your fingers to read the numbered dial. Five equal calibrated bands increase clockwise with 1% hysteresis beyond a boundary.",
        "Odd dials sit high. The lower pair tuck between them, each still on its own track axis.",
        "The five dial centres share a straight line. Scan the five pointers from left to right above the voltages.",
        "The stagger saves width while keeping each number over its voltage. Play is easier to read across a single horizon, especially with the dial at 3."),
    "P130": ("Cut Map", 18,
        "Watch the lit note approach the cut. Each raised switch ends the span on its left. The eighth note ends the row without a switch. Edits wait for a new span and SEL divides 0–5 V equally among spans.",
        "Trace down between two notes to change the break. The lower rail keeps SEL and LAST out of the seven gaps.",
        "Mark the divisions above the tracks, like stops along a ruler. The patch stack leaves the whole bottom edge clear.",
        "Keeping the cut under the gap lets the player check the low V4 against both neighbouring levers. Play keeps the break visible when reaching up from below."),
}
CHANGES = {
    "P126-A": "KICK is the last input before CV.",
    "P126-B": "BOUNCE starts the red group ahead of CV.",
    "P127-A": "In Compact, AUTO is the third socket in the upper row, immediately after RST. In Play, AUTO is directly below BACK in the left column.",
    "P127-B": "Find MAIN beside CV at the right end in Compact or directly below it in Play.",
    "P128-A": "BRAKE opens the bottom row in Compact and sits immediately below FOOT in Play.",
    "P128-B": "DRIVE leads the bottom row in Compact and follows FOOT down the left in Play.",
    "P129-A": "FILL follows reset before the first red socket.",
    "P129-B": "COUNT follows CV at the far end of the outputs.",
    "P130-A": "ONCE stays beside SEL ahead of LAST.",
    "P130-B": "REV sits by itself low on the left in Compact and low on the right in Play. Up reads REV and down reads FWD.",
}


def plate_text(layout, model, key, play):
    name = layout["id"]
    group = (BANK[model][3+play] + " " + CHANGES.get(key, "")).strip()
    sockets = [p for p in layout["parts"] if p["control"][0] in "io"]
    cable = []
    for y in sorted({p["y"] for p in sockets}):
        row = sorted((p for p in sockets if p["y"] == y), key=lambda p: p["x"])
        cable.append(" · ".join(p["control"][1:] for p in row))
    if play:
        route = "Drop leads along the left edge in this order from the top. "
    elif len(cable) > 1:
        route = "Route the upper cords down between lower jacks to protect the edits above. Read rows from the top. "
    else:
        route = "Drop cords straight below the moving bank. Read left to right. "
    layout.update(grouping=group, cable_path=route+" / ".join(cable)+".",
                  reach=group+" "+MUSIC[key][2])
    views = [("visual_evidence", "Bare"), ("cut", "Cut"), ("plugged", "Plugged"), ("print", "1:1")]
    links = " · ".join(f"[{text}]({name}-{role}.svg)" for role, text in views)
    lines = [f"### {name} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
             group, layout["cable_path"], links, layout["width_source"]]
    if model == "P129":
        marked = " · ".join(f"[{text}]({name}-numbered-{role}.svg)" for role, text in views if role != "cut")
        lines += [f"**Independent proofs of the same numbered scales** {marked} · [Mark clearances]({name}-numbered.json)"]
    return lines


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def record(c, layouts, failures):
    key = c["key"]
    model, version = key.split("-")
    title, prior, cue, _, _, trade = BANK[model]
    patch, move, reject, pick = MUSIC[key]
    compact, play = (layout["hp"] for layout in layouts)
    delta = f"saves {prior-compact} HP against" if prior > compact else "matches"
    reason = (f"Compact saves {play-compact} HP against Play and {delta} the {prior} HP sketch. " + trade)
    row = dict(scope="proposal", version=1, key=key, hold=True, tests="NOT RUN",
               family=c["family"], circuit_sha256=digest(c), gesture=patch+" "+move,
               reject_test=reject, selection_reason=reason, selected="Compact",
               layouts=layouts, rejections=failures, comparison=key+"/README.md",
               width_history=key+"/study.json")
    history = json.loads((ROOT/row["width_history"]).read_text())
    count = len(c["controls"]+c["supplemental"])
    lines = [f"# {title} · {version}", "**Proposal · physical hold · hand and hardware trials unrun.**",
             patch, move, cue, f"**Curation.** {pick}", "## Compare both fronts", reason, reject]
    for i, layout in enumerate(layouts):
        lines += plate_text(layout, model, key, i)
    lines += [f"Both drawings match [all {count} roles and legends](../../C26/{key}.md) and the "
              f"[front population](../../C26/{key}.csv). [Signal paths and paired gestures](study.json) · "
              "[Scale review](../review.md) · [Screen assumptions](../../panel-tools/README.md)",
              "## Clearances in mm", "Entries give actual / required. Span is room left inside the 105 mm paired reach. "
              "Feature reports the checked threshold. The cable model flags no covered legends.",
              "| Check | Compact | Play |\n| --- | --- | --- |"]
    margins = [{m["check"]: m for m in l["margins"]} for l in layouts]
    for check in sorted(margins[0].keys() | margins[1].keys()):
        cells = [measure(d[check]) if check in d else "—" for d in margins]
        lines[-1] += f"\n| {check} | " + " | ".join(cells) + " |"
    lines += ["## Narrower layouts",
              f"The rear bodies alone require at least {history['lower_hp']} HP by area on the assumed support. "
              "Below are full-size parts with only horizontal centres compressed. Each trial rejects that arrangement alone.",
              "| HP | Restriction | Actual / required mm |\n| --- | --- | --- |"]
    for fail in failures:
        lines[-1] += f"\n| {fail['hp']} | {fail['why']} | {measure(fail['limit'])} |"
    (ROOT/row["comparison"]).write_text("\n\n".join(lines)+"\n")
    check_design(row, c)
    return row, (f"| [{key}]({key}/README.md) | {count} | **{compact}** | {play} | {prior-compact} | "
                 f"{measure(margins[0]['reach'])} | {measure(margins[1]['reach'])} |")


def build(get_plates):
    summaries = []
    rows = []
    for c in CIRCUITS:
        row, line = record(c, *get_plates(c))
        summaries.append(line)
        rows.append(row)
    save(ROOT/"records.json", rows)
    (ROOT/"choices.md").write_text("\n".join([
        "# Travel · the narrower comparison", "",
        "Compact is preferred in each pair. Savings use the earlier sketch. Reach shows the limiting grip "
        "and actual / required mm. Each link includes the complete recorded width search, diagram, response, "
        "print and cable trials. [Review](review.md) · [Limits](README.md). Physical hold applies.", "",
        "| Version | Front roles | Compact HP | Play HP | Saved HP | Compact reach | Play reach |",
        "| --- | --- | --- | --- | --- | --- | --- |", *summaries, ""]))


def paint(c):
    result = draw(c, panel)
    if c["key"].startswith("P129-"):
        folder = ROOT / c["key"]
        for i, name in enumerate(("Compact", "Play")):
            views, margins = proofs(c, *panel(c, i))
            for role, svg in views.items():
                (folder / f"{name}-numbered-{role}.svg").write_bytes(svg.encode())
            save(folder / f"{name}-numbered.json", margins)
    return result


if __name__ == "__main__":
    build(paint)
