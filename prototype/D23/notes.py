"""Player tasks, comparison and rejection exercises. All results are predictions."""

# Patch and hand sequence, nearest alternative, reject exercise, curation.
NOTES = {
    "P111-Core": (
        "Set the four gains high. Feed 1, 2, 3 and 4 V to IN1–4. Let NOW and LAST move two filters on a drone. "
        "After one turn pull GAIN2 down for a visit. Listen for a dark second beat on NOW, then on LAST one lap later.",
        "LAST reads 0 V throughout the first lap. Unlike Palimpsest, each address has its own source and replaces the entire value.",
        "Fit all eight plugs. Rest a finger on GAIN3 and bottom GAIN2 as the first lamp lights. Reject if either monitor lead catches the hand or both voices lose beat two together.",
        "Keep as the simplest demonstration of a one-lap answer. Check read-before-write with a slow clock first."),
    "P111-A": (
        "Send NOW and LAST to separate pitch monitors. With KEEP2 at REC, capture 3 V on IN2 at full gain. "
        "Raise KEEP2. Pull GAIN2 to zero and then halfway on successive laps. Look for two different NOW values against the same 3 V reply.",
        "Core forgets the old answer on the next visit. KEEP can pin one reply while the other three keep circulating. Protecting an empty slot preserves zero.",
        "Plug all sources and both monitors. Brace GAIN3, drop GAIN2 and reach KEEP2 without catching KEEP3. Return to REC before a visit. Reject if LAST changes before the following visit.",
        "Shortlist for live counterpoint if the KEEP and REC ends are easy to find with the lamp at either stop."),
    "P111-B": (
        "Send DIFF to a bipolar pan input centred at 0 V. Monitor NOW and LAST. Prime IN2 at 4 V and full gain. "
        "Drop GAIN2 for a lap, then restore it. Expect about −4 V, then +4 V and finally centre as the two readings agree.",
        "Core needs an external subtractor for direction. Here an unchanged loud note and an unchanged rest both sit at centre after priming.",
        "Dress all nine cords. Hold GAIN3 fixed while cutting two and follow DIFF back by sight. Reject if the centre lead hides the gain pair or the sign follows LAST minus NOW.",
        "Keep for spatial patches with a signed destination. Defer for positive-only modulation and check first-lap offsets against the empty memories."),
    "P112-Core": (
        "Set V4 low and the other four tracks high. Reset to prime COPY. Patch a slow positive triangle to PEN and compare LIVE and COPY on two traces. "
        "Lift INK4 for one visit, lower it, then move V4. LIVE should follow on beat four while COPY repeats the captured height.",
        "Carbon takes a fresh reading every visit. Here the default HOLD position preserves the mark and leaves the live row editable.",
        "Fit PEN, LIVE and COPY. Hold V4 at its lower stop, raise INK4 during beat three and lower it before the next four. Rest on INK5 for a second pass. Reject a moved V4, an armed five or a partial reset row.",
        "Lead with this version for teaching selective recording. First verify that reset publishes all five values together."),
    "P112-A": (
        "Set V4 to zero and V5 to 1 V. Prime, feed 3 V to PEN, then arm four and five. "
        "Raise WIPE 2 ms before four and keep it high through five. Compare COPY with LIVE. Four should return to zero while five records 3 V.",
        "Reset would re-prime the whole row. WIPE wins once over INK on the next visit. Further edges coalesce while the request is pending.",
        "With all sockets filled, pin V4 low and switch INK4 beside the raised INK5. Trace WIPE separately from RST. Reject if five also clears or the next armed four fails to record after WIPE is low.",
        "Prefer for live correction when a player can cue the next address. Check near-edge timing before using it for a single missed note."),
    "P112-B": (
        "Patch WROTE to a trigger input that accepts 3.2 V. Prime at 1 V except V4 at zero. "
        "Hold PEN at 3 V, arm only four for two laps and watch COPY settle above LIVE. Expect a 1 ms accent on both visits even though the second value repeats.",
        "A comparison of LIVE and COPY cannot tell when the memory was written. WROTE marks a committed sample, including equal codes.",
        "Patch every jack. Brace low V4, flip INK4 back to HOLD before the third pass and check INK5 did not move. Reject a hidden WROTE legend or an accent during prime or the held visit.",
        "Keep as an accent source for sparse writes. Test failed conversions separately because a plausible stale reading can still commit."),
    "P113-Core": (
        "Set LOSS1 high, LOSS4 low and the middle pair between them. Feed 4 V to IN and hold LOAD for four beats. "
        "Release LOAD and stop the clock. Watch CELL1 and CELL4 diverge, then restart and compare the filter on READ to the four taps.",
        "Glasshouse tries to retain the last point. Patina makes the time between visits audible. Up increases loss, so the lower end gives the long tail.",
        "Connect all four CELL leads and READ. Reinsert LOAD while moving LOSS4 to minimum beside stationary LOSS3. Reject a snag, a jump on three or tails that pause when CLK stops.",
        "Keep as a decay study. Rank after checking whether leakage masks the slow end."),
    "P113-A": (
        "Feed 4 V and hold LOAD high. Stop on two. Send a high gate to DRY for 8 ms. Follow the four CELL traces as they drain. "
        "Release DRY, leave LOAD high briefly and listen for just the second tone to swell again on READ.",
        "Unlike a reset, DRY preserves the address. Its fast drain vetoes charging. Releasing it immediately restores the individual rates.",
        "Fit the tap bank and DRY. While DRY is high, reconnect LOAD and slide LOSS4 down without moving LOSS3. Reject a charged tap during the veto or a return on another address.",
        "Reserve for abrupt phrase endings. Verify that a held LOAD cannot mask the drain and that clearing does not advance the scan."),
    "P113-B": (
        "Connect MEAN to the level of a drone and READ to its filter. From reset, load only one cell near 4 V and lower LOAD. "
        "Start with slow loss and raise LOSS4 on a later four-cell pass. Compare the smoother loudness fall with the stepped filter.",
        "READ alone depends on address. MEAN includes the three empty cells too, so a lone 4 V tap should give about 1 V immediately after charging.",
        "Plug all four taps and both mixes. Trace MEAN, reinsert LOAD and pull LOSS4 to the bottom beside LOSS3. Reject if the patch disturbs three or if MEAN steps with CLK while the four measured voltages stay steady.",
        "Shortlist for linked dynamics. Check the average against four simultaneous tap readings with the clock parked."),
    "P114-Core": (
        "Reset, feed 4 V, set DUB2 to half, DUB3 to zero and DUB4 to full. Listen to LOOP and OLD through separate filter inputs. "
        "On successive second beats expect LOOP near 2, 3 and 3.5 V. Raise HOLD for one lap. Both monitors should agree at 3.5 V there.",
        "Carbon scales only the new sample. DUB sets how much of the difference to add, so a half setting approaches the target across visits.",
        "Fit both monitors. Keep one finger at the foot of DUB3 and move two and four to opposite ends, then reverse them. Reject if the protected step drifts or the outside fingers dislodge the middle one.",
        "Lead with the half-weight exercise. Qualify the zero endpoint and small residual steps before trusting long fades."),
    "P114-A": (
        "Write a 1 V row at full weight. On the next lap overwrite with 4 V and pulse UNDO during beat three. "
        "Leave the weights high. At the next one, both OLD and LOOP should return to 1 V for all five beats. Expect writing to resume the lap after.",
        "HOLD alone freezes mistakes. UNDO recalls the complete pre-lap snapshot before reading OLD, consumes it and protects that restored lap from new writes.",
        "Connect UNDO and both monitors. On a second trial hold DUB3 at zero, oppose two and four and request recall with HOLD high. Reject a moved centre or a mixed row after the boundary. A request without history should do nothing.",
        "Keep for rehearsing risky passes. Check the boundary case under HOLD and make sure a spent snapshot cannot be recalled twice."),
    "P114-B": (
        "Raise ODD before the first clock. Start from zero with IN at 4 V, DUB2 halfway and three down. "
        "Watch LOOP on the second beat of four laps for 2, 2, 3, 3 V. Drop to ALL halfway through an answering lap and listen for the next downbeat.",
        "Unlike a sustained HOLD, ODD alternates writing and listening automatically. The lever latches at one. Parity advances even through a held lap.",
        "Patch both monitors. Park DUB3 low while two and four trade ends. Then hold two and change ODD during beat three. Reject an immediate write on an inhibited lap or confusion between ALL and HOLD.",
        "Prefer for call and response when the player can count the wrap. Test parity through a whole lap of HOLD since there is no separate odd-lap lamp."),
    "P115-Core": (
        "Patch a rising 0–4 V ramp to IN and SHUT to a trigger monitor. Make OPEN2 short and OPEN3 long, then swap them. "
        "Compare where H2 and H3 freeze with SCAN. Set OPEN4 long and shorten the beat to 100 ms so the next clock cuts it off.",
        "Patina decays after release. Here the end of a moving window chooses the point to keep. A forced close should still mark that moment once.",
        "Fit all four holds and both common outputs. Trade the lengths of two and three while watching SHUT. Reject a covered number, two pulses on the cut or H4 still moving after H1 starts.",
        "Keep as the timing reference. Examine closes near the clock edge and allow for hold droop."),
    "P115-A": (
        "Clock at 100 ms per beat with a ramp at IN. Start LAG low, then turn clockwise toward 179 ms. "
        "Watch H3 and SCAN as the delay outlasts the beat. Extend one beat to 400 ms to hear the late opening and see SHUT return.",
        "Shortening OPEN still admits the start of a ramp. LAG skips the beginning for every cell. A cancelled opening retains the tap and produces no close pulse.",
        "Fit H1–4, SCAN and SHUT. Alternate OPEN2 and OPEN3. Pin three while turning LAG through cancellation. Reject if the pinch nudges a window, a cancelled beat pulses or SCAN skips the retained address.",
        "Reserve for late sampling. Check cancellation before judging short windows and reject timing claims inside the ±50 µs interval around the next clock."),
    "P115-B": (
        "Feed a repeating ramp to IN. Drive a second VCA from AIR and a trigger scope from SHUT. "
        "Lengthen OPEN3 while shortening OPEN2. Listen for longer sound only while H3 moves. Cut a long fourth window early with the next clock.",
        "SHUT identifies an instant. AIR gives the entire tracking interval, including the early fall and the low blank before another cell can open.",
        "Fit every hold and the three shared outputs. Follow AIR separately from SHUT while two and three trade ends. Reject if the cords hide OPEN3 or AIR bridges two adjacent cut-short apertures.",
        "Shortlist for motion-gated layers. Check the blank with a scope before deciding whether the receiving VCA responds fast enough."),
}

