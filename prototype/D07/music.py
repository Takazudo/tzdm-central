"""Listening and hand trials. Values are stimulus choices or C07 targets."""
from typing import NamedTuple


class Song(NamedTuple):
    name: str
    sketch: tuple[int, int, int]
    compact: str
    play: str
    lamps: str
    reason: str


SONGS = {
    "P031": Song("Undertone Organ", (14, 14, 18),
        "Four divisors run left to right above the pitch dials. Approach the EXT and MIX sockets from below so neither lead returns over the middle two strokes.",
        "Bring leads down the left edge. Follow the pitch pair up to the four wider drawbars. The far right is reserved for the source and any cut.",
        "Read the relative heights of DIV2, DIV3, DIV5 and DIV7 against DRY. A lit bar can still be silent during clear or a missing clock.",
        "Four touching grip lanes plus DRY need at least 4 × 11.1 + 2 × 5.55 = 55.5 mm in one bank. Even 11 HP gives only 55.48 mm."),
    "P032": Song("Rotating Sine Pair", (10, 10, 12),
        "Pitch sits above the arc. Feed MOVE from below the tracks and take the outputs out under it. Find ANGLE from the left seam and DEPTH from the right.",
        "Run pitch and modulation down the left alongside the three phase taps. Follow the level tuning row down to ANGLE, then reach lower on the right for DEPTH.",
        "Read ANGLE for the resting blend and DEPTH for available travel. Neither shows instantaneous phase or endpoint dwell.",
        "Keeping the phase taps in a single row protects their order and lets MOVE hang between names."),
    "P033": Song("Crackle Field", (12, 14, 12),
        "Enter S-CV and R-CV below the tracks and dress both down through the output row. Follow REST across to the slightly lower WIDTH, then down to COLOR.",
        "Dress detector and quiet leads down the left. Pair SPARKS with REST above the centre. Reach over to the right for WIDTH with COLOR above it.",
        "Glance at REST for the quiet setting and WIDTH for the open time. SPARKS shows a threshold command. Count events at TICKS.",
        "Three side-by-side fingers and seam allowances need 33.3 mm. The 30 mm face at 6 HP cannot take the row."),
    "P034": Song("Difference Tone", (10, 10, 10),
        "BASE and GAP sit across the top. Take TRIM from below, between LEAK and DRIVE, with RAW and DIFF leads falling away beneath the pitch CVs.",
        "Take all leads down the left. Find the right carrier by following GAP straight down to TRIM. LEAK starts higher than DRIVE for a separate left-hand entrance.",
        "Read DRIVE for multiplication and LEAK for the deliberately added high pair. Darkness cannot prove that the carriers cancel.",
        "A pinch between two moving fingers needs 2 × 14.6 mm plus both 5.55 mm seams at equal height. Dropping TRIM slightly relieves the last part of both strokes."),
    "P035": Song("Reversing FM Voice", (10, 14, 14),
        "Choose coupling at the top right. Come down from tuning to BIAS between INDEX and BACK. Take MOD and I-CV down past the middle SIGN lead with REV at the right.",
        "All cables hang left. The upper row separates AC from the lower BIAS grip. Start with INDEX, pivot right to BIAS and drop the other hand onto BACK.",
        "Read INDEX for the panel contribution to sensitivity and BACK for reverse gain. Look at SIGN for direction, even with BACK dark.",
        "Keep the switch throw outside both the TUNE pinch and INDEX travel. A signed grip between moving faders also needs two 14.6 mm gaps when level."),
}


class Trial(NamedTuple):
    patch: str
    listen: str
    hands: str
    compact: str
    play: str
    pick: str


