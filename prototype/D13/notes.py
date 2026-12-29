"""Listening exercises, access decisions and proposed rejection tests."""
# Name, earlier widths (Core, A, B), Compact / Play grouping and cord route, lamp meaning.
FRONTS = {
    "P061": (
        "Fader Velocity", (10, 14, 12),
        ("Flick the right lane. Reach across to DECAY or up to the response dials between strokes.",
         "POS starts the bottom row. Drop all leads below the stops and follow UP then DOWN to its right."),
        ("Keep the right hand on PLAY while the left works down from SENSE through BIAS to DECAY.",
         "Dress the left column straight down. Read the offset legends to the right of the cords."),
        "The two red lamps show PLAY position and DECAY setting. Judge the actual attack on the patched voice."
    ),
    "P062": (
        "Two-finger Spread", (8, 8, 10),
        ("Set WIDTH above the matched lanes. Slide two fingertips across equal height on 14 mm centres.",
         "Take SHIFT down the left seam and the MID, GAP and LEAD fan below the fingers."),
        ("Approach the 21 mm pair from above and roll the thumb down to WIDTH after the crossing.",
         "Keep all leads left. Read MID, GAP and LEAD from top to bottom below the inputs."),
        "The red lights follow the physical heights. Use the LEAD destination to judge a close crossing."
    ),
    "P063": (
        "Four-zone Sweep", (10, 10, 18),
        ("Use the upper pair to set signed travel and peak shape before reaching for the two throws.",
         "Lead TRAVEL down the left edge. Trace A through D along the bottom in voice order."),
        ("Find TRAVEL and DEPTH together above OVER. Reach right for SCAN with SOFT above it.",
         "Route the upper left input straight down, outside the output fan at the foot."),
        "Read SCAN and OVER by their red settings. External TRAVEL can move the sounding zone without moving either light."
    ),
    "P064": (
        "Signed Interaction", (12, 12, 12),
        ("Pinch the two offsets side by side above ROUND and AMOUNT. Centre each against the top bar.",
         "Patch X and Y on the left of the low bank. Drop PROD and MASK on the right to keep both biases free."),
        ("Walk down the XA and YB column with two fingers. Take AMOUNT separately on the right.",
         "Connect X above Y in the left stack and take the lower two leads away below the product section."),
        "AMOUNT glows red for positive scaled product only. A dark cap can mean negative motion. Check MASK as well."
    ),
    "P065": (
        "Pitch Mirror", (12, 8, 12),
        ("Set RANGE high on the panel, sweep AXIS, then reach below its stop to FINE.",
         "Keep the vertical patch stack left. Trace NOTE and ROOT above the two red outputs."),
        ("Reach straight down the right side for AXIS. Keep FINE under the left hand and RANGE above it.",
         "Bring the keyboard and transpose leads up from below. Take UP and DOWN from the right end of that row."),
        "The red AXIS lamp reads the manual contribution set by RANGE. Use the two voices to locate the actual pivot."
    ),
}

# Additional landmarks in Compact and Play.
LANDMARK = {
    "P061-A": ("Find CLEAR alone below the two throws. Take its cord between UP and DOWN. LAST ends the row.", "CLEAR heads the stack and LAST closes it."),
    "P061-B": ("DWELL sits below the throws and STILL ends the row.", "Find DWELL above PLAY and STILL below DOWN."),
    "P062-A": ("Reach left of WIDTH for SIGN.", "SIGN sits to the right of WIDTH, below RIGHT."),
    "P062-B": ("RCV enters above SHIFT. Return AMT above RIGHT to the click.", "Trace RCV below SHIFT and AMT below RIGHT."),
    "P063-Core": ("Sweep SCAN to the right of OVER. Drop TRAVEL between A and B.", "The gap between OVER and SCAN increases to 22 mm."),
    "P063-A": ("WRAP sits above TRAVEL, away from SCAN at right. Drop TRAVEL between A and B.", "Change WRAP outside the right edge of the SCAN lane."),
    "P063-B": ("Start with SCAN on the far left, then OVER, then LA through LD above their outputs.",
               "Reach past SCAN to the separate four-lane bank on the right, aligned with its jacks."),
    "P064-A": ("Reach under ROUND for SQUARE.", "SQUARE splits the offset pair from ROUND."),
    "P064-B": ("BASE is the outer lane beside AMOUNT. Reach down and left for ROUND below the throws.", "The dry and product throws sit on 15 mm centres."),
    "P065-A": ("Find SET between ROOT and UP.", "Insert SET in the middle of the bottom row."),
    "P065-B": ("Check PAIR between RANGE and the upper stop.", "Use PAIR below FINE, across from the AXIS lane."),
}