# Arrangement, hand access and what to watch on the illuminated tracks.
BANKS = {
    "P111": ("Carbon", (10, 10, 10), 4,
             "Work across four input columns. Read the clock pair above the two replies in the lower left.",
             "Move the common clocks and replies to the left. Reach directly down the gain columns to patch a new source.",
             "Keep the four source cords below the strokes. Take the two monitor leads out together to the left.",
             "Watch the lit gain for the current sample. The light does not say whether a slot contains a reply."),
    "P112": ("Stencil", (12, 12, 12), 5,
             "Set the values from above. Drop to each matching INK lever, then past PEN to the monitor pair.",
             "Reach INK from above without crossing a value. Follow the left stack down from timing to recording and monitoring.",
             "Let PEN hang below the switches in Compact or against the left edge in Play. Route LIVE and COPY together.",
             "Follow the travelling lamp to anticipate four. Read the lever itself for INK above and HOLD below."),
    "P113": ("Patina", (10, 10, 10), 4,
             "Trace LOSS to CELL and reach below the clock pair to find IN, LOAD and READ in that order.",
             "Approach LOAD from the left. The four CELL leads drop straight below the wider loss bank.",
             "Take the CELL cords down first. Bring the common LOAD cord out in front so it can be pulled without lifting a tap.",
             "Glance at the lit LOSS slider for the READ address. All four memories keep leaking between visits."),
    "P114": ("Palimpsest", (12, 12, 12), 5,
             "Rest on the third track above the divide between timing and recording. Compare OLD and LOOP side by side under IN and HOLD.",
             "Trace timing, source and hold down the left side to the two monitors. Approach the middle weight from below.",
             "Dress the monitor leads together below OLD and LOOP. Keep HOLD separate from the clock lead on the way out.",
             "The lit weight shows the visited slot. Read the cap height for the overdub fraction. Listen to the monitors to check for a write."),
    "P115": ("Glasshouse", (10, 12, 10), 4,
             "Follow each OPEN to its H tap. Read the input beside timing above the lower SCAN and SHUT pair.",
             "Reach the timing and source stack at left. Follow it down to SCAN and SHUT without crossing the four hold leads.",
             "Take H1–4 down in order. Run SHUT outside the tap bundle to the pulse monitor.",
             "Follow the lit OPEN for the current cell. Use SHUT to locate closure since the lamp stays on for the beat."),
}

