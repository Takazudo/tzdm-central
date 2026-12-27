"""Write the musician's ledger from the same placements the panel validator sees."""
from pathlib import Path

from .build import ROOT, VIEWS
from .playing import TAKES

# Earlier HP in Core, A, B order. Each cable plan follows the actual socket order.
FAMILIES = {
    "P041": (
        "Wave Splice", (14, 10, 10),
        "WIDTH and SOFT share the high bank. Drop straight down for LEVEL, then the signed detector threshold.",
        "Find SHIFT high on the right and LEVEL below it. The seam pair sits farther left at a 19 mm pitch.",
        "Read the two red stems as manual positions. Neither shows the W-CV sum, the actual window nor an accepted arrival. Watch EDGE for timing.",
        "The short lateral reach keeps the held finger close to WIDTH. Choose Play for repeated insert level changes."),
    "P042": (
        "Sideband Pair", (14, 12, 14),
        "RATE sits over RANGE on the right. Reach up to the faders for BLEND on the left and DEPTH beside it.",
        "Coarse RANGE and live RATE occupy opposite corners. Reach down from RATE to DEPTH and across to BLEND.",
        "BLEND lights on positive excursions of the crossfade. DEPTH needs a positive scaled R-CV. A dark stem can mean a negative input.",
        "The vertical gap separates the two dial grips. Play separates the hands horizontally."),
    "P043": (
        "Phase Ladder", (14, 14, 14),
        "Follow DRY through TAP6 across the top. Find SWEEP 50 mm below DRY at the left edge. SPREAD sits below the returns.",
        "The left hand gets SWEEP above SPREAD. The right hand has four level tracks on a common line.",
        "DRY and the numbered lamps show positive contributions. SWEEP alone displays its manual setting. It cannot show F-CV or SPREAD.",
        "The drop distinguishes frequency by touch without splitting the four returns. Play favours a wider two-hand sweep."),
    "P044": (
        "Spectral Imprint", (12, 14, 12),
        "BASS through AIR form one continuous bank. Read ATTACK and DECAY at its outer ends and find SHIFT lower in the middle.",
        "The middle lanes open to a 16 mm pitch. ATTACK and DECAY move together to the left of the signed destination control.",
        "The lamps show positive weighted source contours before destination changes. Read them from bass to air even when OUT has moved elsewhere. ENV sums them at 0.22 each.",
        "One line preserves frequency order. The two middle grips remain separate at opposite stops. Play buys more room to change response while holding a band."),
    "P045": (
        "Slope Distortion", (10, 10, 12),
        "Trace UP and DOWN to U-CV and D-CV below the GAIN row. RASP ends the high bank. IN and MIX occupy the next row after the CVs. ROUND and EDGES sit below the gaps.",
        "Separate RASP by a vacant lane and lift it 14 mm above the slope pair. GAIN moves above the rise control.",
        "UP and DOWN lamps show manual requests alone. RASP lights on positive returned signal. A dark return can still carry negative edges.",
        "The 12.45 mm opposing pair keeps its CVs within 0.8 mm of the corresponding track axes. Play isolates RASP and avoids stacked cables during output swaps."),
}

DETAILS = {
    "P041-A": ("TRIG separates W-CV from EDGE.", "TRIG starts the timing pair after W-CV."),
    "P041-B": ("SWAP ends the column under JOIN.", "JOIN and SWAP share the right end."),
    "P042-A": ("I sits above Q between R-CV and UP.", "Read I then Q before the three outputs."),
    "P042-B": ("LOOP is the third track after DEPTH.", "LOOP rises between balance and modulation."),
    "P043-A": ("Set FLIP to the right of SPREAD.", "Set FLIP below the middle taps."),
    "P043-B": ("SPLIT sits beside F-CV above the two sends.", "Find SPLIT immediately above WET."),
    "P044-A": ("FLIP sits between the two time knobs.", "FLIP stands above the gap before SHIFT."),
    "P044-B": ("HOLD sits over the gap between VOICE and CARR, left of SHIFT.", "HOLD is third down between CARR and ENV."),
    "P045-A": ("LOCK sits left of GAIN.", "LOCK is below the residual track, clear of the slope pair."),
    "P045-B": ("Look for the red SIGN above U-CV. The offset U-CV name sits just right of the SIGN lead.", "SIGN ends the row beyond MIX."),
}

NOTES = {
    "P042-A": "DEPTH can light while the internal carrier is disconnected.",
    "P042-B": "LOOP responds to the positive part of the scaled UP return.",
    "P043-A": "Inversion precedes the return tracks, so check the positive half of the new polarity.",
    "P044-B": "HOLD captures before the faders. A held light can still dim under the hand.",
    "P045-A": "In LOCK, DOWN still shows its setting even though it now controls release.",
}


