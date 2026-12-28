"""Listening and hand tests for the fifteen alternatives. Values describe the ideal model."""

NAMES = {121: "Shoreline", 122: "Bookends", 123: "Margins", 124: "Cross Stitch", 125: "Footnotes"}

# Gesture, patch, simultaneous hand test and reason to keep or defer.
NOTES = {
    "P121-Core": (
        "Draw the melody once. Move TIDE to trade beats between two drums while V5 hovers near the split.",
        "Run on RATE with CLK empty. Send CV through an attenuator to pitch, LOW to a kick and HIGH to a rim. Set V1–5 to 1, 4, 2, 5, 3 V. With SEA at zero and TIDE at 3 V, listen for kick, rim, kick, rim, rim. Raise TIDE just past the last note to give that beat to the kick.",
        "Patch SEA and both voices. Ride TIDE past all five values while nudging V5. Reject a tempo change, a missed hit or two hits on one arrival. Repeat slowly around the nominal tie.",
        "Try this first for a two-drum kit. A single boundary rewrites the rhythm without touching five switches as on B. Check the actual crossover before relying on ties."),
    "P121-A": (
        "Set a drum split with TIDE and pull V5 away from it to spread the hits across stereo.",
        "Route HIGH and LOW to different drums and their mix to a panner. Scale bipolar DEPTH for its CV input. With TIDE at 3 V and SEA at zero, a 1 V step gives −2 V, a 4 V step +1 V. Move SEA after the hit. Its position can change while the chosen drum stays latched.",
        "Leave CLK empty and patch both drums, SEA and DEPTH. Sweep TIDE through V5 as the other hand raises V5. Reject contact with RATE or a snared DEPTH lead. Check pan direction at both extremes and one hit per beat.",
        "Prefer A when distance should move a sound between beats. Core gives the destination only. Check the panner range before exposing it to the proposed ±7.5 V extremes."),
    "P121-B": (
        "Raise REST3 under the third fader. Let the melody cross the silent beat and sweep TIDE across the remaining accents.",
        "Take CV to a filter, HIGH to a clap and LOW to a kick. Run on RATE. Raise REST3 and REST5 and sweep SEA around zero. Expect three strikes but five filter positions per lap. Drop REST3 to PLAY to hear which drum now owns it.",
        "With SEA and both drum leads down, hold V5 low, move TIDE and flip REST3. Finish switch bounce at least 5 ms before arrival. Reject a touched RATE knob, a missing pitch step or any strike on a rested visit.",
        "Keep B for breaks where the pitch must continue. Moving the Core boundary cannot remove both drums. Defer live punching until the lever and decision timing are checked."),
    "P122-Core": (
        "Drop HIT3 and shorten the next phrase with SPAN. Listen for the centre accent to disappear.",
        "Patch HEAD and TAIL to two pitches, GO to an envelope and MEET to a bell. Set five positions and disable only HIT3. At the third lamp, turn SPAN to four. The bell fills that hole once, then stays quiet through two four-step laps.",
        "With all four destinations connected, change five to four while flicking HIT3. Keep RATE fixed. Reject a hidden centre lever, a moved tempo knob, an early change of length or a second bell.",
        "Start here for a canon with a separate centre accent. Unlike A, the return pitch needs no second trigger voice. Test the five-to-four transition before adding more controls."),
    "P122-A": (
        "Use one HIT row twice. Pick an off-centre step, then listen for the same switch from the far end.",
        "Send GO and BACK to two percussion sounds with HEAD and TAIL setting their pitches. At length five leave only HIT2 on. Hear GO on beat two and BACK on beat four. Turn to four at the centre. On the next lap BACK moves to beat three while GO remains on two.",
        "Patch all five outputs including MEET. Move SPAN and add HIT3 without brushing RATE. Allow eight stable 1 ms switch samples. Reject a blocked lever or a missing second trigger when both readers meet on an enabled step.",
        "Choose A for a mirrored rhythm from one pattern. Core cannot articulate the return independently. Keep the two trigger paths separate to hear a coincident hit."),
    "P122-B": (
        "Push TAIL one more step back between clocks with SHIFT, then bring the duet home with RST.",
        "Patch HEAD and TAIL to two voices, GO and MEET to indicators, SHIFT to a pulse source. At five, the first clock gives positions 1 and 5. One SHIFT gives 1 and 4 silently. The next clock gives 2 and 3. Reset to recover opposite ends.",
        "Keep requests at least 5 ms apart. With SHIFT connected, move SPAN from five to four while changing HIT3. Reject lost access, a moved RATE knob, a HEAD jump on SHIFT alone or a spurious GO or MEET.",
        "Save B for moving phase against an unbroken forward line. A adds a reverse rhythm but cannot displace TAIL. Verify offset reduction at wrap and reset priority."),
    "P123-Core": (
        "Bring HI1 and LO1 to the same voltage, then cross them. One beat flattens and opens again.",
        "Send a slow triangle to IN and FIT to cutoff. Monitor EDGE and listen to FLOOR and CEIL as two pitches. Pause CLK on the first pair. At IN of 3 V, move the two bounds from 1 and 4 through 2 and 2 to 4 and 1 V. FIT should read 3, 2, 3 V and EDGE rise only in the middle of these three readings.",
        "Fill every socket. Pull HI1 down and LO1 up to the inner physical stops. Move each alone, then set both to the same fractional height. Reject finger contact, exchanged column numbers or FLOOR above CEIL.",
        "Try Core first to carve a contour out of an incoming phrase. Cross Stitch trades two sources but never limits an outside melody. Check EDGE chatter near equality."),
    "P123-A": (
        "Close a pair on one note. Reopen it under a high FLIP gate and play the incoming phrase upside down.",
        "Feed IN to the limiter, FIT to pitch and a held gate to FLIP. Set bounds at 1 and 4 V. For IN at 3 V, FIT moves from 3 to 2 V on the gate. Raise IN to 5 V. The clamped 4 V reflects to 1 V and EDGE goes high.",
        "Dress FLIP and all other leads. Pinch the inner ends of HI1 and LO1, then move one while toggling the external gate. Reject coupled tips, a hidden gate name or a reflected result outside the sorted pair.",
        "Keep A when inversion needs to follow a moving interval. Core can only stop at its wall. Check the reflected endpoints with a stationary clock."),
    "P123-B": (
        "Open the first pair to make a note louder. Trade the two bounds without changing the ending loudness.",
        "Patch FIT to a voice and GAP to its unipolar VCA. Set IN at 3 V. Draw 1 and 4 V, meet at 2 V, then swap to 4 and 1 V. GAP should move from 3 through zero to 3 V. The middle beat closes even though FIT still supplies a pitch.",
        "Load the two jack columns including GAP. At the facing stops of HI1 and LO1, move each alone. Reject a bumped neighbour, an unreadable GAP versus FIT or a negative width after crossing.",
        "Choose B for phrasing by interval width. EDGE on Core only says whether limiting is active. Verify residual gain with the pair closed."),
    "P124-Core": (
        "Draw two opposite staircases. Match A1 to B1 by sight to bring in an accent once per lap.",
        "Patch X to a slow 0–5 V triangle source and LEFT and RIGHT to two filter cutoffs. Take JOIN to a rim. At 1 and 4 V, the outputs meet at 2.5 V each halfway through the trade, yet the rim should stay quiet. Match the sources to get the rim on a clock.",
        "Fit X, JOIN and both outputs. Compare equal fractions along A1 and B1. Move A1 alone. Reject a disturbed B1, lost row alignment, or a JOIN caused only by crossing the outputs.",
        "Audition Core for two moving voices with a constant pair sum at each step. Margins sorts values instead. Check each endpoint as well as the sum because errors can cancel."),
    "P124-A": (
        "Trade two moving pitches against a third voice that follows their midpoint.",
        "Take LEFT, RIGHT and SUM to three pitch inputs through equal attenuation. With A1 at 1 V and B1 at 4 V, move X from zero to 5 V. Expect the outside pair to swap while SUM stays at 2.5 V. Raise A1 by 1 V to move the centre up by 0.5 V.",
        "Patch SUM beside the stereo pair, X and JOIN. Match A1 and B1 visually, then move only A1. Reject a hidden SUM label, a bumped lower slider or a centre voice that follows X.",
        "Keep A as a three-voice study. SUM is the mean, so Core would need external averaging. Check scaling before treating it as a pitch reference."),
    "P124-B": (
        "Catch the blend with STAY and change a source beneath it. Release to rejoin the moving crossfade.",
        "Set one pair to 1 and 4 V and raise STAY at X of 2.5 V. Move X to 5 V. LEFT and RIGHT should remain together at 2.5 V on that pair. Advance to 2 and 4 V and expect both at 3 V. Release to hear 4 and 2 V.",
        "With X, STAY, JOIN and both outputs fitted, match A1 to B1 and adjust A1 alone. Reject a displaced B1, a blocked STAY plug or frozen addresses. Reset with STAY high and check that zero weight persists until release.",
        "Reserve B for a held balance across changing steps. A keeps only the mean steady. Check for slow drift during the longest intended gate."),
    "P125-Core": (
        "Underline one bass note in six. Drop in a second with SET3 while the fast line keeps moving.",
        "Feed LINE to cutoff, NOTE to bass pitch, MARK to its envelope and BACK to a hat. Enable only SET5 and put V5 at 4 V. In twelve clocks count two bass attacks and ten hats. NOTE starts at zero and should retain V5 after its first visit.",
        "Hold V3 at bottom. With LINE, NOTE and MARK patched, raise SET3 before its visit, leaving at least 5 ms after bounce. Reject a shifted V3, a lost hat on an unmarked beat or a stored value from step two.",
        "Try Core for a sparse bass under a busy line. Shoreline B leaves gaps but cannot remember the pitch. Check drift over the longest rest."),
    "P125-A": (
        "Add a marked note between two others and listen for the last pitch to pass from NOTE to PREV.",
        "Patch NOTE and PREV to separate voices and MARK to an envelope. Enable SET1 and SET5 with V1 at 1 V and V5 at 4 V. After the first mark expect 1 and 0 V. After the fifth visit expect 4 and 1 V. An unmarked step should change only LINE and the rhythm.",
        "Also patch LINE. Hold V3 down, add SET3 with 5 ms of quiet contact before arrival and keep V3 still for 3 ms after. Reject a bumped fader or PREV copying the new pitch instead of the old one.",
        "Keep A for two-part motion between successive marks. Core retains one value. Check that the two writes stay separate and both memories clear on reset."),
    "P125-B": (
        "Use READ to borrow a single beat for the bass without leaving a switch up.",
        "Leave only SET5 up. Send LINE to a filter, NOTE to pitch and MARK and BACK to contrasting drums. Hold READ high across the third arrival only. Expect MARK on three and five, BACK on four and NOTE at V3 until five. Next lap only five is marked.",
        "Fit READ and the output leads. Hold V3 low, try SET3 before its visit, then lower it and repeat by gate alone. Finish bounce 5 ms early and keep READ stable 0.5 ms either side. Reject a blocked switch, a second write or any pulse on release alone.",
        "Choose B for temporary fills over a stored pattern. A remembers history but cannot admit an outside gate. Check late edges around the sampling window."),
}

LAMPS = {
    121: "The lit red fader marks the current pitch. It does not identify the drum.",
    122: "The red lamp follows HEAD only. Count backwards for TAIL. The continuous SPAN dial requests three, four or five clockwise. Let two readings settle outside the ±0.02 hysteresis at each third before wrap.",
    123: "Both red tips light in the active column. HI and LO name physical rows. FLOOR and CEIL tell which voltage is lower and higher.",
    124: "Both red tips identify the source column. JOIN compares their voltages before the trade, within a nominal 100 mV window.",
    125: "The lit red fader follows LINE. Read the ON levers for marks and listen to NOTE for the last write.",
}
