"""Listening tasks, pair-specific rejection tests and editorial choices."""

# Each entry gives the patch, the feature that distinguishes this version,
# the proposed two-front test and a curation decision.
PLAY = {
    "P056-Core": (
        "Send X to filter cutoff and Y to wavefold depth. Set ROUND low, click LEAN to zero and match the radii. Hold RATE steady. Slide WIDTH down with a second finger resting on HEIGHT. The filter should settle while the fold keeps breathing.",
        "Two destinations share one clock. Unlike the relay, both move throughout the turn. LEAN borrows the horizontal state before WIDTH, so narrowing X should still leave Y alone.",
        "Patch SPEED and SYNC as well as X and Y. Release SYNC. At three speeds halve WIDTH, then close it. Reject a bumped RATE, a shrinking Y trace or an orbit that dies out.",
        "Start here for a two-hand timbre lesson. Verify the soft limiter keeps the orbit bounded before judging roundness."),
    "P056-A": (
        "Drive stereo pan from X and brightness from Y. Match WIDTH and HEIGHT, keep LEAN centred and feed a held cue to REV while Y is rising. The sound should turn back through the same space. Release the cue to go forward.",
        "REV changes both slopes without clearing the stored coordinates. SYNC instead parks the pair near the positive X start. A held reversal makes the difference easy to hear.",
        "With REV high and both sends plugged, close WIDTH beside a fixed HEIGHT. Reopen, cue in each quadrant and finally hold SYNC. Reject an accidental speed change, a jump on REV or failure to return to the start on SYNC.",
        "Keep for live cues if the switch transient stays small. Check both axes together for skew."),
    "P056-B": (
        "Feed X to a filter, Y to a folder and DIAG to an attenuated echo send. With LEAN centred and equal radii, listen for the echo to crest between the other two. Pull WIDTH to zero without changing HEIGHT.",
        "A third jack follows half the sum of the finished axes. The weights stay fixed. The angle can move as the ellipse flattens, leaving half of Y on DIAG when X closes.",
        "Trace all three output leads back from their destinations. Move WIDTH and HEIGHT together, then only WIDTH. Reject a mistaken DIAG plug, a shifted RATE or an echo that vanishes with X while Y is moving.",
        "Choose this for three related modulations. Avoid promising a fixed phase away from equal amplitudes and quadrature."),
    "P057-Core": (
        "Send POS through a small attenuator to pitch and VEL to filter cutoff. Strike TRIG with modest KICK, DRAG low and DAMP halfway. Add a slow triangle to PUSH. Bring FORCE back to its click as the other hand raises DAMP.",
        "POS should swing past home and settle. VEL should cross zero at each turn, giving brightness a different rhythm from the pitch. A second strike adds to the motion.",
        "Leave PUSH and both outputs patched. Follow FORCE through centre with DAMP moving and RATE still. Ground PUSH and tap again. Reject a missed click, a tugged patch or three equal or growing positive peaks at half DAMP.",
        "Shortlist the unassisted return first. Use small excursions to separate damping from clipping."),
    "P057-A": (
        "Route POS to filter pitch and VEL to a scope. Feed a slow PUSH and trigger a bend. Hold BRAKE near the top for a beat. Centre FORCE while raising DAMP, then let go. Listen for a return from the held pitch.",
        "The brake holds displacement and drains velocity. It does not return to zero. A strike timer can keep running under the hold, so release during a strike may pass its remainder.",
        "Patch BRAKE between sustained notes and keep the PUSH and VEL leads in place. Reach FORCE and DAMP together without brushing RATE. Strike during the hold and release well after the pulse. Reject drift, residual VEL or a fresh kick.",
        "Keep for suspended accents after verifying leakage over a long hold and the short-pulse release case."),
    "P057-B": (
        "Patch HIT to an accent, POS to a short pitch bend and VEL to a scope. Start with a low WALL. Raise KICK until the accent appears, then slide WALL up to move the bounce later.",
        "The limit catches an approaching spring. A departing spring or a slow brush can pass quietly. Seek a fresh approach above +180 mV on VEL to test a reliable pickup.",
        "Keep TRIG, PUSH and all three sends patched. Ride WALL against KICK, then centre FORCE while damping without nudging RATE. Reject an obscured HIT, a second accent on recession or a strong hit without a velocity reversal.",
        "Reserve for rhythmic collisions. Compare fast hits with slow brushes before treating it as a trigger source."),
    "P058-Core": (
        "Send A and B to separate filter cutoffs and PASS to a pulse display. With PLAY high, reset, set unequal RATEA and RATEB and leave ROUND low. A rises first. B leaves the top when A arrives. At B’s trough A starts down.",
        "Only the new owner moves at minimum OVER. Raising it buys the departing wave up to about 7 ms more travel. Zoom in around PASS to see the overlap before ROUND smooths the corners.",
        "Set both rates together, then leave them fixed. With both outputs patched, sweep OVER while touching ROUND. At minimum count a single PASS per exchange and check A visits the trough before handing over at another crest. Reject a bumped rate or repeated pass.",
        "Shortlist for alternating gestures. Verify the raw transfer with ROUND down before listening to the softened version."),
    "P058-A": (
        "Send A to pan and B to a resonant filter. With PLAY high, set LEAD down to B at least 50 ms before releasing RESET. Listen for the filter to descend first. Repeat with LEAD up to A and hear pan move first.",
        "The initial owner changes at reset. The low A and high B starting levels stay the same. A live flick should leave the current exchange alone.",
        "Watch PASS with both outputs fitted. Compare both starting orders with the rate pair untouched, then increase OVER beside ROUND. Reject a hidden A or B switch mark, a rate bump or a live flip that issues a pulse.",
        "Choose for a composed opening. Keep the lever away from the hand that rides the overlap."),
    "P058-B": (
        "Patch A and B to matched scope channels and PASS to a counter. Set OVER and ROUND low. Hold PLAY high and reset. At the first transfer mark A’s resting crest. At the next transfer B parks at its trough and A starts down. Raise OPPOSE during B’s rest. Compare the new B level with the earlier A crest.",
        "Only the smoothed B output changes to its complement about 2.5 V. The ownership circuit still sees the original wave. A live polarity step may be audible.",
        "Fit all six leads. Find OPPOSE, set both rates and ride OVER beside ROUND. Return OVER to minimum. Count one normal PASS per handover. Between handovers, toggle OPPOSE twice while B remains parked. Reject a rate bump, any additional PASS caused by OPPOSE or a pair of settled B readings with the gate low and high that fail to sum to about 5 V.",
        "Choose Compact for a fixed six-lead patch and Play for frequent swaps. Avoid an exposed pitch destination unless the step is wanted."),
    "P059-Core": (
        "Feed a long note gate to GATE, a fixed voltage to TIME and attenuated VIB to pitch. Start FAST high and SLOW low. Centre SKEW, open DEPTH and raise WAIT and OPEN together. Listen for a quick shimmer to grow broader and slower.",
        "WAIT delays the change and OPEN stretches it. One ramp drives both changes. RAMP shows progress, even at low DEPTH where a shallow motion can remain.",
        "Keep TIME patched. Move WAIT and OPEN together, then find the SKEW click without touching the speeds. Compare the first and final three cycles of a five-second gate. Reject a pitch step, no growth in period or span, or motion after release settles.",
        "Start with this shared gesture for held notes. Keep TIME steady during comparison because moving its threshold can restart progress."),
    "P059-A": (
        "Use a voice with a long amplitude release. Send its gate to GATE, VIB to pitch and RAMP to a scope. Set the OFF lever down with notes stopped. Wait 50 ms, play a fresh note and lift it. Start with short WAIT and OPEN, then lengthen TAIL.",
        "In the OFF position the rise arms a release. The held note stays still. The falling edge begins both the fade and wait. ON restores the held-note behavior. Retriggering cuts the tail short.",
        "With TIME patched, pair WAIT with OPEN, then OPEN with TAIL. Re-centre SKEW without shifting either speed. Reject confused lever states, motion on a mode change alone or a tail that survives retrigger. Try long OPEN against short TAIL to expose an early fade.",
        "Save for release phrasing. A voice muted at key-up hides the whole effect."),
    "P059-B": (
        "Patch GATE and a steady TIME, listen to VIB on pitch and watch RAMP. Set FAST above SLOW and DEPTH high. After a short WAIT, try RATE down and SPAN up. The wobble should slow before it swells. Swap the two durations.",
        "RATE sets time to reach SLOW. SPAN sets time to reach final depth and alone feeds RAMP. They replace the single OPEN control.",
        "Mark the two speed stops, then move WAIT and SPAN together. Cross RATE and SPAN and return SKEW to centre. Reject a shifted speed, indistinguishable timing banks or a RAMP trace that follows RATE instead of SPAN.",
        "Keep for independent phrasing after both orders are clear at speed. A shared rise would erase the reason for this version."),
    "P060-Core": (
        "Send SHAPE to cutoff and POS to a scope. Patch a source at zero to MOVE. Pulse HOME, raise KNEE above half PEAK, open SPEED and set a small BRAKE. Roll DRIVE up to the shoulder, pause at the click and back out.",
        "POS is the distance travelled. SHAPE bends at the midpoint and should follow the same curve in reverse. BRAKE widens the still region around zero demand.",
        "With MOVE, POS and SHAPE plugged, rest one hand on BRAKE while crossing centre. Apply equal opposite MOVE pulses with DRIVE centred and a pause between them. Reject a moved brake setting, creeping POS or a distinct return path.",
        "Lead with this for learning to park a contour. Check the zero offset before comparing retraces."),
    "P060-A": (
        "Patch POS horizontally and SHAPE vertically on a scope. Hold MOVE at zero, set KNEE high and BACK low and start at HOME. Advance with DRIVE, pause near mid travel, then reverse. Look for the return to take a lower shoulder.",
        "The last direction survives the pause. Reversing away from an endpoint can step SHAPE even while POS remains continuous. HOME restores the forward shoulder.",
        "Keep BRAKE fixed through centre. Match BACK to KNEE with two hands, then separate them. Reject a change of shoulder while parked, a clipped centre mark or a return that still tracks KNEE when the settings differ.",
        "Keep for an intentional jump in timbre. Use matched shoulders for a continuous return."),
    "P060-B": (
        "Send SHAPE to a folder, POS to a scope and END to a counter. HOME, raise SPEED and put TURN down to AUTO. Hold a positive MOVE. Ease DRIVE toward cancellation while keeping BRAKE fixed, pause, then increase demand.",
        "AUTO uses the magnitude of combined demand. Only an endpoint reverses the latch. Changing sign alone cannot turn it around. MAN gives signed travel back to the hand.",
        "With all leads fitted, first cross centre in MAN with MOVE at zero. Repeat in AUTO, reversing the source and watching END. Reject an accidental BRAKE change, two turns at a boundary or a mid-course reversal caused by sign alone.",
        "Choose for repeating sweeps if each endpoint produces one departure. Compare the pause with the manual version before trusting the latch."),
}