def mm(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def describe(layout, key, index, grouping, reject):
    ports = sorted((p for p in layout["parts"] if p["control"][0] in "io"), key=lambda p: (p["y"], p["x"]))
    order = " → ".join(p["control"][1:] for p in ports)
    if len({p["x"] for p in ports}) == 1:
        cable = "Patch down the left from the top. Dress the bundle left before playing."
    elif len({p["y"] for p in ports}) == 1:
        cable = "Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug."
    elif key.startswith(("P041", "P042")):
        cable = ("Start with the bottom pair. Patch the left column upwards, then dress its leads left "
                 "of the dial stack. Read down the column and across the foot.")
    elif key.startswith("P043"):
        cable = ("Patch the lower audio row first. Drop the upper leads between its sockets, "
                 "leaving SWEEP free on the left. Read the rows from the top.")
    elif key == "P044-B":
        cable = ("Patch the four lower sockets first. Feed the gate lead between the two inputs "
                 "and away from SHIFT. Read the gate first, then the foot.")
    else:
        cable = ("Read rows from the top, left to right. Seat the bottom sends first. Keep the CVs "
                 "parallel and drop their leads over IN and MIX, clear of the lower names.")
    layout["grouping"] = (grouping+" "+DETAILS.get(key, ("", ""))[index]).strip()
    layout["reach"] = layout["grouping"]+" "+reject
    layout["cable_path"] = cable+" "+order+"."
    return {m["check"]: m for m in layout["margins"]}


def publish(circuits, records):
    ledger = ["# Timbre · width decisions", "",
              "The bold HP is the preferred proposal. The earlier sketch is the savings baseline. "
              "Each reach entry gives the closest grip pair and actual / required clearance in mm. "
              "Follow a version for the rest of the limits, circuit links, names and comparison. "
              "[Review](review.md) · [How to read the panels](README.md). Physical hold applies.", "",
              "| Version | Front | Earlier | Compact | Play | Saved | Compact grip | Play grip |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c, row in zip(circuits, records, strict=True):
        key = row["key"]
        model, v = key.split("-")
        take = TAKES[key]
        name, old, small, large, lamp, reason = FAMILIES[model]
        if key == "P042-A":
            small = ("Find RATE high on the right with RANGE below it. Drop to BLEND on the left and "
                     "DEPTH on the right of the lower pair. The full column keeps both phase leads away from RATE.")
        prior = old[("Core", "A", "B").index(v)]
        first, second = row["layouts"]
        hp, wide = first["hp"], second["hp"]
        decision = (f"Compact at {hp} HP saves {wide-hp} HP against Play and {prior-hp} HP against "
                    f"the earlier {prior} HP sketch. "+reason)
        row.update(gesture=take.action, reject_test=take.reject, selection_reason=decision)
        lines = [f"# {name} · {v} · {take.title}", "",
                 "**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**", "",
                 take.action, "", take.listen, "", (lamp+" "+NOTES.get(key, "")).strip(),
                 "", f"**Choose by ear.** {take.choice}", "", "## Compare the same patch", "",
                 decision, "", f"**Try on both fronts.** {take.reject}", ""]
        limits = []
        for j, layout in enumerate(row["layouts"]):
            limits.append(describe(layout, key, j, (small, large)[j], take.reject))
            links = " · ".join(f"[{text}]({Path(layout[k]).name})" for k, text in VIEWS.items())
            lines.extend([f"### {layout['id']} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
                          "", layout["grouping"], "", layout["cable_path"], "",
                          links, "", layout["width_source"], ""])
        count = len(c["controls"])
        lines.extend([f"[Signal flow and {count} controls](../../C09/{key}.md) · "
                      f"[Parts by instance](../../C09/{key}.csv) · [Motion pairs and track ends](study.json) · "
                      "[Review at equal height](../review.md)", "", "## Read the controls", "",
                      "Both drawings retain the same printed names. Positions below run from up to down. "
                      "The contours pick out paths from the linked diagram. Block names in the study trace internal steps.", "",
                      "| Name | Role | Function |", "| --- | --- | --- |"])
        for item in c["controls"]:
            states = " · "+" / ".join(item["states"]) if item["states"] else ""
            lines.append(f"| {item['label']}{states} | {item['role']} | {item['function']} |")
        lines.extend(["", "## Calculated limits", "",
                      "Actual / required in mm. Span is the room remaining within 105 mm. Feature reports "
                      "the generator threshold. See the [screen definitions](../../panel-tools/README.md).", "",
                      "| Limit | Compact | Play |", "| --- | --- | --- |"])
        for test in sorted(set(limits[0]) | set(limits[1])):
            lines.append(f"| {test} | "+" | ".join(mm(t[test]) if test in t else "—" for t in limits)+" |")
        lines.extend(["", "## Rejected widths", "",
                      f"The body areas first fit the available support area at {row['rejections'][0]['hp']} HP "
                      "when packed without gaps. Each trial keeps y fixed and scales only x coordinates "
                      "by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.",
                      "", "| HP | Screen | Pair · actual / required mm |", "| --- | --- | --- |"])
        for trial in row["rejections"]:
            lines.append(f"| {trial['hp']} | {trial['why']} | {mm(trial['limit'])} |")
        (ROOT / row["comparison"]).write_text("\n".join(lines)+"\n", encoding="utf-8")
        ledger.append(f"| [{key}]({row['comparison']}) | {count} | {prior} | **{hp}** | {wide} | "
                      f"{prior-hp} | {mm(limits[0]['reach'])} | {mm(limits[1]['reach'])} |")
    (ROOT / "widths.md").write_text("\n".join(ledger)+"\n", encoding="utf-8")
