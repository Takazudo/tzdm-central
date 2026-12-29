"""Generate one self-contained guide for each instrument, plus the comparison table."""
from pathlib import Path

from .notes import NOTES

NAMES = {
    "P021": ("Near Unison", [10, 12, 10]),
    "P022": ("Downbeat Request", [10, 10, 12]),
    "P023": ("Choke Latch", [10, 12, 12]),
    "P024": ("Ordered Key", [10, 14, 12]),
    "P025": ("Gate Vote", [16, 16, 16]),
}
CABLE = {
    "P021": "Dress the two players straight down and find the reset by its black nut beside MATCH.",
    "P022": "Bring the request and clock leads down separately. Leave a loose CANCEL loop outside the throw.",
    "P023": "Take KILL and CUT down together and keep the voice leads on their numbered sides.",
    "P024": "Take A and B downward. Keep RESET apart from the performance leads so a swap cannot erase a partial word.",
    "P025": "Route each high down beneath its own switch. Bring the three results out below the voters.",
}
BOUNDARY = {
    "P021": "CLEAR flushes waiting hits and truncates outputs. Use at least 8 ms between rises on each side. "
            "An exact deadline can still pair. The wait freezes on arrival and WIDTH on decision. Overlapping pulses on one output merge.",
    "P022": "Both thresholds stay live. Allow 25 ms between lever changes, 8 ms to recharge and at least 1 ms away from the beat and expiry edges. "
            "A second request cannot refresh a pending one. Beats during PLAY are ignored. CANCEL overrides even playback.",
    "P023": "A life starts at opening. A replacement samples GAP once. New hits during that gap replace the pending voice without moving its deadline. "
            "Natural timeout also starts a gap, without CUT. KILL clears outputs and pending starts but respects the break.",
    "P024": "The first correct hit stores the word and LIMIT. Timeout wins at equality. Simultaneous symbols miss. "
            "PASS ignores further strokes while open. RESET overrides even a coincident timeout.",
    "P025": "Allow 25 ms for a switch and at least 8 ms each for a full timing reset and release recovery. "
            "Watch the short JOIN pulse on a scope. Recovery within HANG keeps GROUP high without another JOIN. "
            "COUNT targets 1.25 V per included high before loading.",
}
LOGIC = ("Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. "
         "Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.")
# The viewer already shows the patch above the guide. Give the player a
# second listening cue here, then keep the full patch with the front comparison.
LISTEN = {
    "P021-Core": "Leave a little silence between flams. Sweep WINDOW slowly and listen for the last solo to disappear. "
                 "If the rim gets longer too, check that your hand has stayed off WIDTH.",
    "P021-A": "Put the clap in the centre and the two bells on opposite sides. Listen for the bell to cross the stereo field "
              "as A moves from early to late. A dead tie should leave the clap alone.",
    "P021-B": "Alternate which player starts each flam. Move WINA alone until the A-first pair splits. "
              "Leave WINB long enough to keep the B-first pair together.",
    "P022-Core": "Listen for the difference between a missed beat and an expired request. "
                 "With no beat arriving, PEND should stay high until EXPIRE runs out. LATE marks the lost cue.",
    "P022-A": "Watch PEND between the two replies. If the clock stops after the first hit, "
              "use CANCEL before restarting it to avoid a surprise second hit.",
    "P022-B": "Listen to SEND against a quiet, continuous tone from the same source. "
              "Move LENGTH between cues and listen at both ends of the burst for clicks.",
    "P023-Core": "Give the two voices different pitches. Trigger both together, reverse AWINS and try again. "
                 "Listen for the pitch to change while the two LIFE settings stay fixed.",
    "P023-A": "Start with a short FADE so you can hear the gap. Lengthen the tail until it bridges the silence. "
              "Check OPEN1 and OPEN2 separately to tell overlapping tails from overlapping gates.",
    "P023-B": "Set LOCK to HOLD and tap the other voice in time with the sustain. "
              "Listen for LOST on each refused strike. Leave a rest after the sustain to catch any stray restart.",
    "P024-Core": "Use a different sound for MISS and PASS. Change KEY2 once while BUSY is high. "
                 "Finish the old pattern, then try the new middle stroke after PASS ends.",
    "P024-A": "Keep the three strokes evenly spaced and vary only the last accent. "
              "With HARD at ACC, listen for the fill to replace the MISS click on the accented take.",
    "P024-B": "Stop after the second correct stroke and listen to the filter hold its position. "
              "Compare the fall on timeout with the immediate drop in STEP on a wrong stroke.",
    "P025-Core": "Let all four voices enter before taking USE3 out. Watch COUNT and listen to GROUP separately. "
                 "With NEED at three, the count can fall without cutting the chorus.",
    "P025-A": "With EXACT at ONLY and NEED at three, let the fourth voice enter for longer than HANG. "
              "Take it out again and listen for the full DWELL before the chorus returns.",
    "P025-B": "Set NEED to four. Capture four high gates on POLL and release the keys. "
              "Once GROUP opens, take USE3 out before the next poll. Listen for the chorus to stop after HANG.",
}
DIAL = ("Turn NEED clockwise from minimum. Aim for 10% of travel for one vote, 35% for two, "
        "65% for three and 90% for four. There are no clicks. Stay more than three percentage points "
        "away from the nominal transitions at 20%, 50% and 80%. "
        "The standard drawing shows NEED alone. Shaft calibration and scale printing remain on hold.")
