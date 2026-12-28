"""Playing instructions and falsifiable hand tests for the five delay and ambience studies."""

# Name, prior widths, two hierarchies, glance/setup, indicator meaning and width constraint.
MODELS = {
    91: (
        "Echo Relay", (14, 14, 14),
        "Park the time pair above PASS and RETURN. Slide right from RETURN to the bottom switch. Set DAMP and WET above the switch bank.",
        "A gap divides timing from feedback. Each hand can stay in its own pair. The low patch row frees the left wrist to cover TIME1 and TIME2 together.",
        "Start in CUT with RETURN down. After settling, set DAMP and WET for MIX, then select RUN. Watch both time caps. CUT stops new injection and feedback, so audio already inside each delay can still emerge. The dry contribution can continue.",
        "TIME1 and TIME2 glow with the divider voltage. Read their positions for relative length. PASS and RETURN lamps show hand settings even when XCV biases the route or KILL opens the loop.",
        "The paired time controls keep terminal 1 down. They need 14 mm between axes in this bank. A single bank with two more 11.1 mm pitches needs 57.4 mm across including a plug. Stacking the two pairs trades those pitches for a 14.6 mm pinch pitch and a 9.05 mm dial edge. This row needs 5.05 + 10.6 + 14 + 14.6 + 9.05 = 53.3 mm."),
    92: (
        "Spring Brake", (10, 12, 12),
        "Keep DRIVE and PICK together at the top left. The rightmost throw always closes the gate downward. Stagger HPF and OPEN below the bank to leave room for a pinch.",
        "Separate HIT from the return pair. Bring both tank leads out at the left end of the lower rail so their bend starts below the brake stroke.",
        "These listening patches depend on a qualified isolated tank and a successful dummy-load check. DRIVE goes only to the tank input. Its pickup goes to PICK. Start with HIT down. Set HPF and OPEN for the strike, then watch WASH while cutting BRAKE. OPEN changes the slice, while BRAKE changes what leaves recovery.",
        "Red shows the manual HIT, WASH and BRAKE settings. A lit HIT does not indicate a trigger or safe coil current. A closed return can hide a ringing spring.",
        "A left plug beside three swept fingers needs at least 5.05 + 10.6 + 22.2 + 5.55 = 43.4 mm across the active row. Even seven sockets fit vertically at 15 mm pitch."),
    93: (
        "Hiss Freeze", (10, 10, 10),
        "Find HEAD by the right edge, then drop to HOLD. BLEND buffers the sweep from SPAN. FADE and SPEED form a vertical setup pair below SPAN.",
        "Latch with the left hand while the right scrubs HEAD beside SPAN. The bottom leads free the upper left for HOLD. BLEND has its own outside lane.",
        "Set SPEED and FADE before capture. Check the HOLD lever by sight. FIX or a high GRAB stops writing. To start recording again select REC and release GRAB. LOOP remains available with BLEND fully dry.",
        "SPAN, HEAD and BLEND light with manual travel. HEAD cannot show the offset from POS or confirm that recording stopped.",
        "Three adjacent 11 mm grips plus the plug lane and registration need at least 43.4 mm when a plug lies beside the stroke. The lower trim pair uses height instead of a second dial lane."),
    94: (
        "Moving Null", (12, 16, 14),
        "Read the sweep above the cable row. RATE and DAMP flank a lower INVERT lever, away from the MIX cap. Patching below keeps LAG clear at the left edge.",
        "Start at the top with RATE and DAMP. Flip above MIX, then reach down to LAG. Left-side cables make the lower stroke accessible from below.",
        "Set DAMP to minimum for the clearest comparison. With DEPTH down, park RATE. Look at MIX before and after throwing INVERT. Compare SUM against SHIFT, the signed moving branch alone. Both paths at SUM share the converter timebase.",
        "Red follows each slider. A bright LAG cannot report the relative delay once CV moves it. Use the lever to read polarity.",
        "Four straight Ø10 plugs with 0.1 mm between neighbours and 0.05 mm at each edge need 40.4 mm. Staggering the plugs by 3 mm frees the horizontal pitch. A fourth slider needs a bank of at least 44.4 mm. A fifth socket moves the plugs to a column beside three faders requiring 43.4 mm in all."),
    95: (
        "Afterimage Reverb", (10, 10, 10),
        "Move from LATE through EARLY to DUCK. SIZE sits under the late side. KEYHP is lower and to the right so the detector hand can approach from the edge.",
        "Place EARLY and LATE side by side, with SIZE below LATE. A separate right column couples DUCK to KEYHP. The bottom rail gets both stereo leads out of that pinch.",
        "Set SIZE and MIX first. With KEY empty, IN feeds the detector. A plug in KEY changes only the detector source. Watch ENV on a scope while trimming KEYHP and compare the attacks in LEFT and RIGHT.",
        "EARLY, LATE and DUCK light with manual travel. ENV follows the filtered key before DUCK. A strong envelope can coexist with an unchanged tail.",
        "A left plug beside three live fingers needs 43.4 mm including edge and registration reserves. Three 18 mm dial grips cannot share a row here. MIX steps below the room and detector pair."),
}

