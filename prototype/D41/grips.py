"""Hand studies, dimensioned from the top edge in mm.

First three columns set the Compact stroke centre on Core, A and B, accounting
for the extra cable or latch. Next two are Compact's first and second knobs
on three-knob versions. Last two set Play's stroke and right-hand pivot.
"""
GRIPS = {
    201: (43,86,43,20,57,49,24, "Reach from TIME to TURN, then trim FB while checking the alternating sides."),
    202: (78,86,78,20,70,53,24, "Hold PULL near the blend end while the other hand sets the coasting interval."),
    203: (51,86,51,20,57,57,24, "Centre SKIP near the feedback finger so a missing return can be restored immediately."),
    204: (62,33,62,20,61,61,24, "Widen the key window against FB without touching the timing dial."),
    205: (87,87,87,20,57,45,24, "Release LIFE toward MIX after choosing the colour loss with BITE."),
    206: (35,35,35,20,57,38,43, "Keep OPEN close to NEAR to compare the first room with the coupled pair."),
    207: (44,33,44,27,57,46,48, "Reach from EXIT to DEC to hear the splice on an extended tail."),
    208: (35,35,35,20,49,57,24, "Pair the overhead stroke with ABS while holding the floor spacing steady."),
    209: (62,33,62,32,68,67,34, "Bring RISE toward the TAIL grip while leaving WAIT fixed."),
    210: (40,40,40,20,57,54,37, "Move POROS between ROOM and DEC for a short keyed spill."),
    211: (52,34,55,26,60,45,36, "Set the detent first, then turn FB with the SPIN hand still centred."),
    212: (34,34,34,20,57,38,21, "Keep STEP high beside RATE to count notches before adding PEAK."),
    213: (74,34,70,26,72,65,43, "Pair HIGH with a lowered LOW grip to compare opposite excursions."),
    214: (83,34,76,20,68,66,42, "Open DRIFT against SIZE, then pull the wet blend down on resync."),
    215: (35,35,35,25,50,39,40, "Hold DWELL near the clock division while BEND shapes the next turn."),
    216: (43,34,44,28,50,46,39, "Raise STAGE with the knee finger nearby and GAIN reachable on the same pass."),
    217: (63,34,64,20,63,56,42, "Reach directly across from ASH to SAG. Keep SPLIT clear of that sweep."),
    218: (89,34,88,23,69,64,32, "Pull WEAR back toward MIX to check healing on the next lap."),
    219: (35,34,38,32,66,37,48, "Set DEPTH beside GAIN to find the first fold before moving TONE."),
    220: (64,34,63,18,64,58,32, "Keep REL level with SAG so the follower can be released with the same hand."),
    221: (55,34,55,25,55,49,48, "Set THR once and keep the two gap edges under the FADE hand."),
    222: (89,34,89,19,75,68,49, "Pair PINCH low with REL so a long notch can be blended out in one reach."),
    223: (38,34,39,21,45,36,31, "Keep LIFT between FLOOR and HOLD when searching for a quiet sustain."),
    224: (76,34,70,29,74,68,24, "Release LOCK toward MIX to compare the stereo gains against dry."),
    225: (69,34,69,30,69,59,49, "Put THR alongside FLASH for finding which hits light the shelf."),
    226: (48,34,72,20,57,45,24, "Set LEN before punching and pull OVER toward MIX to check the stored pass."),
    227: (47,34,49,19,54,47,51, "Span the brake stroke with DOWN and UP, then rest the release hand over MIX."),
    228: (61,34,59,34,56,60,34, "Reach between adjacent cutoff dials while lifting SEND toward the upper edge."),
    229: (46,34,46,19,44,44,47, "Bracket ARC with COUNT and SLEW before taking the next step."),
    230: (34,34,34,20,57,45,24, "Watch the return lead while sweeping FADE from the delay grip toward dry."),
}
