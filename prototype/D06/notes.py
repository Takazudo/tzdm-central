"""Playing scores, selection criteria and distinct hand tests for the tone sources."""

# Title, earlier widths, two ways of reaching the same controls, cue, failure to watch.
FAMILIES = {
    "P026": (
        "Alternating Sync Duet", (12, 12, 12),
        "Keep the left two strokes together. Find BOTH above the right end of the row. The four monitor plugs sit above the pitch leads.",
        "Follow pitch down the left and listen along the foot. The high right corner takes BOTH farther from the crossing hands.",
        "Set FREQ and centre-click TUNE against ROOT. Glance at BOTH before crossing hands. ALT gives each triangle every other reset. ALL gives both every reset.",
        "Check for missing restarts at pitch extremes. Compare A and B separately because opposed triangles can cancel in PAIR."),
    "P027": (
        "Vowel Packets", (10, 10, 10),
        "Reach from VOWEL through LENGTH to ATTACK above the two patch rows. The pitch knobs stay up at the head.",
        "Keep one hand at the left column for source changes. The other can approach ATTACK from below with no plugs at its foot.",
        "Set FREQ near 55 Hz on BASE and fine-tune once. Glance back at the TUNE tick after each attack. A fresh wrap can cut short the previous window.",
        "Listen for a click on restart. Compare the inverted BURST onset against BASE after startup, allowing for the clear interval."),
    "P028": (
        "Drawn Cycle", (18, 18, 18),
        "Read the whole contour left to right above a single cable row. PITCH and RESET start that row, RAMP and DRAW finish it.",
        "Run every cord down the left. Reach from below to the wider six-point bank and turn EDGE from above with the other hand.",
        "Set FREQ and TUNE first. Read H1 through H6 without a break. The rising step on the inverted RAMP marks wrap. Turn EDGE clockwise to soften DRAW.",
        "Repeat high in the range to expose extra plateaux. After RESET goes low then high, ignore the incomplete interval and judge the next full scan."),
    "P029": (
        "Harmonic Lock", (14, 10, 14),
        "Set CENTER at the top, then reach down and right for RANGE. Flip X3 from the left as the other hand lowers GLIDE. Monitor leads exit above the source row.",
        "Find X3 beside the moving GLIDE hand, well below the separate capture knobs. Follow the patch column down to MIX.",
        "Use a clean ±2 V sine. Mark CENTER and RANGE once. Flip X3 up for 2X or down for 3X. Watch ERROR while listening to MIX. GLIDE plus G-CV selects three response regions.",
        "Loss of edges can drive ERROR positive and stall tracking. A zero crossing on ERROR alone cannot prove a lock."),
    "P030": (
        "Mutual Pull Drone", (12, 12, 14),
        "Feel three close pitch handles on one line. Find PULL by the gap and its 6 mm lower stop. The patch rows sit below all four.",
        "Approach PULL on its own far-right stroke, 16 mm lower than the pitch bank. Leave inputs at left and tap all four monitors below.",
        "Centre SKEW first. Glance at RING and set COLOR for a bright SUM. Positive skew raises B and lowers C. Check pitches on ONE, TWO and THREE ahead of the sum filter.",
        "A stationary trace can mean a stalled ramp. Require two reversal slopes on each output and recover the separate rates when PULL returns to the foot with TUG at zero."),
}

