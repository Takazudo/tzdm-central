"""Audition scores and choices. Electrical assumptions live in the matching C08 report."""
from typing import NamedTuple


class Score(NamedTuple):
    gesture: str
    listen: str
    reject: str
    verdict: str
    compact: str
    play: str


SCORES = {
    "P036-Core": Score(
        "Set DRIVE halfway without D-CV. Leave ROOT down. Trade H2 for H3, hold the third up and ease DRIVE back.",
        "With OUT alone in the mix, listen for the lower note returning. At the 5 V peak mark, look for 400 Hz on EVEN and 600 Hz on ODD. The drawbars change OUT alone.",
        "Cable both taps. Reject if H2 moves with the DRIVE turn, either number disappears or a quiet third is buried by multiplier error.",
        "Keep for deliberate detuning of the cancellation. A would slowly correct the amplitude that makes this phrase work.",
        "The two taps sit directly below their drawbars. Come up from ODD to H3 past the outside of DRIVE.",
        "Reach diagonally up to DRIVE with H3 held low. Its top corner leaves the space under the drawbars for the whole hand."),
    "P036-A": Score(
        "Mark 5 V peak on IN and centre DRIVE by level. Start FREE. Hold H3 up, flip MATCH to AUTO and sustain a softer 4 V peak note.",
        "Compare the returning 200 Hz component on ODD after six seconds in each state. AUTO should reduce the change. Leave ROOT down to hear the correction in OUT.",
        "With EVEN and ODD filled, lower H2 and turn DRIVE while keeping H3 still. Fail if AUTO is hidden or the first note after a rest clips as the loop settles.",
        "Reserve for sustained lines with uneven level. Prefer Core for a short attack where the two slow sensors retain the last note.",
        "MATCH below ROOT lets the left hand arm AUTO while the right trims DRIVE under H3.",
        "Read FREE above AUTO on the right. Toggle with the same hand that sets DRIVE, leaving two fingers on H2 and H3."),
    "P036-B": Score(
        "Leave X empty, ROOT down and H2 up. Reduce the driven 200 Hz voice to 2 V peak before connecting X. Keep D-CV at zero. Only then patch a 310 Hz cosine at 4 V peak into X. Trade H2 for H3 and ease DRIVE down.",
        "At those levels expect 110 and 510 Hz on EVEN at 0.8 V peak each. The ideal ODD magnitude stays within 5.35 V. Keep the driven voice at or below 2 V peak while grounding X to hear the remaining linear term on ODD. Unplug X at the same reduced level to restore the local product.",
        "Keep both taps wired. Reject if changing X tugs H2 during the H3 and DRIVE move or if the cross term saturates ODD.",
        "Keep for two-player intervals. Core has no way to replace just one factor. Check DC and headroom before comparing levels.",
        "The extra factor ends the input row. Trace EVEN just right of H2 and ODD directly below H3.",
        "The X cord descends outside ODD from a separate shoulder below DRIVE. Try a live replacement from the right."),
    "P037-Core": Score(
        "Centre SHIFT and set SLOPE steep. With one finger on each edge, close the opening from both ends and exchange heights. Reverse the move.",
        "Listen for a thinner BAND through the crossing. Finite slopes leave sound. Add REST at unity to recover the dry loop, then move SHIFT without changing the gap.",
        "Patch L-CV and H-CV. Fail if either lead separates the fingers or REST overloads while BAND fades. Allow 40 ms after each sweep.",
        "Keep as the continuous pass version. Unlike A in OUT, both edges shape one series path and SLOPE always works.",
        "Follow the broad edge gap down to the two knobs. HIGH and SHIFT share the right hand.",
        "The tighter pair frees the right side for SLOPE over SHIFT. Keep the first hand across LOW and HIGH while the second turns SHIFT."),
    "P037-A": Score(
        "Set ORDER to PASS and turn SLOPE up. Cross LOW and HIGH on a noisy chord, reopen them and change to OUT while listening to BAND.",
        "In OUT, BAND carries half the sum below LOW and above HIGH. Turn SLOPE back as a control experiment. Only PASS should respond. REST remains dry minus the selection.",
        "Fit both CV leads and exchange heights. Fail if a knuckle flips ORDER, the wrong outside band vanishes or a switch break produces an unacceptable click.",
        "Keep for cutting the middle out of a chord. Core’s subtraction alone cannot choose the independent outer filters.",
        "PASS and OUT sit between the two strokes. Check both labels before sweeping inward, especially with fingers angled toward each other.",
        "ORDER moves below SHIFT. A player changing modes mid-phrase gets an uninterrupted pair and a separate lever hand."),
    "P037-B": Score(
        "Track with LOCK low for at least 1 ms. Capture a narrow opening high. Nudge SHIFT during repeated short holds while moving the two edges toward a wider next opening.",
        "Expect BAND to follow SHIFT during the hold, then jump to the new slider and CV sums on release. Try 100 ms high at room temperature and compare REST at unity.",
        "Cable both CVs and LOCK. Cross the sliders during repeated holds. Fail if the gate hides H-CV, either edge creeps or SHIFT also freezes. Hot leakage already threatens interval accuracy.",
        "Hold for drift and current review. This is the only window that can prepare a new opening while transposing the old one.",
        "LOCK sits between the two edge cables. Pull it down through the gap between IN and BAND before the crossing.",
        "LOCK has its own socket below SHIFT, outside both edge cords. Trace each aligned edge and CV pair without passing the gate."),
    "P038-Core": Score(
        "Use BREATH to add air to the saw. Space F1, F2 and F3 by ear. Stop touching the peaks. Pull WIDTH down while turning SIZE across zero.",
        "Track the three peaks in VOICE. HIGH always isolates the F3 band. Raise F2 above F3 to hear the distinction. With SCALE steady, the spacing in octaves should survive the move. Mute both sources and check the ringing dies away.",
        "Cable SCALE. Fail if F3 moves with WIDTH, a fourth pitch control seems to appear or the narrowest peak sustains itself.",
        "Retain as a reference on power hold. It exposes joint bandwidth and transposition without A’s stationary notch.",
        "WIDTH starts 9 mm lower than F3. Reach down to SIZE on the same side, avoiding the third pitch.",
        "SIZE sits above the delayed WIDTH stroke. Set all three pitches on the left and pivot the other hand between size and damping."),
    "P038-A": Score(
        "Set BREATH toward air. Fix SIZE at its click and raise NASAL while sweeping F2 through 1.59 kHz. Then hold F3 and steer WIDTH and SIZE together.",
        "The middle feed should dip near the fixed notch while HIGH, the F3 band, stays unchanged with SIZE fixed. Translate the vowel away from that frequency to hear the dip lose its effect.",
        "With SCALE patched, trade NASAL against F2. Fail if WIDTH moves too, a bridge mismatch makes a boost or HIGH changes from NASAL alone.",
        "Hold for current and notch matching. Keep the experiment for a stationary hollow spot that Core’s three moving peaks cannot provide.",
        "Two lower lanes separate timbre from pitch. Read NASAL inside WIDTH and set it before the joint sweep.",
        "NASAL is the higher outside stroke beyond WIDTH. Reach from F2 across to that outside lever with the free hand."),
    "P038-B": Score(
        "Start near the saw end of BREATH. Hold a vowel and give WHISP a 100 ms high gate. Release, then repeat as WIDTH narrows and SIZE passes its click.",
        "Listen for the pitched source to fade to air at the same resonances and the preset blend to return on release. Compare shorter gates for partial fades.",
        "Patch SCALE and WHISP. Fail if the gate cord covers SIZE, F3 shifts under a finger or a pitched whistle persists in the air.",
        "Hold for power and feedthrough. Choose for repeatable consonants that return to the previous blend without turning BREATH as Core requires.",
        "WHISP stands above the middle of the patch row. Bring the cord down between SCALE and VOICE.",
        "Find WHISP on the far left under F1, away from the SIZE and WIDTH hand. Follow its cord to the left of IN."),
    "P039-Core": Score(
        "Turn DRIVE fully clockwise and set BLEND wet. Hold STEP low while moving BIAS through the click. Re-centre electrically, then spread STEP.",
        "Look for five plateaux on a slow ±2 V triangle, then fewer crossings as the walls spread. Add ERROR to STAIR at equal gain to recover IN. BLEND changes MIX alone.",
        "Fit S-CV and all three output leads. Fail if the BIAS pinch touches a plug or a wall chatters repeatedly. Avoid interpreting transitions inside the ±180 mV static guard.",
        "Keep as the straight-code reference on current hold. Unlike B it follows detail between clock edges.",
        "BIAS falls straight under STEP. Hold the slider from above and turn from below, well above MIX.",
        "The central column puts DRIVE above BIAS. Reach sideways from STEP to the click, leaving BLEND to the other hand."),
    "P039-A": Score(
        "Centre BIAS, open DRIVE and leave STEP near its low end. Compare CODE up at UP and down at FOLD on the rising half of a slow triangle.",
        "Read nominal STAIR levels from low to high input. FOLD gives −2, +1, 0, −1, +2 V. Check the reversed middle run in MIX at full BLEND and the corresponding jumps in ERROR.",
        "Cable S-CV and every output. Sweep BIAS through zero with STEP held down, then flip CODE. Fail on an accidental switch throw or a spur on the first sign reversal.",
        "Hold for current and overshoot. Keep if the centre reversal is useful. Core can move the walls but cannot reverse a step.",
        "Set CODE between the two tracks before reaching for BIAS. The upper word UP selects the straight run.",
        "CODE sits under BLEND. Change sign order without reaching between moving tracks and check the lower FOLD legend above MIX."),
    "P039-B": Score(
        "Keep CLOCK low for 50 ms at startup. Open DRIVE. Sample the ramp at 100 Hz, stop on a nonzero plateau and widen STEP while listening at STAIR.",
        "STAIR should wait for the next rise while ERROR follows IN around the stored value. Check that dry signal still passes through MIX at minimum BLEND.",
        "Cable all outputs, S-CV and CLOCK. Hold STEP down and turn BIAS through zero. Fail if the clock lead pulls the grip or the word changes between edges. Keep decisions stable ±10 µs around capture.",
        "Keep for syncopated held levels. Core would continuously recalculate the changing wall crossings. Verify the first valid word before use.",
        "CLOCK closes the black input row above the red MIX end. Leave it in place during the BIAS sweep.",
        "CLOCK sits under the isolated wet control. Compare the held code to dry by moving BLEND without crossing the timing lead."),
    "P040-Core": Score(
        "Set OFFSET at zero and KNEE hard. Park BOTTOM fully up for −5 V and TOP halfway for +3 V. Lift DRIVE toward 1.5×.",
        "On a 3 V peak sine expect the positive crest alone to lose 1.5 V. Compare CLIP to CUT, then soften KNEE to hear rounding enter CUT before the stops.",
        "Cable both outputs. Fail if the DRIVE stroke shifts BOTTOM or the clamp hangs after a large crest. Lower drive and check CUT approaches zero with hard knee and no clipping.",
        "Keep for independent half cycles. A in LINK would force the negative side to follow TOP.",
        "The extra gap and 4 mm drop mark DRIVE beside the stops. Turn KNEE below that stroke.",
        "DRIVE starts a separate lower sweep with KNEE above it. Reach across from the two high stops without moving BOTTOM."),
    "P040-A": Score(
        "Begin in SPLIT with hard KNEE, centred OFFSET and a high BOTTOM. Raise DRIVE against a halfway TOP. Switch to LINK and lower BOTTOM.",
        "Both onsets should now follow TOP. BOTTOM changes CLIP makeup alone. Monitor CUT for an unchanged residual as makeup falls.",
        "Patch CLIP and CUT. Fail if DRIVE knocks BOTTOM, a linked BOTTOM changes the floor or bounce restores SPLIT. Check the level jump before comparing by ear.",
        "Hold for current and switching. Retain for matching the loudness of symmetric clipping without a separate gain hand on Core.",
        "Read SPLIT and LINK between the two incoming leads. Decide the meaning of BOTTOM before touching the stops.",
        "LINK is below TOP, to the left of OFFSET. Keep the right hand on DRIVE and change modes with the left."),
    "P040-B": Score(
        "Set hard KNEE and zero OFFSET. Park BOTTOM high, TOP halfway and ADD down. Raise DRIVE. Start with a direct CUT to RETURN cable at reduced level, then try a filtered return.",
        "Keep RETURN within ±3 V. Raising ADD should bring a straight return toward the driven waveform on CLIP. A filtered return restores only the treated peaks. CUT should stay independent.",
        "Monitor both outputs into high impedance. Fail if the RETURN loop catches ADD during DRIVE, BOTTOM shifts or the return feeds CUT and builds gain.",
        "Hold for current and feedback checks. Keep for replacing the missing crest in place, a path absent on Core.",
        "ADD ends the bank over RETURN. In a separate untested loop trial, dress the return below KNEE and clear both right-hand strokes.",
        "DRIVE and ADD sit lower than the stops in parallel. Follow the outer lane down to RETURN before comparing dry and treated peaks."),
}