EXTRAS = {
    "P111-A": ("Set KEEP above its gain.", "Flip KEEP between the gain and its input."),
    "P111-B": ("DIFF finishes the bottom row.", "DIFF ends the left stack below LAST."),
    "P112-A": ("WIPE lies to the right of PEN.", "Find WIPE under PEN before reaching LIVE."),
    "P112-B": ("WROTE sits to the right of COPY.", "Trace WROTE to the foot of the left stack."),
    "P113-A": ("DRY is beside RST, above READ.", "Find DRY below RST before reaching IN."),
    "P113-B": ("MEAN is directly above the READ area.", "Trace MEAN below RST and above IN."),
    "P114-A": ("Find UNDO alone under the clocks.", "Reach UNDO between HOLD and OLD."),
    "P114-B": ("Check ODD under DUB3.", "Set ODD above the first slot at the wrap."),
    "P115-A": ("Reach LAG above the two centre tracks.", "Pinch LAG beside OPEN4 with the free hand."),
    "P115-B": ("AIR sits on the right of SHUT.", "AIR finishes the stack under SHUT."),
}

TRADE = {
    "P111": "The short move from timing to the replies keeps both time references together. Play makes frequent source swaps easier to trace.",
    "P112": "The lever row sits between the marks and their destinations. Play is preferable for a player who reaches the levers from above.",
    "P113": "The lower LOAD patch is reachable across the four taps. Choose Play for repeated repatching without crossing those leads.",
    "P114": "The short three-finger span preserves the centre anchor. Play leaves more room if a finger overhangs that lane.",
    "P115": "The adjacent SCAN and SHUT sockets keep the audible and visible checks together. Play isolates their cables from the hold bank.",
}
