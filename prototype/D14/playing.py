"""Listening proposals. Numbers are nominal targets after settling."""

# Short title, earlier widths, lamp interpretation, Compact and Play handling.
MODELS = {
    "P066": (
        "Octave Corral", (8, 10, 8),
        "The red FLOOR lamp follows the coarse setting. Read the actual displacement at SHIFT. FINE moves the boundary, leaving the pitch class alone.",
        "Follow the left sockets downward, leading each cord out to the left. Slide down the right column to FINE. GUARD sits a whole dial lower.",
        "Take FINE with the left hand and ride FLOOR with the right. GUARD is below the left wrist. Let the low patch row fall away from both hands."),
    "P067": (
        "Elastic Unison", (10, 10, 10),
        "Red light follows each radius setting. HELD is a gate for an external indicator. Its edge can precede the end of a glide.",
        "Trace the two inputs then the two results down the left edge. Dress the upper cords left before inserting the lower pair. Match the right tracks above SLIDE.",
        "Spread two fingers across the gap, then draw the hand down to SLIDE. Pitch sockets run left to right along the foot, with leads hanging below the comparison."),
    "P068": (
        "Bend Table", (12, 14, 12),
        "Red light follows each weighted contribution. A raised track can go dark away from its knot. SLOPE tests a rise in the delivered signal against its recent past and may miss a slow climb.",
        "Scan the knots from the left seam. Drop to SMTH for rounding and the signed SHIFT for height. Pull the patch leads straight down from the foot to uncover both end stops.",
        "Sweep four evenly spaced knots right of the cable stack. Fan the leads left, with the upper lead outside the lower plugs. Rest the second hand on the response dials below."),
    "P069": (
        "Interval Magnet", (10, 10, 10),
        "Red lamps show settings. Read correction sign on an external bipolar meter at ERROR. Set STICK low for these tests. After changing GRID wait at least 10 ms.",
        "Start at upper left and follow ROOT down to TRIM. Find GRID lower down by touch, with STICK above right. Let the foot row drop vertically below the throw.",
        "Run leads down the left seam and fan them left of TUNED and ERROR. TRIM sits under ROOT. The open space below the dials separates GRID from both references."),
    "P070": (
        "Motion Budget", (12, 12, 12),
        "Red weight lamps follow positive demand before allocation. LIMIT shows its setting. Read spare voltage at FREE, since no overload light is fitted. Start with weights down and allow a second after each move, checking for longer recovery.",
        "Follow each weight down to its input and red output nut. Plug the low row first, then fan the upper leads to the left of each nut. The rightmost track sets the ceiling. RELAX slows ceiling changes.",
        "Bring A, B and C in down the left, pulling the leads aside before inserting FREE. Take the three shares below their weights. The offset right track and RELAX form a separate ceiling strip."),
}