SPRING_START = (
    "After a successful dummy-load check, use a qualified isolated tank. "
    "Keep HIT down and FIRE low through reset and allow 500 ms to settle. "
)

# Gesture, audible distinction, hand rejection, curation, and reason for selection.
GUIDES = {
    "P091-Core": (
        "Feed a short rim hit to IN. Pan A and B apart and monitor MIX separately. Set TIME1 short and TIME2 long. Lift RETURN cautiously and sweep PASS from local echoes to exchanged answers. Pull KILL to CUT at the bar line.",
        "Listen for a dip around the middle of PASS. This version moves the rhythm between the two lines without asking the player to manage polarity.",
        "Cable A, B and MIX. With both time caps at opposite stops, reach from full RETURN to CUT in one beat. Reverse the caps and repeat. Fail if PASS moves or feedback keeps building.",
        "Try this first for a two-hand dub break. Rule it out if the repeats grow on any route.",
        "Slide sideways from the right return slot to the only lever. Play buys room between the time and return pairs."),
    "P091-A": (
        "Feed two distinct drum hits to IN. After the first, raise PAUSE over the second. Keep RUN engaged and sweep PASS with RETURN raised. Listen at A and B for the first hit crossing alone. Release PAUSE for the next phrase.",
        "A rests the input without emptying the pattern. A dry second hit at MIX is expected if WET leaves dry signal in the blend.",
        "Patch PAUSE, A, B and MIX. Hold PAUSE high, spread TIME1 and TIME2, then move directly from maximum RETURN to CUT. Reject a snag on the top lead, a new wet second hit or a missed CUT.",
        "Choose for punched rests over a continuing rhythm. Check for gate clicks and verify that CUT wins during PAUSE.",
        "PAUSE heads the column so a masking gate stays away from the emergency cut. Play makes changes to the gate patch easier from below."),
    "P091-B": (
        "Patch short clicks to IN and compare A with B. Set the time caps apart, push PASS toward crossing and ease up RETURN. Switch FLIP from POS to ALT. Compare successive complete tours on a scope.",
        "ALT reverses the B-to-A cross leg. Each round trip through both lines changes sign. Local repeats should keep their sign.",
        "Patch A, B and MIX. Keep FLIP in ALT, swap both time stops and move from high RETURN to KILL. Fail if the hand selects POS instead, brushes PASS or cannot interrupt the loop.",
        "Reserve for players layering the two sends. Check polarity on a scope before attributing a change in tone to cancellation.",
        "KILL sits below FLIP in the outside column. Play gives the two switches separate, wider targets."),
    "P092-Core": (
        SPRING_START
        + "Monitor MIX and WET separately. Set THRU to ADD, open BRAKE and set WASH low but audible. "
        "Raise HIT cautiously. Sustain a chord at IN and pulse FIRE once. "
        "On beat two, pull BRAKE down with WASH steady. Listen for the dry chord at MIX. "
        "Reopen BRAKE while the spring still rings to catch the remaining tail at WET.",
        "This separates the strike length from the heard wash. Shorten OPEN on a second chord and compare drive energy with the same dry attack.",
        "Fit dummy DRIVE and PICK leads plus WET and MIX. Pull BRAKE to its stop in one beat without shifting WASH. Reject a lead that pushes the wrist sideways or a brake that retriggers the strike.",
        "Prioritize the mute-and-reveal gesture only after tank matching. Driver heat and hum can disqualify it.",
        "The tank pair occupies one side and BRAKE the other. Play gives the striking hand more space to change HIT independently."),
    "P092-A": (
        "Leave IN empty. Set THRU to WET and patch a sparse trigger to KICK. Open BRAKE and lift HIT cautiously. Catch the short internal thump as a wash, then cut every other decay.",
        "KICK supplies an independent excitation even in silence. FIRE alone would admit an empty slice in this patch.",
        "Fit both tank leads and alternate dummy FIRE and KICK leads. Close BRAKE on each downbeat with WASH fixed. Reject a crossed trigger, a stalled stroke or overload when the two strikes coincide in a later qualified test.",
        "Keep for percussion without a sound source. Prove combined drive limits before trying coincident events.",
        "KICK follows FIRE in the left stack. Play trades a wider row for a separate approach to each trigger."),
    "P092-B": (
        SPRING_START
        + "Connect ROOM and WET to separate monitor buses. Open BRAKE and set WASH low but audible. "
        "Raise HIT cautiously. Sustain a chord at IN and pulse FIRE once. "
        "Lower WASH, restore it, then close BRAKE. Compare the continuing ROOM tail "
        "against the two changes at WET.",
        "ROOM leaves before both gain controls. It can carry an uninterrupted decay while the main return plays stops.",
        "Patch DRIVE, PICK, ROOM, WET and MIX. Pull BRAKE fully down in one beat, leaving WASH fixed. Reject a ROOM lead over the stop or a load on ROOM that changes WET.",
        "Pick for parallel returns. Check hum and recovery loading with both buses connected.",
        "ROOM begins the output group just above WET. Play helps when those two leads need frequent swaps."),
    "P093-Core": (
        "Send a noisy chord into IN. Listen to MIX with BLEND partway up and monitor LOOP separately. Throw HOLD to FIX just after the attack. Shorten SPAN and drag HEAD through the captured grain while playing a new dry note.",
        "The chord can stop evolving while the direct note continues. Turn FADE up just enough to soften the join and compare the remaining attack.",
        "Patch GRAB low and POS steady. Set FIX and sweep HEAD end to end four times. Fail if the lever returns to REC, the dry timing changes or the join clicks on a captured ramp.",
        "Lead with this option for texture studies. Check the seam and the release back to writing.",
        "HEAD has an edge to follow and HOLD sits clear below it. Play suits simultaneous changes to HEAD and SPAN."),
    "P093-A": (
        "Record a sharply picked note fading into hiss. Hold it with FIX and park POS. Raise REV halfway through the slice. Listen for the hiss to climb back toward the pick without reversing the live note at MIX.",
        "A changes the read direction between the same boundaries. Turning SPEED down in Core only slows forward motion.",
        "Cable GRAB low, POS and REV. Make four full HEAD strokes with FIX engaged. Toggle REV near the join each time. Reject an accidental REC, a skipped boundary or a burst at reversal.",
        "Choose for backward swells. Stress reversals during an overlap before relying on the attack.",
        "REV follows POS on the cable side while the scrubbing hand uses the opposite edge. Play separates the capture hand from both."),
    "P093-B": (
        "Catch a short scrape with FIX. Send END to an envelope trigger and monitor LOOP. Halve SPAN at fixed SPEED, then move HEAD. Expect a faster pulse train with one event per forward wrap.",
        "B makes loop length available as rhythm. A jump to a different read address must not create an extra beat.",
        "Patch GRAB low, POS and END. Sweep HEAD four times through the upper stop while HOLD stays at FIX. Reject an extra trigger from a seek, a double beat at the seam or a release.",
        "Keep for clocking another voice. Confirm the receiving module accepts the short pulse.",
        "END closes the stack beneath LOOP, easy to trace by touch. Play puts them next to one another below the scan bank."),
    "P094-Core": (
        "Send a bright sustained note to IN. Set MIX halfway and DEPTH down. Listen to SUM and check SHIFT separately. Throw INVERT from POS to NEG and slide only LAG. Peaks and dips should exchange places.",
        "This is the simplest polarity comparison. With modulation stopped, doubling the relative delay should halve the spacing between adjacent dips on a swept sine.",
        "Patch CV at zero, SUM and SHIFT. Mark MIX halfway. Flip twice, then sweep LAG alone. Reject any shift at MIX, a cable over the lever or a polarity change missing from SHIFT.",
        "Start here for the clearest notch-spacing test. Check path alignment if the dips fill in.",
        "A low central lever keeps the switching finger below the MIX sweep. Play moves that lever above MIX for a top approach."),
    "P094-A": (
        "Play a short metallic hit into IN. Begin at zero RETURN, set MIX halfway and shorten LAG. Raise RETURN slowly and alternate POS and NEG. Compare the ring at SHIFT with the comb at SUM.",
        "The limited regeneration uses the damped tap before inversion. Changing the output sign should leave the regeneration law intact.",
        "Patch CV at zero, SUM and SHIFT. Leave MIX halfway, throw INVERT and sweep LAG alone. Then change RETURN beside MIX. Reject any balance drift, unintended feedback change or growing ring.",
        "Choose for pitched metal tails. Check stability near the shortest delay and maximum return.",
        "RETURN occupies its own slot between DEPTH and MIX. Play gives the polarity hand a separate upper approach."),
    "P094-B": (
        "Hold a steady tone at IN. Set MIX halfway, choose NEG and lower DEPTH and DAMP. With CV at zero, bring LAG to the calibrated 6 ms test point. Slowly sweep ANCHOR through zero and compare SUM with SHIFT.",
        "The reference moves past the delayed tap. Listen for the dip at equality and check that the leading branch changes sides. Use a removable service witness for the calibrated LAG position. There is no centre detent.",
        "Patch CV, ANCHOR, SUM and SHIFT. Flip at half MIX, park ANCHOR and sweep only LAG. Reject a moved balance, touching plugs or a null that cannot be repeated after calibration.",
        "Hold for calibration review. Test the proposed 1 kHz residual before describing the crossing as accurate.",
        "The top socket takes ANCHOR on both. Compact keeps the lever below the stroke. Play gives the reference lead more room beside the upper dials."),
    "P095-Core": (
        "Feed two closely spaced notes to IN. Put a bass-heavy rhythm into KEY. Raise DUCK and turn KEYHP until low hits stop pulling down the early reflections. Compare ENV and both stereo returns while the first tail hangs on.",
        "The key selects which attacks clear space. It leaves the previous late wash available even on a strong second strike.",
        "Patch KEY, LEFT and RIGHT. Mark LATE and SIZE. Raise DUCK and trim KEYHP together. Reject a wandering mark, a hidden detector dial or a late tail that pumps with ENV.",
        "Try first for busy arrangements. Verify early and late responses separately on a double strike.",
        "DUCK and KEYHP approach from the same side, opposite LATE. Play places the detector pair directly in line."),
    "P095-A": (
        "Let a sustained chord build at LEFT and RIGHT. Raise FREEZE before the next note. Trigger KEY with each new attack and ride DUCK. Release FREEZE between phrases to hear the room return to decay.",
        "New late injection stops while the held field circulates. The early taps still answer fresh notes. A SIZE change waits for release.",
        "Patch KEY, FREEZE and both returns. Hold the gate high and move DUCK and KEYHP with LATE and SIZE marked. Reject a disturbed mark, a new note entering the held wash or a jump on release.",
        "Reserve for sustained backgrounds. Check long holds for energy drift, clipping and release discontinuities.",
        "FREEZE takes the top socket, away from both room adjustments. Play frees the upper edge for a wider two-hand spread."),
    "P095-B": (
        "Strike a short chord and key the next attack externally. Patch TAPS to a separate rhythm bus. Raise DUCK and compare TAPS to LEFT and RIGHT, then turn MIX dry while listening to the separate bus.",
        "TAPS follows EARLY and ducking before MIX. The stereo wash can disappear into dry sound while the mono reflections keep playing.",
        "Patch KEY, TAPS, LEFT and RIGHT. Ride DUCK and trim KEYHP without disturbing LATE or SIZE. Reject a displaced mark, carrier noise or a late tail leaking into TAPS.",
        "Keep for separate rhythmic processing. Check the dedicated output for ripple and stereo cancellation.",
        "TAPS follows the stereo pair above ENV. Play makes it easier to repatch those four sends from below."),
}
