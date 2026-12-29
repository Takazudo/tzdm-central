"""Playing instructions, comparisons, falsifiers and listening priorities."""

# What to play, why this version, what could fail, what to keep it for.
LISTEN = {
    "P071-Core": (
        "Run PATH through an attenuator to oscillator pitch. Watch ERROR on a bipolar meter. Click HOME, open BOUND and ride WANDER against PULL. Gate MUTE high just after a sharp note, then repeat after a flat one.",
        "Listen for two different approaches to one pitch. Unlike the clocked pairs of Shared Weather, this line can bend back in the middle of a note.",
        "Leave HOME at its click. Lift PULL while easing WANDER down with MUTE held. Reject a brushed tuning line or a different final pitch from either side. Offset can dominate a weak pull.",
        "Start here for a solo line with a recognisable resting note."),
    "P071-A": (
        "Listen to PATH as pitch and scope ERROR. Centre HOME, set BOUND high and balance WANDER against PULL. During a muted return step TARGET from zero to +2 V. Attenuate PATH at the destination for a smaller interval.",
        "The proposed jump at PATH is +1 V. ERROR should continue its old curve. Core needs a hand on HOME to transpose the landing.",
        "Seat TARGET and MUTE together. Lift PULL without touching HOME while the sequence steps twice. Reject a moved detent or a simultaneous step at ERROR, which would suggest coupling into the walk.",
        "Keep for a wandering countermelody that follows a bass change."),
    "P071-B": (
        "Send PATH to a resonant filter and ERROR to a scope. Set HOME at zero, lower BOUND and raise WANDER against a gentle PULL. Set REST halfway and gate MUTE during the first flat ledge.",
        "Listen for a suspended vowel before the return. Core should start returning immediately. Here MUTE removes drive but the pause must finish first.",
        "Keep HOME clicked and roll PULL up as REST goes down. Repeat at both bounds. Reject a dragged neighbouring cap, a double hold on one contact or a missing ledge. A soft knee can prevent contact entirely.",
        "Choose for phrased pauses only if both signs can reliably start a rest."),
    "P072-Core": (
        "Put KEPT and SPARE on two pitches and MISS into the spare envelope. Turn SLEW down. From clear, clock SOURCE at +1, +4, +2 and −2 V with MIN at 2 V and MAX at 0.5 V. Trigger after each step settles.",
        "Expect +1 and +2 V in the first line and two accented rejects in the second. The endpoints sort even when crossed. Unlike version A, waiting cannot admit a bad jump.",
        "With all five plugs seated, bring both caps level, then move only MAX between draws. Reject a displaced MIN or a rejection that moves KEPT. The comparison must finish before the write.",
        "Keep for splitting one melody by interval. Avoid judging the boundary within 50 mV."),
    "P072-A": (
        "Patch a repeating ±3 V step to SOURCE and pulse TRIG every tenth of a second. Monitor KEPT, SPARE and MISS. Start with SLEW low, pinch MIN and MAX together around 1 V and turn MERCY halfway.",
        "Listen for a break in the spare rhythm. The first draw after expiry can enter KEPT even with the window closed. Core can reject indefinitely.",
        "Hold MIN fixed while setting MAX against MERCY. Check that neither cap follows the dial and SLEW stays put. Stop the clock past expiry. A write before the next edge or a short second wait would undermine the timeout.",
        "Keep for a line that should resurface after a run of rejects."),
    "P072-B": (
        "Set MIN and MAX to 0.25 and 3 V, SLEW low. Patch KEPT and SPARE to two voices and MISS to the second attack. Choose UP, clock +2 then +1 V from SOURCE. Hold HOME high for at least 10 ms across another edge, release and clock +1 V again.",
        "The first descent goes to SPARE. A fresh rise from cleared memory can enter KEPT. BOTH permits descents inside the window. This version can restart a climb on cue.",
        "Seat HOME beside TRIG. Bring the endpoints together, free MAX alone, then select BOTH and UP by their end legends. Reject an obscured state, a shifted MIN or a write on HOME release with TRIG still high.",
        "Choose for resetting ascending phrases. A long climb can run out of acceptable higher notes."),
    "P073-Core": (
        "Patch A and B to two pan inputs. To hear the free-running pair, leave TRIG open, set PACE low, raise SPAN fully and set SMOOTH fast. Sweep LINK slowly from right through its click to left.",
        "Expect the voices to travel together, separate, then trade sides. Returning Drift has a resting pitch but cannot steer a second draw in opposition.",
        "Rest one finger on SPAN at the top while turning LINK through centre. Reject a bumped cap. At the click, check for persistent correlation only after both outputs settle.",
        "Start here for stereo motion. At half LINK the motion can sound smaller as the independent contributions mix."),
    "P073-A": (
        "Feed a slow ±3 V square gesture into WIND. Trigger on the plateaus. Send A and B to two filter cutoffs, set SPAN near four fifths and SMOOTH fast. Move LINK hard left, then click it.",
        "At the negative end the filters should open in turn. At centre A still follows WIND while B draws privately. Core supplies its own common sample.",
        "With PACE low and both inputs seated, take SPAN to the top and cross the click. Reject a snag. Replace WIND with a grounded plug. A should settle near zero while B stays active at centre. Loss of both would expose a shared fault.",
        "Keep for imposing a conductor’s rhythm on just one side of a pair."),
    "P073-B": (
        "Listen to A and B as filter sweeps. Set LINK fully positive and SMOOTH fast. Trigger at 2 Hz and lift LAG until the second opening becomes an echo of the first.",
        "B should wait on a saved target before it moves. Turning SMOOTH on Core slows both slopes together.",
        "Leave PACE low and SPAN high. Sweep LINK past the click while touching LAG. Reject cap movement or a changed delayed value when another edge arrives 30 ms into a full delay. The waiting sample could be overwritten.",
        "Keep for call and answer if the delayed transfer survives a busy clock."),
    "P074-Core": (
        "Route X through attenuation to pitch, Y to pan and Z to accent depth. Set LIMIT high and PUSH to its click. Reseed with RESET. Hold SPEED steady and raise FLARE, then add a small NUDGE.",
        "Listen for accents growing out of a revolving pair. Shared Weather advances by draws. Here the three voltages evolve together between external events.",
        "With all axes plugged, sweep FLARE while centring PUSH. Reject a moved LIMIT or SPEED. Trace XY and mark Z peaks at two speeds. Repeated reseeds can masquerade as irregular motion.",
        "Keep as a continuous modulation study. Bounded irregularity alone cannot demonstrate chaos."),
    "P074-A": (
        "Send X and Y to tone and pan, Z to a meter and PEAK to a drum envelope. Start with LIMIT high, PUSH centred and HEIGHT at 2 V. Raise FLARE at a steady SPEED until accents break through.",
        "The drum takes a pulse from each clean upward crossing. Core supplies only the contour. Lowering HEIGHT through a still positive Z can itself create a hit.",
        "Return PUSH to centre during a FLARE sweep. Then steady FLARE while turning HEIGHT. Reject a brushed LIMIT or two hits on a single clean rise. Ripple can recross a shallow peak.",
        "Keep for extracting a beat when an independent crossing level matters."),
    "P074-B": (
        "Use X for pitch, Y for width and Z for brightness. Set LIMIT high and SPEED slow. Gate STOP during a flare, change PUSH and release after two seconds. Then press the RESET gate during STOP.",
        "Expect one held colour, then a new direction from the same point. RESET should win and reseed all three. Core keeps integrating through the pause.",
        "Trace STOP apart from RESET with X, Y and Z fitted. Sweep FLARE while recentering PUSH and check LIMIT. Reject a wrong lead or a release jump above 20 mV. Leakage can move a held axis.",
        "Choose for holding a texture across a rest, conditional on the drift check."),
    "P075-Core": (
        "Send STATE to an envelope and SHADE to a filter. Click BIAS, set LOCK short and GLIDE halfway. With NOISE down, ramp PUSH across both thresholds. Add NOISE and raise WALL until attacks become scarce.",
        "STATE marks each decision while SHADE travels to the new value. Unlike a redraw, this two-state texture needs no clock.",
        "With PUSH and STATE seated, nudge WALL while touching BIAS. Reject a moved GLIDE. Compare dwell counts at two wall heights, then change only GLIDE. A high wall can pin one state.",
        "Start here when the rate of change and the time to settle need separate hands."),
    "P075-A": (
        "Patch STATE to a kick envelope and SHADE to brightness. Tune LOW near 4 V and HIGH near 1 V by ear, set LOCK short and alternate PUSH slowly with NOISE down. Add NOISE for unscheduled changes.",
        "A high gate should now darken the sound. LOW and HIGH name the states, so their voltages can cross. Core has fixed destinations.",
        "Hold GLIDE midway. Work WALL against BIAS with PUSH and STATE plugged, then move only the inactive target with a finger on its partner. Reject a shifted glide, a snag or a change of the settled shade before the next flip.",
        "Keep for an inverted accent without a second voltage processor."),
    "P075-B": (
        "Monitor STATE as a gate and SHADE as two timbres. Shorten LOCK, centre BIAS and set GLIDE halfway. Raise NOISE gently, invite a change with a brief PUSH, then turn RECOIL up.",
        "Listen for a quick return to the previous shade after lockout. Core has no decaying memory of the previous direction.",
        "Adjust WALL against BIAS, then against RECOIL with PUSH and STATE seated. Reject a moved GLIDE or repeated free flips after removing NOISE and PUSH. Residual opposition can still exceed the threshold when lock ends.",
        "Keep for paired flickers only if a short LOCK leaves useful control over reversals."),
}