# Patch and hands, musical distinction, rejection task, recommendation.
NOTES = {
    "P061-Core": (
        "Send POS to cutoff, UP to a short bass accent and DOWN to a noise VCA. Click BIAS, raise SENSE fully and start with short DECAY. From the bottom, sweep up in one second. Rest for two seconds, return to the bottom to hear the noise and rest for two more seconds. Now sweep up in a quarter second. Listen for the same final cutoff and a stronger quick attack.",
        "Choose this over LAST for separate rising and falling accents with a shared decay time. Rest between trials to let the tails die away. Core has no reset jack. Slow motion may never clear the detector and diode thresholds.",
        "Flank both seams with knobs and cable every output. Flick PLAY to both stops ten times while nudging DECAY. Reject a grazed cap, missed end or false opposite hit after rest.",
        "Shortlist for filter players if the idle wiper stays quiet at full sensitivity."
    ),
    "P061-A": (
        "Feed POS to a low pass and LAST to the brightness of a second voice. Monitor UP and DOWN on separate meters. Centre BIAS and lower SENSE. Raise PLAY through its full travel in a quarter second. Rest two seconds at the top, descend in one second and rest two seconds at the bottom. LAST should hold the first peak during the return, then step down when the motion detector releases. Allow 100 ms after each stop for release before the short copy and erase cycle.",
        "LAST remembers either direction even at minimum SENSE. A pause ends the stroke and preserves LAST. To erase both memories, keep PLAY still, pulse CLEAR to 5 V for 20 ms and return it to 0 V for at least 20 ms. A continuing stroke can start a new capture after CLEAR goes low.",
        "Patch all five sockets with knobs on both sides. Flick PLAY ten times for clearance, then separate measured strokes by two seconds. In a separate reset trial, pulse CLEAR during the copy and raise SENSE with the other hand. Reject a snag, stale peak after reset or change to POS.",
        "Keep for call and response if repeated notes survive the short transfer interval."
    ),
    "P061-B": (
        "Use STILL to enable a held chord, POS for its tone and UP and DOWN for contrasting percussion. Set BIAS at zero and DWELL low. Move PLAY, pause and extend DWELL before the next pause. Expect the chord to wait longer and a fresh decisive stroke to silence it.",
        "Choose this over LAST for the length of the silence between strokes. The timer listens before SENSE. Very slow creep can still count as rest.",
        "Fit the four leads between knobbed neighbours. Make ten full flicks while a second hand changes DWELL. Reject contact, or a chord that returns early after a clear restart stroke.",
        "Reserve for deliberate rests until partial ramp reset and tremor are checked."
    ),
    "P062-Core": (
        "Patch MID to cutoff, GAP to stereo width and LEAD to a voice switch. Set WIDTH halfway and SHIFT to zero. Lift both fingers together, then open the interval evenly. Exchange 1 V and 4 V with two fingers. Listen for a fixed tone centre, narrowing then widening space and one switch.",
        "Unlike SIGN in its signed state, both hand orders give positive width. Near equality the previous leader can persist inside the hysteresis band.",
        "Fill all sockets. Slide together, split and reverse the order at equal height without releasing either cap. Reject a lifted finger, displaced MID or repeated LEAD edges.",
        "Shortlist for one-hand stereo control if equal-height crossing works with the intended caps."
    ),
    "P062-A": (
        "Send GAP to bipolar pan, MID to filter pitch and LEAD to a gate indicator. Set WIDTH halfway. Cross the fingers once in ABS and repeat in R−L after settling. The image should rebound in ABS and pass through centre in R−L while the lead hand changes.",
        "SIGN supplies direction to the pan without the extra remote input of B. A unipolar destination can silence half the move.",
        "Cable SHIFT and all outputs. Sweep together, split and swap heights in each switch state. Reject contact loss or a hidden state name. Leave 40 ms after switching and verify MID is unchanged.",
        "Prefer for a bipolar destination once switch transients are acceptable."
    ),
    "P062-B": (
        "Feed a slow ±1 V triangle to RCV, MID to cutoff, GAP to resonance and LEAD to a mute. Set SHIFT at zero and WIDTH low. Hold both fingers halfway. Turn AMT from its click toward positive and then negative. The lead changes half-cycle and MID moves at half the displaced voltage.",
        "Move the effective right hand without displacing its cap. Unlike SIGN, this moves all three results. Residual gain at the click can spoil a manual crossing.",
        "Plug both inputs and three outputs. At the click lift together, split and exchange heights. Repeat with RCV active. Reject cable contact or a LEAD change driven by RCV at the intended null.",
        "Keep for duets with a slow modulator if the centre error can be trimmed within the playing tolerance."
    ),
    "P063-Core": (
        "Connect A through D to four tuned VCA voices. Start with SOFT low and DEPTH clicked. Sweep SCAN slowly through the chord. Push up OVER with the other hand halfway between voices. Listen for more simultaneous notes and stronger peaks. Return SCAN low and repeat with a 0 to 5 V TRAVEL ramp and positive full DEPTH.",
        "Choose the plain sweep over WRAP for a distinct final note. A wrong overlap can open a silent hole or make the chord unexpectedly loud.",
        "Leave five cords hanging. Sweep SCAN fully while riding OVER. Reject a touched plug, unreadable A, missing voice or peak arriving out of order.",
        "Shortlist as a chord scanner after comparing levels at narrow and wide overlap."
    ),
    "P063-A": (
        "Put a bass drone on A and a high note on D through separate VCAs, with B and C filling the chord. Centre DEPTH and lower OVER. Sweep to D in OFF, then repeat in ADD D. The bass should return with the high note. D should keep its own peak.",
        "WRAP adds the fourth rounded window to A. B can reduce an individual voice but cannot recall the first at the top. High overlap makes the extra level easy to misjudge.",
        "Fit TRAVEL and four output leads. Ride OVER through two full scans. Change WRAP between passes, allow 40 ms and reject any cord over a state, interrupted throw or disappearing D.",
        "Keep for octave returns if the summed bass leaves enough headroom."
    ),
    "P063-B": (
        "Feed four drum resonators through VCAs from A through D. Centre DEPTH, ease SOFT down and lift all four level sliders. Sweep SCAN with moderate OVER, then drop LC. The third accent and its light should disappear while the fourth still lands on time.",
        "LA through LD attenuate after detection. Core changes all windows together. The red level caps follow the positive scaled windows, so a dark lane can also be outside its region.",
        "Hang five leads. Sweep SCAN while opening OVER, then hold SCAN at the last peak and lower LD. Reject a shifted neighbour, a blocked D plug or a change in C from that move.",
        "Reserve the wider bank for accent work. Confirm fingertip separation, lamp visibility and simultaneous rail load first."
    ),
    "P064-Core": (
        "Send a slow bipolar wave to X, a rising envelope to Y, PROD to filter modulation and MASK to a meter. Start ROUND low, AMOUNT up and XA centred. Bias YB slightly negative. Listen for a fading movement that returns reversed as Y crosses the offset.",
        "The wet path can disappear completely. B can keep X going at this point. Multiplier feedthrough can leave motion even at a nominal null.",
        "Patch all four leads. Hold YB just off centre and bring XA to its click. Reject a dragged pointer. With both offsets zero compare all four ±2 V input combinations for a positive MASK and negative PROD only with opposite signs.",
        "Shortlist as a sign lesson once feedthrough is low enough to hear the erasure."
    ),
    "P064-A": (
        "Take bipolar pressure to X, a slow triangle to Y and listen to PROD through a VCA control. Watch MASK. Click XA and YB, lower ROUND and lift AMOUNT. Compare XY with XX between phrases. In XX either pressure direction should open the voice. Doubling a small input should give roughly four times the response.",
        "XX puts biased X on both ports. Unlike rectifying Core with a fixed Y, the curve flattens at the origin. An offset shifts that quiet spot.",
        "Patch X, Y and both results. Hold YB offset and null XA in XY. Select XX, wait 40 ms and move YB. Reject a hidden lever state, a shifted XA or persistent Y dependence.",
        "Keep for pressure shaping if the quiet region survives real controller offset."
    ),
    "P064-B": (
        "Send a ±1 V triangle to X and a slow 0 to 2 V envelope to Y. Take PROD to pitch modulation and MASK to a meter. Centre XA, raise AMOUNT fully and start with ROUND low and BASE down. Set YB near −2 V so the envelope crosses the wet null near 1.02 V. Listen for the vibrato to disappear and return inverted. Lift BASE halfway and repeat. The triangle should continue through the wet null while MASK still falls.",
        "BASE adds a fraction of buffered X to PROD alone, taken before XA. Its red lamp reads the positive dry wiper voltage. It can stay dark while negative X passes through. Unlike Core, PROD can cancel away from the wet null. Check headroom when both terms add.",
        "Fill all sockets. Return XA to its click while holding YB just off zero, then ride AMOUNT against BASE. Reject a dragged bias, crossed caps or MASK following BASE at fixed wet level.",
        "Prefer for continuous vibrato after confirming clean separation of the dry and wet paths."
    ),
    "P065-Core": (
        "Connect UP and DOWN to matched oscillator pitch inputs. Play a 0 to 2 V NOTE line, hold ROOT at zero, click FINE, open RANGE fully and set AXIS halfway. Listen for unison at 1 V and contrary motion either side. Raise ROOT to transpose both.",
        "This pivot stays under the hand between notes. SET adds memory. Noise on the axis appears twice in the reflected pitch.",
        "Cable all four jacks. Sweep AXIS end to end and return FINE to its click without turning RANGE. Reject contact or drift in UP plus DOWN away from twice the pivot at zero ROOT. Record error in cents at both loads.",
        "Shortlist for contrary motion if loaded tuning holds over the full interval."
    ),
    "P065-A": (
        "Route both outputs to tuned voices. Lower AXIS, click FINE and hold ROOT at zero. Settle NOTE at 1 V before raising SET to 5 V. Keep NOTE steady for at least 15 ms after the rising edge. Capture occurs at the close of the nominal 7 ms window. Give SET at least 20 ms high and 20 ms low, with rising edges at least 40 ms apart. Play above and below that pitch, then add a small manual correction.",
        "The stored note adds to the manual pivot. Core has no held reference. The AXIS lamp excludes the sample. Keep the total pivot between −0.05 and 2.05 V to avoid spoiling the reflection.",
        "Fit five cords. Before sampling, sweep AXIS and reset FINE without disturbing RANGE. Lower AXIS before SET. Reject a snag or continuing tracking while SET stays high. Log loaded sum error in cents during the hold.",
        "Defer long sustained intervals until droop and capture timing are measured."
    ),
    "P065-B": (
        "Patch UP and DOWN to two oscillators and keep ROOT at zero. Set a modest pivot of 0.25 V with AXIS and RANGE, leaving FINE clicked. Play ascending notes in MIR, then switch to PAR between phrases. Expect a falling reply in MIR and a steady six-semitone interval in PAR.",
        "PAIR reverses the NOTE coefficient. Both settings share the DOWN intercept at NOTE zero. In PAR the interval stays twice the pivot, so the mirror unison rule no longer applies.",
        "Fit all four leads. Sweep AXIS and reset FINE in each state, keeping RANGE fixed. Reject a brushed PAIR or obscured state. After 40 ms compare MIR sum and PAR difference at zero ROOT in cents.",
        "Keep for alternating harmony if the switch step can be managed between notes."
    ),
}