class Instrument(NamedTuple):
    name: str
    sketches: tuple[int, int, int]
    compact: str
    play: str
    lamps: str
    trade: str


INSTRUMENTS = {
    "P036": Instrument(
        "Harmonic Extractor", (14, 14, 10),
        "Three equal drawbars over a lower drive station",
        "Three lower drawbars with DRIVE above the right shoulder",
        "ROOT, H2 and H3 follow positive wiper excursions including DC. A glowing H2 can reflect a constant offset. Keep DC away from speakers.",
        "The bank stays on a 14.1 mm pitch with all three audio tracks upright. With H3 down, DRIVE sits just below its cap with no intervening socket."),
    "P037": Instrument(
        "Moving Pass Window", (10, 10, 10),
        "A wide crossing above a horizontal pair of shared knobs",
        "Adjacent edge controls beside a vertical shaping column",
        "LOW and HIGH show lever position. Neither includes edge CV or SHIFT.",
        "The wider edge interval leaves room for contrary finger motion. Keep both CV leads below that crossing."),
    "P038": Instrument(
        "Moving Vocal Tract", (12, 14, 12),
        "A three-peak row with a lowered bandwidth lane above SIZE",
        "A high pitch bank opposite a SIZE dial over a low WIDTH stroke",
        "F1, F2, F3 and WIDTH indicate position, independent of SCALE and SIZE.",
        "The lower start distinguishes WIDTH without requiring a reach up past its cap to find SIZE."),
    "P039": Instrument(
        "Voltage Terraces", (10, 10, 10),
        "A threshold lane over BIAS, opposite the wet lever and DRIVE",
        "Two outside strokes around a centre stack of DRIVE and BIAS",
        "STEP reports span setting only. BLEND senses positive audio and DC at its wiper. It can light at the dry end or go dark at a negative held level.",
        "BIAS sits under STEP, away from the MIX lead. The hand changing the threshold can approach on a single side."),
    "P040": Instrument(
        "Unequal Clipping", (12, 12, 16),
        "Two adjacent stops beside a slightly lower gain lane",
        "Upper stops and a lower right drive stroke under KNEE",
        "TOP, BOTTOM and DRIVE show position. D-CV and the actual clip point are invisible.",
        "The separation before DRIVE is larger than between the limits. KNEE below it allows a forward stroke followed by a turn."),
}


LAMP_CHANGES = {
    "P037-B": "A moved light previews the release setting even while the sound holds.",
    "P038-A": "NASAL follows positive excursions of the blended excitation, so it can dim at the notch.",
    "P040-A": "In LINK the BOTTOM light follows the makeup setting.",
    "P040-B": "ADD responds to positive return excursions and DC. An empty RETURN should leave it dark.",
}

# Keep these scoped warnings until the matching circuit patch and digest are reviewed again.
PATCH_NOTES = {
    "P036-B": (
        "**Shared patch on hold.** Follow the reduced-level sequence below. For the separate "
        "EVEN-only calibration, leave X empty and check for 400 Hz with the 200 Hz voice at 5 V peak. "
        "The 5 V × 4 V cross-product example is a calculation for EVEN only. Do not play that "
        "combination. ODD can demand 19.375 V even when its jack is empty."
    ),
    "P038-A": (
        "Feed a 4 V peak saw, mix in air with BREATH and patch SCALE. Compare VOICE with HIGH "
        "while F3 stays fixed. HIGH follows the third band even if another peak is higher."
    ),
}