DIAL_REFERENCE = ("[Compact dial study](Compact-NEED.svg) and [Play dial study](Play-NEED.svg) "
                  "show the proposed four settings. The nominal regions are 0–20%, 20–50%, 50–80% and 80–100%.")


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def describe(root, record, alternate):
    key = record["key"]
    number, option = key.split("-")
    note = NOTES[key]
    title, widths = NAMES[number]
    old = widths[["Core", "A", "B"].index(option)]
    small, large = record["layouts"]
    saves = old - small["hp"]
    trade = (f"Compact saves {saves} HP against the {old} HP sketch and {large['hp']-small['hp']} HP against Play. "
             f"{note.compact.split('. ')[0]}.")
    detail = ""
    if key in ("P021-Core", "P021-A"):
        detail = ("The first 6 HP pass kept the two jack columns straight at 5.06 and 18.65 mm, "
                  "with WINDOW and WIDTH at 8 and 22 mm and MATCH shifted 6.84 mm right. "
                  "It cleared the generator and motion checks, yet only 0.0328 mm separated the nearest "
                  "straight lead from MATCH and 0.058 mm from CLEAR. The selected 6 HP arrangement moves "
                  "the players outwards and steps the two shared sockets inward. Read MATCH first on the left, "
                  "then CLEAR 3 mm lower on the right. Both names now have over 0.5 mm to a straight lead.")
        trade += " Keep the staggered MATCH and CLEAR pair to protect both names at 6 HP."
    elif key == "P024-B":
        detail = ("The former 8 HP layout also fits at 7 HP without shrinking the timer pitch. "
                  "Leaving the jacks in place gives CLEAR only 0.068 mm to the nearest lead. Moving "
                  "both columns left by 2.5 mm preserves at least 0.3956 mm across all names. "
                  "At the next size down, two fader grips beside the key stack need at least "
                  "5.55 + 11.10 + 10.10 + 4.55 = 31.30 mm across their overlapping strokes. "
                  "That exceeds the 30 mm available at 6 HP for this grouping.")
        trade += " Retain the 12 mm timer pitch and move the sockets left to clear the lower legends."
    record.update(gesture=note.patch, reject_test=note.reject, selection_reason=trade)
    count = len(small["parts"])
    out = [f"# {title} · {option}", "", "**Proposed · physical hold · hand and bench tests NOT RUN**", "",
           "**Curation.** " + note.choice, "", LISTEN[key], "", BOUNDARY[number], "",
           "Each slider’s red light follows the setting. Read height for value and watch the patched result for events. "
           "At the bottom the lamp may be dark.", ""]
    if number == "P025":
        out += [DIAL, ""]
    if number in ("P021", "P023", "P024"):
        out += [LOGIC, ""]
    # The viewer appends reject_test itself and treats introductory prose as plain text.
    out += ["## Compare Compact and Play", "", note.patch, "", note.reject, ""]
    if number == "P025":
        out += [DIAL_REFERENCE, ""]
    if detail:
        out += [detail, ""]
    out += [trade.split(". ")[0]+".", "", f"[Signal diagram and {count} front roles](../../C05/{key}.md) · "
            f"[Parts](../../C05/{key}.csv) · [Paired movements and signal paths](study.json) · "
            "[Drawing review](../review.md)", ""]
    for layout, group in zip(record["layouts"], (note.compact, note.play)):
        name = layout["id"]
        if name == "Compact":
            cable = CABLE[number]
            if key in ("P021-Core", "P021-A"):
                cable = ("Dress the drummer leads down the outside edges. Read each lower lane name inward "
                         "from its socket. Find red MATCH above and left of black CLEAR.")
            elif number != "P025":
                cable += " Below the top row read each name above and to the right of its socket."
        elif number == "P025":
            cable = "Let the four gate leads fall down the left edge. Dress the results below the two timing hands."
        else:
            cable = "Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right."
        layout.update(grouping=group, reach=group+" "+note.reject, cable_path=cable)
        links = " · ".join(f"[{label}]({Path(layout[k]).name})" for k, label in
                           [("visual_evidence", "Bare"), ("cut", "Cutouts"), ("plugged", "Plugged"), ("print", "1:1 sheet")])
        out += [f"### {name} · {layout['hp']} HP", "", group, "", cable, "", links, "",
                f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", ""]
    out += ["## What limits the width", "",
            "Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. "
            "Span gives room remaining inside 105 mm. Feature gives the tested threshold. "
            "See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.", "",
            "| Screen | Compact | Play |", "| --- | --- | --- |"]
    maps = [{m["check"]: m for m in layout["margins"]} for layout in record["layouts"]]
    for check in sorted(maps[0].keys() | maps[1].keys()):
        row = [measure(mm[check]) if check in mm else "—" for mm in maps]
        out.append(f"| {check} | {row[0]} | {row[1]} |")
    out += ["", "### Narrower attempts", "",
            f"The first panel with enough support area for the rear rectangles alone is {record['rejections'][0]['hp']} HP. "
            "Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. "
            f"Even with the Play order at {small['hp']-1} HP, {alternate['check']} fails at {measure(alternate)} mm. "
            "Other groupings could change the result.", "",
            "| HP | Compact trial | Actual / required mm |", "| --- | --- | --- |"]
    for r in record["rejections"]:
        out.append(f"| {r['hp']} | {r['why']} | {r['limit']['actual_mm']:g} / {r['limit']['required_mm']:g} |")
    (root / record["comparison"]).write_text("\n".join(out)+"\n", encoding="utf-8")


def ledger(root, records):
    lines = ["# Event logic · width decisions", "",
             "Bold HP is preferred for comparison. Grip columns show the tightest swept pair, actual / required mm. "
             "Each link includes both sets of drawings, dimensions and narrower trials. "
             "The circuit diagram, printed names and proposed population agree for each pair. "
             "Each Gate Vote comparison includes separate NEED scale studies pending calibration. See the [drawing review](review.md).", "",
             "| Study | Front count | Compact HP | Play HP | Compact grip | Play grip | First rejection below choice |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for row in records:
        a, b = row["layouts"]
        grips = [measure(next(m for m in l["margins"] if m["check"] == "reach")) for l in (a, b)]
        lines.append(f"| [{row['key']}]({row['comparison']}) | {len(a['parts'])} | **{a['hp']}** | {b['hp']} | "
                     f"{grips[0]} | {grips[1]} | {measure(row['rejections'][-1]['limit'])} |")
    (root / "choices.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