# Patch, distinguishing action, trial with leads fitted, curation, Compact and Play cues.
SCORES = {
    "P026-Core": (
        "Listen to PAIR over a 110 Hz ROOT. Select ALT, raise RATIOA and lower RATIOB to unequal non-integer ratios. Fade from A to B and stop halfway. Compare the rough two-cycle pulse with ALL.",
        "Choose this over Vowel Packets to move two continuous voices against one timing reference.",
        "Patch A-CV and B-CV. Cross the ratio hands to opposite stops, ease RATIOB back as BLEND rises and reject any accidental change of BOTH.",
        "Lead with the dry duet. Check for an 18.18 ms reset interval per voice in ALT before interpreting the undertone.",
        "The A and B taps sit between the three lower plug axes.", "Use the last red socket for PAIR."),
    "P026-A": (
        "With BLEND centred in ALT, send SKIP low for the first two ROOT wraps and high across the third and fourth. A should run free on three, B restart on four and A return on five even if high persists.",
        "Unlike changing BOTH, a sampled omission leaves the next destination intact. ALL omits both for that beat. A sampled low rearms SKIP.",
        "Cable both ratio CVs and SKIP. Spread the ratios under a held gate, ride BLEND against B and return to the SKIP lead without brushing BOTH.",
        "Keep for deliberate gaps. Reject the rhythm if a held high repeats the omission. A short gate between samples can vanish.",
        "SKIP ends the low row beside B-CV.", "SKIP ends the input column beside ROOT."),
    "P026-B": (
        "Keep ALT and a steady ROOT. Detune the two ratios above unison. Move A-CV and B-CV in opposition. Lift CROSS slowly and pan BLEND while comparing each triangle with PAIR.",
        "Each triangle now bends the other voice in both reset modes. BLEND can expose those sidebands without weakening the modulation.",
        "Patch both CVs. Take the ratios to opposite ends with BOTH fixed. Pin CROSS low, sweep BLEND, then reverse those two fingers. Reject if a neighbouring cap moves.",
        "Keep as the abrasive option if both slopes recover at low CROSS. Check the negative FM peak before judging extremes.",
        "CROSS finishes the short four-stroke run.", "The extended right pair separates depth from mix."),
    "P027-Core": (
        "Monitor BURST over a low BASE. Begin with a short LENGTH and fast ATTACK. Raise VOWEL as LENGTH opens, then soften the onset. Look for a moving spectral peak at unchanged packet spacing.",
        "Unlike the duet, this voice gives the hand separate control over how a high tone enters and leaves each low cycle.",
        "Patch V-CV and L-CV. Sweep LENGTH against ATTACK, then ride VOWEL with LENGTH held. Reject any movement of TUNE or change of BASE pitch.",
        "Use as the first articulation study. If a long attack swallows a short chirp, extend LENGTH before judging silence.",
        "BASE and BURST form the lower pair.", "Trace the last two jacks to compare timing with sound."),
    "P027-A": (
        "Listen to BURST, then feed a sustained spoken vowel to INSERT. Stretch LENGTH across the consonants. Raise ATTACK to soften the slices. Sweep VOWEL and listen for unwanted internal carrier bleed.",
        "The socket substitutes the sound inside the window. The internal carrier still syncs. A silent plug should silence the packet.",
        "Leave both CVs and INSERT connected. Move LENGTH and ATTACK together while checking BASE. Remove INSERT and sweep VOWEL with LENGTH fixed. Reject a shifted TUNE pointer.",
        "Keep for external textures. Check the changeover click at low monitor level before treating this as a live switch.",
        "INSERT starts the upper row beside the two returns.", "INSERT separates modulation from the monitors."),
    "P027-B": (
        "Set a long bright BURST and hold BASE at 55 Hz. Compare ALL with ODD. Expect the first qualified packet and every other one after it, roughly 36 ms apart in ODD.",
        "This halves the launch rate while leaving carrier sync and age clearing active on every wrap. Changing FREQ would move both pitches.",
        "With V-CV and L-CV present, hold LENGTH at each stop while flipping ODD both ways. Sweep ATTACK and LENGTH together. Reject a shifted cap, BASE pitch or fine pointer.",
        "Retain as a pulse accent. Allow the switch to settle before startup and reject a missing first odd launch.",
        "Check the lever directly over ATTACK.", "Approach ODD high from the right, away from the lower strokes."),
    "P028-Core": (
        "Scope DRAW against RAMP. Push H4 alone to the top, then lift H3 and H5 into a crest. Roll EDGE clockwise while holding H4. Restore the sharp end and count one fourth-slot plateau.",
        "Unlike the packet window, six direct levels let the hand draw more than one crest per cycle.",
        "Cable DRAW and RAMP. Skim all six caps, pinch H4 between stationary H3 and H5 and ride EDGE. Reject a split into two apparent banks or a displaced neighbour.",
        "Lead with this version. Check that six equal settings settle toward silence after DC removal.",
        "H4 is just right of centre.", "The jack column leaves a clear approach from the foot of H4."),
    "P028-A": (
        "Raise H4 with EDGE bright. Switch MIRROR from FWD to BACK. Look for two inner crests between forward RAMP wraps. Raise H6 alone to see one joined crest at the turn.",
        "BACK reads both slopes of a triangle. It joins the end visits, unlike a second forward pass.",
        "Plug both monitors. Sweep the six caps and isolate H4. Change MIRROR above the bank, then soften EDGE while holding H4. Check H3 and H5 for movement.",
        "Keep for symmetrical motion. Ignore the changeover cycle, which can skip a height. Reject a changed RAMP period.",
        "MIRROR sits between TUNE and EDGE.", "Reach past H5 to reverse the scan."),
    "P028-B": (
        "Set six equal mid heights and monitor DRAW against RAMP. Leave WRITE empty to find a zero dip, then apply 0–5 V slowly. Turn MARK to about seven twelfths of travel and confirm movement in slot four.",
        "MARK continuously selects a replacement. An empty input still forces zero there. The selected lamp keeps reporting local travel.",
        "Patch DRAW, RAMP and WRITE. Skim H1–H6. Hold H4 at each stop while turning MARK from slot three to four and back. Hold H4 and roll EDGE. Reject a moved neighbour or ambiguous slot.",
        "Keep for modulation with a scope. MARK has no detents or printed sectors. Approach sector four from both directions and verify its centre on DRAW before relying on recall.",
        "The staggered dials place MARK above H4.", "Find MARK between the fine dial and bandwidth."),
    "P029-Core": (
        "Feed 110 Hz into AUDIO. Raise RANGE and listen to TRACK at 220 Hz in 2X, then 330 Hz in 3X. Raise BLEND towards wet and extend GLIDE. Step to 165 Hz and listen for the approach to 495 Hz through MIX.",
        "The chase follows a played reference. Unlike hard sync, the route to a new harmonic is itself audible.",
        "Connect AUDIO and G-CV. Lower GLIDE as you flip X3, then raise BLEND while holding GLIDE. Reject a moved RANGE mark or an unreadable throw.",
        "Keep for monophonic lines. Time capture, overshoot and loss of lock against the expected 220 and 330 Hz plateaux.",
        "Use the outside left finger for X3.", "Approach the lever sideways below CENTER."),
    "P029-A": (
        "Select 3X and catch 330 Hz from a 110 Hz input. Raise HOLD before a rest, mute AUDIO and compare the held TRACK with moving ERROR. Restore AUDIO before releasing the gate.",
        "The store freezes tuning after the capture range control. A long glide would continue following the live filter.",
        "Patch HOLD, AUDIO and G-CV. Flip X3 against a falling GLIDE before the rest. Release HOLD as BLEND rises, with RANGE still at its mark.",
        "Keep for rests only if drift and the reacquisition jump are acceptable. Startup reset takes precedence over HOLD.",
        "The extra width carries HOLD at the right end of the low row.", "Find HOLD immediately above TRACK."),
    "P029-B": (
        "Select 2X and catch 220 Hz from a 110 Hz input. Let the square settle for one second. Raise BLEND fully wet and sweep FOLD. Compare the returning corners in MIX with the direct square on TRACK.",
        "The wet path integrates and bends the square. The independent monitor keeps the original timing available.",
        "Patch AUDIO and G-CV. Flip X3 while lowering GLIDE. Move FOLD against BLEND without nudging RANGE or losing sight of ERROR.",
        "Keep if both knees are visible after settling. A clipped square or a level change alone fails the test.",
        "FOLD follows the wet control.", "Use the right edge to index FOLD beside BLEND."),
    "P030-Core": (
        "Listen to SUM with three slightly different pitches. Select LOOP, raise PULL until the beats narrow and disturb B. Keep C parked. Compare recovery in LINE and drop PULL.",
        "Unlike a master reset, mutual injection lets the disturbed pitch influence the whole ring. LINE removes only the return.",
        "Patch ONE, TWO, THREE and SUM. Ride B and PULL in opposition, then hold C at its mark while moving PULL. Reject any mistaken fourth pitch or shifted C.",
        "Lead with the closed loop. Look for a repeatable locking region and the return of beating on release.",
        "SUM ends the upper row above the three voices.", "The first three monitors repeat the pitch order."),
    "P030-A": (
        "Proposed comparison only. With PULL down, patch a near-unison external triangle to BREAK and watch ONE. Compare LINE with LOOP as PULL rises. Listen for B and C following A.",
        "LOOP now routes the outside source to A in place of C. A zero plug opens the normal. LINE still silences that path.",
        "Fill all four monitors and BREAK. Ride B against PULL, keep C fixed and switch RING. Reject a caught cord or a false fourth pitch.",
        "Defer physical use. At ±5 V BREAK the degraded-supply estimate leaves 8.1% restoring reserve against a 20% target. Keep the stress case and verify both slopes over temperature.",
        "BREAK ends the lower row under the monitors.", "Trace BREAK at the foot of the input stack."),
    "P030-B": (
        "In LOOP set moderate PULL and compare TWO and THREE. Switch SPLIT from POS to NEG, then disturb B. Check relative phase again in LINE without changing C.",
        "Only the B to C path changes sign. The test separates polarity from the decision to close the ring.",
        "Load all four monitor plugs. Hold B and lift PULL. Release B to switch SPLIT without moving RING. Repeat with C pinned and reject any mistaken lever or fourth pitch.",
        "Keep for phase experiments. Allow a switching transient and check for a stable offset before calling it antiphase.",
        "Read SPLIT immediately left of RING.", "The polarity pair occupies the upper right, above coupling."),
}