TRIALS = {
    "P031-Core": Trial(
        "Tune the internal pulse once, then patch a 420 Hz square into EXT and monitor MIX. Keep DRY just audible. Raise DIV2, bring in DIV3 and DIV5 together and finish on DIV7.",
        "Expect a fixed top over 210, 140, 84 and 60 Hz. LOW isolates the last two. Uneven pulse duty can hide a missed count, so solo each bar and count for ten seconds.",
        "With EXT, MIX and LOW in place, push DIV3 and DIV5 together from bottom to top. Reject any drift of DIV7 or DRY.",
        "The lower DRY start breaks the divisor line. The empty space between EXT and MIX separates sources from returns.",
        "DRY starts above the bank. Hold it there by sight while the two middle fingers rise.",
        "Choose Core for a sustained pedal chord. A adds a phrase restart that interrupts the bass."),
    "P031-A": Trial(
        "Feed a steady square to EXT, take MIX and LOW, and leave DRY halfway. Set a chord once. Hold START at 5 V across a bar line, then return to 0 V.",
        "DRY should remain as the bass tails die. Listen for the same chord attack after the two accepted falling edges. Sweep the release timing for a divided voice starting late.",
        "Patch START between phrases with EXT and MIX occupied. Ride DIV3 and DIV5 together during the next attack. Reject a pull on either outer register or DRY.",
        "START occupies the break between EXT and MIX. Mark the middle black nut before adding the last two plugs.",
        "Trace START as the third socket down. The clear lead stays away from the high DRY stop.",
        "Prefer A to Core for repeated downbeats if the four counters restart together. Keep Core for uninterrupted low drone."),
    "P031-B": Trial(
        "Drive EXT at 420 Hz. Listen to DIV5 and DIV7 at LOW, then add DRY at MIX. Set CHOP halfway and apply 5 V accents to CV. Keep DIV2 down.",
        "The DIV2 clock still cuts the deep pair on its low half. Expect roughly a quarter of their amplitude then and full return on the high half. A zero plug replaces the CHOP normal. Check for unwanted loss on both halves.",
        "With CV, EXT, MIX and LOW patched, move DIV3 with DIV5. Next hold DIV7 while taking CHOP to its low stop. Reject grazing LOW or moving DRY.",
        "DRY starts 5 mm lower than the four registers and sits directly over CHOP. CV moves up between EXT and MIX to leave LOW left of the CHOP stroke.",
        "CHOP drops below and to the right of DRY. The CV lead joins the left stack instead of emerging below the gate.",
        "Keep B for rhythmic subtraction below a steady high note. A would restart the whole low chord. Use Play if the stacked controls invite a wrong pull."),
    "P032-Core": Trial(
        "Set FREQ and TUNE once. Compare SIN and COS on a scope, then compare TURN with SIN. Centre ANGLE, patch a slow ±5 V triangle to MOVE and raise DEPTH.",
        "COS should lead SIN by a quarter cycle. TURN should sweep toward both without obvious pumping. Check midpoint level within 1 dB of the endpoints before attributing a pulse to phase.",
        "Fill MOVE and all outputs. Hold ANGLE halfway while pushing DEPTH to both ends. Reject cable drag or a change in the resting position.",
        "The step down from FREQ to TUNE repeats in the two tracks. TURN sits at the end of the three red nuts.",
        "The first two phase taps precede TURN in the column. A 19 mm drop picks out the excursion hand.",
        "Choose Core to animate a reference while keeping two fixed phases. B adds a product that needs a second source."),
    "P032-A": Trial(
        "Set 1 kHz, centre ANGLE and return MOVE to zero. Record SIN, COS and TURN against a fixed reference. Flip HALF from NORM to INV between phrases.",
        "Expect all three signs to reverse while SIN and COS keep their spacing. Compare after 40 ms. Listen separately for a click or a temporary collapse during the switch.",
        "Leave MOVE and the three outputs plugged. Hold ANGLE while sweeping DEPTH. Reject catching HALF, then reach the lever deliberately and read both states.",
        "HALF is a central landmark between the long strokes. Approach it head on after releasing both fingers.",
        "The lever sits over DEPTH, away from the middle of ANGLE. Read NORM above INV.",
        "Pick A for an opposite reference without repatching. Core is preferable for uninterrupted sweeps if the switch clicks."),
    "P032-B": Trial(
        "Tune TURN to 500 Hz with ANGLE central. Feed a 700 Hz sine into FOLLOW and listen to PROD. Start with MOVE at zero, then widen a slow sweep with DEPTH.",
        "Look for 200 and 1200 Hz at PROD. Unplug FOLLOW and expect the product to fall away while TURN continues. Residual carrier can mask the lower sideband.",
        "With FOLLOW, MOVE and every output filled, park a finger on ANGLE and sweep DEPTH. Trace PROD without unplugging TURN. Reject any forced change in ANGLE.",
        "FOLLOW terminates the input row. Read PROD at the far right below it, past the three phase taps.",
        "Trace the offset FOLLOW name down through the phase taps to the last red nut, PROD.",
        "Select B over Core to hear a separate ring product. Keep the four red outputs together even if the extra tap costs width."),
    "P033-Core": Trial(
        "Monitor TICKS and GRAIN. Set short WIDTH and advance SPARKS until events crowd together. Raise REST, lengthen WIDTH a little, then brighten COLOR.",
        "The gaps should open before the bursts lengthen. Compare starts in equal windows. Long REST can cap the count even as SPARKS rises. A new event inside the quiet interval fails the trial.",
        "Drive S-CV and R-CV at steady mid levels. Extend REST, keep one finger there and turn COLOR without nudging WIDTH. Check the last two strokes by touch.",
        "The two CVs sit above offset outputs. Find COLOR just below WIDTH.",
        "COLOR heads the right edge with a long drop to WIDTH. Leave the lower centre clear for the wrist.",
        "Choose Core for an independent bed of noise. A earns its extra socket when the performance must follow another rhythm."),
    "P033-A": Trial(
        "Set WIDTH once. Patch a field recording into SOURCE and listen to GRAIN while watching TICKS. Raise SPARKS until footfalls open the noise. Extend REST past the scuffs between steps.",
        "Expect internal noise with the timing of the peaks. A sustained high level should open once and need a fresh rise. Reject repeated starts or audible recording bleed.",
        "Fill both CVs, SOURCE and the outputs. Hold REST up as the other hand turns COLOR. Reject a hidden GRAIN name, a change of WIDTH or a mistaken pull on SOURCE.",
        "SOURCE ends the upper socket row. Its rightward spacing leaves a window for GRAIN between two leads.",
        "The long SOURCE name steps farther right than the other labels. It sits between the CVs and the two outputs.",
        "Prefer A to Core for following footsteps. Return to internal detection by unplugging SOURCE when peaks are too small."),
    "P033-B": Trial(
        "Keep WIDTH short, turn PAIR up until two cracks separate and raise REST to isolate each pair. Listen to GRAIN and count the two gates at TICKS.",
        "PAIR sets the gap after the first close. REST starts only after the second close. Reject a third gate or a busy peak stealing the second opening.",
        "Feed both CVs. Extend REST and turn COLOR with WIDTH fixed. Then vary PAIR alone and check that the inter-group silence still has the same minimum.",
        "PAIR sits on the left below the detector. COLOR stays on the right below WIDTH.",
        "The low PAIR dial is under the timing pair. COLOR is at the top of the opposite column.",
        "Choose B over Core for a double attack with a single colour. Count groups separately from gates when comparing density."),
    "P034-Core": Trial(
        "Monitor RAW and DIFF. Leave LEAK down, set DRIVE high and tune the carriers toward 4 and 4.2 kHz. Lower GAP, cross unison with TRIM and add a little LEAK.",
        "Expect 200 Hz and 8.2 kHz before filtering at the starting point. The lower tone should dominate DIFF until the carriers return. Check drift after warmup. The click marks zero correction and may miss unison.",
        "Hold GAP at its index and sweep TRIM through the click twice with both outputs patched. Reject any shift in GAP or contact with LEAK and DRIVE.",
        "The low dial visually splits the fader labels. The two red nuts sit at the outside corners.",
        "TRIM sits below GAP in a straight line. Pull DRIVE with the free hand below the tuning pair.",
        "Pick Core to play a low beat and deliberately reveal its parents. B is useful when the upper product needs a separate destination."),
    "P034-A": Trial(
        "Find the internal beat first with RAW and DIFF patched. Fix BASE at a 4 kHz left carrier. Mute, insert a centred 3.7 kHz sine into ALT, wait at least 100 ms, then listen and turn GAP.",
        "Expect a 300 Hz beat independent of the internal right pitch. A second moving beat suggests a leaking normal. Unplug ALT while muted and check that TRIM recovers its influence.",
        "With ALT occupied, turn TRIM through centre twice without moving GAP. Repeat after removing ALT. Reject catching DRIVE or any change of the fixed index.",
        "ALT occupies the far right below DRIVE. Read RAW and DIFF through the gaps between three incoming leads.",
        "ALT is the last black nut before RAW. Keep the substitution hand on the left and the trim hand on the right.",
        "Take A over Core for playing against a second oscillator. Avoid it when a common tuning sweep must move both carriers together."),
    "P034-B": Trial(
        "Fix BASE, raise DRIVE and shut LEAK. Take RAW to a scope, DIFF to one channel and SUM to another. Set 4 and 4.2 kHz, then open GAP slightly.",
        "Expect a 200 Hz low tone and an 8.2 kHz upper tone to rise together. Compare at the starting point for at least 35 dB dominance in each branch. Listen for low bleed in SUM.",
        "With all outputs filled, brace GAP while crossing the TRIM click twice. Ride LEAK against DRIVE. Reject moving GAP or tracing SUM to RAW.",
        "DIFF lies between RAW and SUM. Reach in from below for the middle return.",
        "Follow the left column down past RAW and DIFF to SUM. Upper product and high carrier spill have separate jobs.",
        "Prefer B to Core for splitting the two bands. Keep the high output distinct from LEAK, which adds carriers to DIFF."),
    "P035-Core": Trial(
        "Select DC once. Feed a ±5 V, 1 Hz triangle to MOD, raise INDEX and watch FULL beside SIGN. Turn BIAS through the click and open BACK into REV.",
        "SIGN should go high once per reverse interval. Follow FULL through each turn and listen for REV to fall quiet in forward travel. Reject chatter or an abrupt phase step.",
        "Patch MOD, I-CV at 5 V and SIGN. Hold INDEX high, turn BIAS through centre and bring up BACK. Reject brushing AC or changing TUNE.",
        "Use the gap below the stepped pitch pair to find BIAS. The rightmost red nut follows BACK.",
        "BIAS sits off the right of INDEX. The lowest two sockets are REV and SIGN, in that order.",
        "Keep Core for continuous reversals with a separate gated voice. B is for sustaining a particular modulation value."),
    "P035-A": Trial(
        "Choose DC and centre BAL. Start with MOD near −4.5 V, INDEX high and BACK halfway. Confirm reverse on SIGN, turn BAL just positive and pass the click to negative.",
        "Compare the way the returning REV bends FULL on either side. Reduce MOD or INDEX if the signed rate approaches ±9 V. Repeated crossings near zero can turn feedback into chatter.",
        "Fill MOD, I-CV at 5 V and SIGN. Sweep BIAS past centre with INDEX high and AC fixed. Next ride BACK against BAL. Reject a wrong detent or a switch change.",
        "BAL is the lower of two signed dials between the tracks. Read the lower tick before adding feedback.",
        "A 42 mm vertical separation puts BAL beside the bottom of BACK. It is a longer return to BIAS.",
        "Choose A over Core for self-modulation during reverse travel. Keep the wider choice available if two adjacent centre clicks cause confusion."),
    "P035-B": Trial(
        "Set DC and full INDEX. With MOD at −4 V, wait for SIGN high and raise FREEZE to 5 V for one second. Move MOD to +4 V, turn FREQ slightly and release FREEZE.",
        "The triangle should keep running backwards with adjustable pitch until release. Look for a clean return to forward travel. A warm hold can drift across the boundary.",
        "Patch MOD, I-CV at 5 V, SIGN and FREEZE. Hold INDEX up and sweep BIAS through its click without touching AC. Trace the gate lead while turning BACK.",
        "FREEZE ends the input row below BACK. Take REV from the red socket just inside it.",
        "Find FREEZE as the fourth socket down, the last input before FULL. The coupling lever stays high on the other side.",
        "Choose B to sustain a reverse interval while changing pitch. Core suffices for moving sweeps. Keep long holds conditional on measured droop."),
}