# Patch and action, distinguishing benefit, proposed rejection, curation, landmarks on each front.
GUIDES = {
    "P066-Core": (
        "Loop 0.08, 0.40 and 0.70 V into PITCH. Drive a bass oscillator from FOLD and meter SHIFT. Centre FINE, set a small GUARD and lift FLOOR from zero to 0.15 V. Only the first note should climb an octave.",
        "A single octave keeps the bass compact where the two-octave option would leave wider jumps intact.",
        "With all three leads in, steady FINE and work the bottom few millimetres of FLOOR. Reject contact with GUARD, multiple wraps or a change on either higher note.",
        "Keep as the first register exercise. Check loaded pitch error before relying on unison.",
        "FINE lies directly on the returning stroke.",
        "The sideways pinch leaves the low end of FLOOR free."),
    "P066-A": (
        "Play 0.30 and 1.30 V into PITCH and listen to FOLD. Set FLOOR near 0.10 V, FINE centred and GUARD low. Change WIDE from 1 to 2 between repeats. Allow 50 ms. The repeated pitch should become an octave leap, with SHIFT at zero for both notes.",
        "The second window keeps a leap that Core folds away. Crossing the outer edge in wide mode changes SHIFT by two volts.",
        "Cable both outputs, hold the FINE click and nudge FLOOR toward its bottom stop. Throw WIDE both ways. Reject a brushed PITCH plug, displaced GUARD or a one-volt change inside the wide window.",
        "Offer for melodies that alternate drones and octave calls. Check switch bounce at the window edge.",
        "WIDE heads the patch column above PITCH.",
        "Drop the FLOOR finger straight to WIDE."),
    "P066-B": (
        "Feed 0.85, 0.90 and 1.20 V to PITCH at 100 ms intervals. Send FOLD to a voice, SHIFT to a scope and JUMP to a short envelope. Centre FINE, keep GUARD low and move FLOOR from 0.10 to 0.30 V. The last-note accent should disappear.",
        "Core needs an external change detector for this accent. The proposed 2.62 ms pulse ignores new transitions while active, even on a fast run.",
        "Fit JUMP last. Brace FINE, return FLOOR to the low stop and watch the offset and pulse together. Reject movement at GUARD or a double accent on a single settled crossing.",
        "Keep for staggered bass attacks. Check fast leaps separately for missed or repeated accents.",
        "JUMP terminates the stack beneath SHIFT.",
        "JUMP sits outside SHIFT at the right end of the row."),
    "P067-Core": (
        "Hold LEAD at 1 V. Sweep MATE from 1.35 V toward unison and out again. Listen to VOICE and display HELD. Turn SLIDE down and match CATCH and EXTRA at one fifth travel. Expect capture inside 100 mV and release beyond 200 mV. Raise EXTRA alone to prolong the lock.",
        "Two distances let a small bend escape on the way in yet stay attached on the way out. A fifth target would move the entire capture region.",
        "Cable both pitches and both outputs. Hold CATCH steady while raising EXTRA. Reject a hidden HELD connection, movement of SLIDE or a release point that follows the entry point.",
        "Lead with this version to teach hysteresis by ear. Keep EXTRA off zero until threshold chatter is checked.",
        "EXTRA returns toward the centre of SLIDE.",
        "The gap frames the two heights against bare metal."),
    "P067-A": (
        "Patch LEAD at 1 V and bend MATE around 1.58 V. Monitor VOICE against LEAD and watch HELD. Start with SLIDE at zero and each radius near 0.10 V. Flip FIFTH from UNI to 5TH and wait 50 ms. VOICE should settle near 1.583 V. Increase EXTRA and bend farther.",
        "A captured harmony can move with the melody. Core would release a pair spaced seven semitones apart at these settings.",
        "With the pitch pair fitted, switch anchors and match the tracks again. Hold CATCH while raising EXTRA. Reject a touched lever, a shifted SLIDE or a centre that still attracts unison in 5TH.",
        "Keep for answering lines if the interval error is tolerable at both ends of LEAD travel.",
        "Choose the anchor below SLIDE before reaching up.",
        "The anchor is between the upper track ends. Test the high stop from both sides."),
    "P067-B": (
        "Patch LEAD at 1 V and slide MATE from 1.4 V toward it. Send VOICE to a second oscillator and HELD to a gate display. Match the radii near 100 mV, lengthen SLIDE and gate PAUSE high mid-glide. Pull MATE away. The voice should stand still as HELD falls, then rejoin on low.",
        "Freezing a point on the glide creates a third pitch. Core always finishes moving toward the selected source.",
        "Insert PAUSE low before starting. While it is high, pin CATCH and raise EXTRA. Reject a hidden MATE label, a snag on SLIDE or HELD freezing with VOICE.",
        "Use for short suspensions. Check charge steps and drift over 100 ms before asking for long holds.",
        "The gate cable exits below HELD.",
        "PAUSE occupies the gap above the two pitch inlets. Dress its lead between them."),
    "P068-Core": (
        "Send a 0–3 V ramp at 10 V/s to CV and use CURVE for filter cutoff. Centre SHIFT, turn SMTH down and align all four heights halfway for a flat sweep. Lift LOW and drop HIGH, then cross them. Listen for a dip turning into a crest and watch SLOPE on a gate display.",
        "The same drawing plays backward on a falling ramp. The return version can substitute another second height.",
        "With three plugs fitted, cross LOW and HIGH simultaneously. Reject a moved START or END or a SLOPE pulse on the settled flat sweep.",
        "Keep as the simplest contour lesson. Test cancellation by measuring ripple with equal heights.",
        "The two middle slots split the gap between the knobs.",
        "Use the straight line from START to END to reset all four heights."),
    "P068-A": (
        "Sweep CV up from 0 to 3 V and back at 10 V/s. Patch CURVE to a filter and SLOPE to a monitor. Centre SHIFT and minimize SMTH. Set LOW at 20% and BACK at 60%. Listen at 1 V for roughly 1 V going up and 3 V coming down.",
        "Unlike Core the return can brighten at the same CV. Both second-point lamps can light before selection. Direction needs sustained motion and can lag a reversal by about 83 ms here.",
        "Cross LOW and HIGH without disturbing the ends, then span LOW and BACK with the ramp running. Reject confusion with END or loss of return contrast well after reversal.",
        "Keep for fast two-way gestures. Very slow turns can leave the previous branch selected.",
        "Read past END to reach the spare height on the right.",
        "BACK starts lower and farther right. Try it against LOW across the whole bank."),
    "P068-B": (
        "Start HOLD low. Run a rising 0–3 V envelope into CV and patch CURVE to cutoff. With SHIFT centred, short SMTH and rising heights, gate HOLD high near LOW. Watch SLOPE fall as the sound parks. Release near HIGH for a jump to the current contour.",
        "Core cannot sustain an interior height while the input keeps moving. The lamps here still trace excitation during the freeze.",
        "Keep all four sockets patched. Cross LOW and HIGH together during HOLD. Reject movement at either endpoint, a following output during hold or a gate that stays high after the plateau settles.",
        "Use for short rhythmic stops. Check drift and a possible SLOPE accent on positive release.",
        "HOLD sits next to CV before the two outputs.",
        "Reach the second socket for HOLD. The lower pair carry the result and its motion."),
    "P069-Core": (
        "Feed NOTE at 1.06 V, patch TUNED to pitch and ERROR to a meter. Lower ROOT, centre TRIM and set PULL halfway. Flip GRID from 12 to 6. Expect about +12 mV then −30 mV of correction. Sweep PULL to hear a surviving bend straighten.",
        "One hand scales both directions and the grid follows immediately after settling. SNAP would wait for an edge.",
        "Keep a finger on half PULL through both GRID throws. Reject any movement at ROOT or TRIM, or unequal signs on ERROR and TUNED minus NOTE.",
        "Keep for live bends after checking converter delay and chatter around half a step.",
        "Reach diagonally from PULL to GRID below TRIM.",
        "Drop past STICK to find GRID apart from the reference."),
    "P069-A": (
        "Monitor TUNED and ERROR. Set ROOT to zero, TRIM centred, GRID at 12 and PULL halfway. Send a low then a rising SNAP at NOTE = 1 V. Bend to 1.06 V and change GRID to 6. TUNED should stay near 1.03 V until a new sample. Return GRID to 12 and trigger again for about 1.072 V.",
        "A bend still gets through while its destination stays fixed. Before the first edge NOTE passes unchanged. Allow at least 1 ms each high and low.",
        "Patch SNAP beside NOTE and flip GRID while holding PULL. Reject a moved ROOT or TRIM, a lead blocking the throw or a target update before the next edge.",
        "Choose for clocked phrasing. Test an edge at a conversion boundary for double capture.",
        "The stagger steps down to SNAP and ERROR. Pull each plug straight out.",
        "The second jack separates NOTE from the two results."),
    "P069-B": (
        "Set ROOT to zero and centre TRIM. Feed NOTE alternately 0.97 and 1.03 V. Listen to TUNED and watch ERROR. At GRID 12 raise UP halfway and leave DOWN low. The flat note should gain 15 mV and the sharp one stay sharp. Swap the two heights.",
        "Independent fractions preserve a deliberate overshoot while correcting an undershoot. Core applies a single PULL to both.",
        "With all sockets fitted, match both fractions halfway and throw GRID both ways, holding each fraction in turn. Cross UP and DOWN. Reject a displaced ROOT, a lost TRIM click or reversed correction signs.",
        "Keep as the expressive choice if calibration preserves the sign near zero.",
        "Find the two attractions together to the right of ROOT.",
        "Reach across the open dial gap to alternate the two directions."),
    "P070-Core": (
        "Feed A, B and C with 1, 3 and 2 V. Route OA, OB and OC to three modulation depths and meter FREE. Set RELAX short and LIMIT to 4 V. Raise AWT and CWT fully, then push BWT up alone. FREE should fall from 1 V to zero and the three shares settle near 0.67, 2 and 1.33 V.",
        "All three shapes yield in proportion. The priority option could leave the first voice at full depth.",
        "Patch seven leads and brace LIMIT while raising BWT. Reject a snag on the centre lane or a change in OA to OC ratio after settling.",
        "Keep for linked swells. Test simultaneous attacks for servo overshoot.",
        "B and OB sit below the moving finger.",
        "Find B in the middle of the input trio and OB beneath the middle weight."),
    "P070-A": (
        "Patch 2 V to A and B and 1 V to C. Send OA to the lead filter, OB and OC to two backing voices and FREE to a meter. Start in ALL with LIMIT at 3 V and RELAX short. Set AWT halfway and CWT full. Raise BWT alone. FREE should reach zero near halfway. Finish with all three weights full.",
        "In ALL, expect 1.2, 1.2 and 0.6 V after settling. Flip LOCK down to A1ST. The lead should brighten as OA rises to 2 V. OB and OC should fall to about 0.67 and 0.33 V. Core cannot reserve that first share.",
        "Fit all seven leads. Hold LIMIT as BWT crosses halfway, then switch LOCK both ways with the weights full. Reject a brushed AWT, a hidden A1ST or backing voices that fail to recover in their two-to-one ratio.",
        "Choose A1ST when the lead must cut through. Lower LIMIT below the lead demand, then restore ALL and check for delayed recovery after the backing voices fall silent.",
        "Reach LOCK under AWT from the left. Keep clear of the A plug directly below.",
        "Reach up between OA and OB for LOCK. Its lower position points toward their gap."),
    "P070-B": (
        "Patch three 2 V demands. Send OA, OB and OC to a mixer’s controls, scope FREE and raise the weights fully. Set RELAX short and LIMIT near 3 V. Apply a 0–1 V envelope to CAP. Sweep DEPTH through its click. The settled sum at the peak should move from about 2 V through 3 V to 4 V.",
        "An external phrase can duck or lift all three voices. Core needs a hand on LIMIT for the same move. The ceiling clips at zero and 5 V.",
        "Fit all eight leads. Brace LIMIT while raising BWT, then reverse DEPTH. Reject cable contact with BWT, movement at RELAX or envelope feedthrough at the click.",
        "Offer for shared breathing effects. Verify tracking near both clamp limits and return from silence.",
        "Insert CAP below FREE before dressing the upper lead. DEPTH sits below AWT.",
        "CAP finishes the left stack and DEPTH sits under the first pair of weights."),
}
