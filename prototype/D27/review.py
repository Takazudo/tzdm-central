"""Author observations from the matched-scale SVG review, plus untried hand tests."""

# D16 and D19 comparison images use the same suffix as the candidate.
REFERENCES = {
    "P131": ("P076", "P091", "Heel & Toe spreads the opening over a bank. Echo Relay puts a stop beside the return. Here PUNCH has to stay reachable during the whole TAIL stroke."),
    "P132": ("P079", "P094", "Rim Distance separates hit order from timbre. Moving Null keeps the anchor apart from its moving controls. Look for a fixed landing pitch outside the bend gesture."),
    "P133": ("P077", "P092", "Wire Drag puts the shell and wires on tracks. Spring Brake leaves a separate end to the stroke. Here listen for the two shells even with SNAP down."),
    "P134": ("P077", "P095", "Wire Drag separates the snare output and Afterimage separates early and late energy. Here one stroke raises both wire bands while a dial changes their relative weight."),
    "P135": ("P078", "P093", "Grain Spill offsets a third stroke and Hiss Freeze splits the blend from the read position. Here keep a single interval stroke separate from common transposition."),
}

# Compact observation, Play observation, practical failure criterion.
NOTES = {
    "P131-Core": (
        "BASE and TONE bracket PUNCH. Its pointer meets the middle of TAIL across a narrow gap, so a thumb can stay level while the index finger changes the onset.",
        "The upper diagonal holds tuning and colour. The empty space below TONE separates that setup from the low PUNCH and TAIL pair.",
        "Mark BASE at 55 Hz. Alternate short and long TAIL with PUNCH held, then release for a second hit. Reject if BASE or TONE moves, or the OUT boot catches the return."),
    "P131-A": (
        "SPAN sits directly below BASE for setting the pitch response before dropping to PUNCH. The PITCH and OUT boots nearly meet above the two strike inputs.",
        "BASE and SPAN share the top row. PITCH reads to the right of the third plug, leaving the low PUNCH grip beside the lit slot.",
        "Patch PITCH last. Set half SPAN, sweep TAIL while turning PUNCH and return to SPAN. Reject a disturbed BASE mark or a mistaken ACC pull."),
    "P131-B": (
        "DAMP and ENV sit above the three regular ports. Their opposite nut colours separate a stop command from the follower. PUNCH is level with TAIL.",
        "DAMP is third down. TAIL is inside the right hand’s three-dial arc. The DAMP legend sits close to the moving finger, so read it before the stroke.",
        "Hold PUNCH, raise TAIL and assert DAMP from the patch. Reject if finding ENV disturbs OUT or a DAMP lead pulls the finger off the lower stop."),
    "P132-Core": (
        "BEND sits beside FALL near the top. BASE is the displaced bottom dial, below DEC, so the resting pitch is set before reaching up.",
        "BASE stands alone at the top right. BEND faces the low slot and DEC is below the pair near OUT, giving pitch and level different end points.",
        "Mark BASE at 52 Hz and DEC high. Alternate both FALL stops with BEND at two octaves. Reject a moved mark or a hand that mistakes DEC for BEND."),
    "P132-A": (
        "BASE caps the slot. BEND is across from its upper end. DRIVE and DEC follow down the left, above TRIG and ACC. The low red sockets flank that pair.",
        "The lower DEC and DRIVE pointers sit across from each other. BODY reads just left of DEC. BEND faces the middle of FALL with BASE well above.",
        "Sweep FALL with BEND held, then trade DEC against DRIVE while comparing BODY and OUT. Reject a bumped BASE on the upstroke or a displaced BODY plug."),
    "P132-B": (
        "BENDCV and CLICK share the upper patch row. The long CV name clears the three leads below. BASE is below DEC, away from BEND.",
        "BEND faces a central FALL slot. The gap left of the cut keeps the final V of BENDCV visible. The two red outputs stack below it.",
        "Insert BENDCV with both outputs occupied. Hold BEND halfway and vary FALL. Reject if the hand masks which lead is CLICK after release or brushes BASE."),
    "P133-Core": (
        "The middle SNAP pointer aligns with TONE. TUNE is up out of the way and WIRE lies between the live grip and TRIG.",
        "TONE is on the cable side of SNAP. WIRE is a separate low target, leaving more room to lift away from the blend before changing decay.",
        "Move TONE stop to stop at zero SNAP, then bring SNAP back while shortening WIRE. Reject if TUNE drifts or the WIRE grip catches TRIG."),
    "P133-A": (
        "RATIO and SNAP flank the middle of the TONE slot vertically. The two adjacent red sockets put SKIN nearest the right edge.",
        "The tuning pair occupies the top. SNAP faces TONE and WIRE drops below. The bottom SKIN lead can be traced separately from OUT above it.",
        "Monitor SKIN, hold TONE midway and reach from RATIO to SNAP. Reject if the change moves TUNE or requires unplugging either output."),
    "P133-B": (
        "WIRE leads directly down to HP and the black NOISE socket. SNAP meets TONE high up, away from the source change.",
        "WIRE and HP are side by side below the blend. NOISE is the third port on the left, above the return path to OUT.",
        "Swap a grounded NOISE lead for a source with all other ports occupied. Reject if HP turns during insertion or the hand cannot return to the same SNAP setting."),
    "P134-Core": (
        "TUNE and BEND lead down to TONE. The low SNAP throw passes TONE toward DEC, so the decay mark is the one to watch.",
        "The upper triangle groups both oscillators’ pitch and decay. TONE and SNAP face each other below it, separating wire brightness from shell length.",
        "Mark DEC short. Alternate accents, ride SNAP and turn TONE toward bright. Reject if DEC moves or the hand stops short of zero SNAP."),
    "P134-A": (
        "DEC sits above SNAP. TONE and SPLIT follow one another beside the slot, leaving WIRE at the lower right for isolated monitoring.",
        "The pitch pair shares a row. TONE and SPLIT are to the right of SNAP. The WIRE legend sits just left of the track name near its lower stop.",
        "Listen to WIRE separately. Sweep TONE against SPLIT, then close SNAP. Reject if the hand reaches DEC by mistake or confuses WIRE and OUT."),
    "P134-B": (
        "ACC2 occupies the lower left away from ACC. GRAIN is the last dial before the trigger row, where a stiff patch boot could interfere.",
        "ACC2 sits below the TONE name on the left. The line break between them is visible. GRAIN is separated from DEC by the wire controls.",
        "Break the ACC normal at ACC2 while holding SNAP. Reject if the wrong accent is pulled, or a turn of GRAIN moves TONE."),
    "P135-Core": (
        "EDGE meets RATIO high on the panel, with BASE above and DEC far below. The short return leaves the finger clear of the staggered strike sockets.",
        "BASE sits above the interval track and DEC below it. EDGE is on the right at mid travel, leaving a straight stroke beside the patch column.",
        "Set BASE once. Sweep RATIO against EDGE and return to the centre by sight. Reject if BASE shifts or the ACC cable has to be held aside."),
    "P135-A": (
        "RATIOCV and PAIR sit above TRIG, ACC and OUT. Both long and short interval names remain visible on different levels, well below and beside EDGE.",
        "The full RATIOCV name sits below and left of RATIO. PAIR is the last red socket. The interval finger can leave the low end before tracing the CV lead.",
        "Monitor the free PAIR and vary RATIO with EDGE held. Reject a mistaken OUT pull or a CV boot that blocks the lowest interval."),
    "P135-B": (
        "ATT and DEC follow EDGE down toward CHOKE. The interval slot starts high, clear of that jack, with CHOKE and OUT inside the two strike leads.",
        "The lower ATT and DEC pair reads across the face. The CHOKE label clears the hanging leads and RATIO ends above both decay controls.",
        "Hold DEC long, change ATT and assert CHOKE during the tail. Reject if DEC shifts, the CHOKE cable fouls ATT or the next interval stroke hits BASE."),
}