# Extra playing advice must precede the comparison heading for the site.
PLAYING = {
    "P072-B": (
        "The UP to the right names the switch. Read BOTH at the upper end and UP at the lower end. "
        "Check both positions by eye and verify the contacts with a meter before relying on the direction. "
        "The contact check remains unrun."),
    "P073-Core": (
        "For a separate measurement, patch an external clock to TRIG to override PACE. Start with one pulse every four seconds. Slow the clock further if either output is still moving. Use 2 Hz only if both settle within 0.5 s. Record 1,000 time-aligned settled pairs per LINK setting at both ends, the click and half LINK. Compare correlation and RMS level."),
}

# The first route has the smaller footprint. The second prioritises a named gesture.
ROUTES = {
    "P071-Core": (
        "Cross the top pair with two fingers. BOUND sits low left and HOME one step lower on the right, clear of the end of PULL.",
        "Reach down separate columns from WANDER to BOUND and from PULL to HOME. The left rail keeps a tuning hand away from the return leads."),
    "P071-A": (
        "Read TARGET above MUTE in the stack. Trace the right bank down through the boundary setting to HOME at the foot.",
        "Keep the voltage plugs high on the left. BOUND sits below WANDER and HOME has its own low landing under PULL."),
    "P071-B": (
        "Follow WANDER, PULL and REST in order. Change return and hold time together with adjacent fingers. HOME sits below REST.",
        "REST starts lower at the right edge so the hand finds it by height. Reach across from PULL to set a pause while BOUND stays under WANDER."),
    "P072-Core": (
        "Follow the two incoming jacks down to KEPT, SPARE and MISS. Pin MIN with one finger and draw MAX down towards SLEW.",
        "The two endpoints straddle a lower SLEW. Read accepted, spare and accent from left to right after the two inputs."),
    "P072-A": (
        "Reach for MERCY first below the window and SLEW one step farther down. Ride MAX with a second hand on the timeout.",
        "Swing right from MAX for MERCY. SLEW stays between the columns below both endpoints, distinct from the deadline."),
    "P072-B": (
        "Trace HOME below TRIG and above KEPT. Find the direction lever below SLEW, away from both endpoint caps.",
        "Set direction at the far right of the window. Trace HOME as the third input, immediately before KEPT. The lower middle knob only changes glide."),
    "P073-Core": (
        "Drop from SPAN onto LINK. Set SMOOTH to the lower left, then use the right hand to cross the click with one finger at the range stop.",
        "LINK has its own column beside SPAN with SMOOTH underneath. Travel horizontally across the correlation mark above B."),
    "P073-A": (
        "Place WIND above TRIG. Trace the lower A and B vertically. Turn LINK below SPAN before reaching down for SMOOTH.",
        "Read WIND between TRIG and the two voices. Leave the smoothing hand down below LINK while the other holds SPAN."),
    "P073-B": (
        "Use adjacent SPAN and LAG caps to set depth and delay. Drop to LINK for direction. The two outputs follow the two right tracks.",
        "Turn LINK between SPAN and the later LAG stroke. Reach out to delay B while holding its sign, then listen with both output leads below."),
    "P074-Core": (
        "Follow NUDGE and RESET down to the three axes. Move directly from FLARE to PUSH while keeping LIMIT at the foot.",
        "Sweep FLARE and turn PUSH alongside it. Set LIMIT at the opposite end under SPEED. Follow the three axes along the lower right."),
    "P074-A": (
        "PUSH, LIMIT and HEIGHT descend in that order beside the output rail. Reach past the middle setting for the accent threshold near PEAK.",
        "Follow PUSH down to HEIGHT above PEAK. Set LIMIT on the opposite side before riding FLARE against either live drive or accent threshold."),
    "P074-B": (
        "Trace STOP as the last black nut above X. Keep one hand on FLARE and centre PUSH below it with the other. The LIMIT knob sits near the bottom of the panel. Keep its setting high throughout the freeze.",
        "STOP separates NUDGE from X along the bottom. PUSH sits level with the FLARE stroke. Find LIMIT below SPEED on the opposite side and keep its setting high."),
    "P075-Core": (
        "Move from NOISE through WALL to GLIDE. Reach down left for BIAS and farther right for LOCK. Use the centre socket to follow the gate.",
        "Find GLIDE lower than the switching pair. Follow WALL straight down to BIAS. Leave LOCK near the foot beside the output stack."),
    "P075-A": (
        "Read the destinations below the two switching strokes. Ride LOW against HIGH with a second finger. The right column separates GLIDE, BIAS and LOCK.",
        "Cross from the switching bank into a separate LOW and HIGH pair. Follow their ends toward a lower GLIDE at the right seam. BIAS remains under WALL."),
    "P075-B": (
        "From WALL reach down left to BIAS, then farther down to RECOIL. LOCK sits opposite, outside this return path.",
        "RECOIL sits far below GLIDE and across from LOCK. Compare short locks with strong opposition without reaching across BIAS."),
}
TITLES = {
    71: ("Returning Drift", (8, 8, 10)),
    72: ("Selective Redraw", (10, 10, 10)),
    73: ("Shared Weather", (10, 10, 12)),
    74: ("Three-state Orbit", (10, 10, 10)),
    75: ("Restless Latch", (12, 18, 12)),
}
