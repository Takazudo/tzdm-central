"""What the hands do on each front, and what would make us throw a layout away."""

# version: gesture on both fronts, and a try that can reject the choice
TASKS = {
    "P151-Core": (
        "Hold a bass note and push SPREAD up with one finger. Each number on the fader is one voice that jumps an octave.",
        "Move from 0 to 4 in steps while turning ROOT with the other hand. Reject if a number stays hidden under the finger or ROOT turns by accident."),
    "P151-A": (
        "Push SPREAD through seven zones. The numbers stand 4.3 mm apart, so stop at 3 to float the seventh and at 6 for the widest chord.",
        "Stop at each of the seven numbers without looking at the oscillators. Reject if two of ten tries land in a neighbouring zone."),
    "P151-B": (
        "With SPREAD at the top only the falling half of the S-CV swing moves the chord. Use that to choose which half you hear.",
        "Pull the S-CV plug while holding SPREAD at 2. Reject if the hand pushes the fader into another zone."),
    "P152-Core": (
        "Ride STRICT like a volume fader while the melody runs. Bottom is the scale, the middle keeps the ninth, the top is the chord.",
        "Sweep STRICT in one bar with all five cables patched. Reject if the thumb reaches a cable before the end of the track."),
    "P152-A": (
        "The accents do the pulling, so one hand is free to turn ROOT between two phrases.",
        "Find the LAND jack by its name in the dark plugged view. Reject if it is taken for CHORD in two of ten tries."),
    "P152-B": (
        "Ride STRICT to decide how hard the pair pulls the lead.",
        "Swap the THIRD and OUT cables while all others stay in. Reject if a third cable must be moved."),
    "P153-Core": (
        "In 3000 random chords V1 plays the root 32% of the time with REACH at the bottom, 80% at 5 semitones and always at the top.",
        "Move REACH from end to end between two triggers. Reject if the hand has to leave the fader to pass ROOT or the switch."),
    "P153-A": (
        "REACH shapes the walk between two resets: a crawl at the bottom, wide steps at the top.",
        "Patch one clock to TRIG and a divided clock to RESET. Reject if the two cables hide each other's names."),
    "P153-B": (
        "Turn CENTER with two fingers while the thumb holds REACH. The register climbs with the triggers and not with the turn.",
        "Turn CENTER through its whole range with a finger on REACH. Reject if REACH moves by more than 1 mm."),
    "P154-Core": (
        "Lay three fingers on ADD1, ADD2 and ADD3 as on three keys. The printed number counts scale steps above the root of the chord.",
        "Go from 2-4-7 to 3-5-7 on the beat without looking. Reject if one of the voices lands on a wrong number in three of ten tries."),
    "P154-A": (
        "Nothing sounds different while you prepare, so the printed numbers are the only feedback.",
        "Prepare 0-0-0 to 4-7-9 under LATCH. Reject if a finger hides the number of its neighbour."),
    "P154-B": (
        "Set a chord shape with three fingers and let SHIFT carry it. Cross ADD1 and ADD3 and listen to TOP: it stays the highest note.",
        "Cross the outer two faders fully with one hand. Reject if the middle one moves."),
    "P155-Core": (
        "ALL, 3RD and 5TH beside SWEET are the three resting points for the finger, the ticks between them are the steps on the way.",
        "Ride SWEET between ALL and 5TH while LEAD and MATE run. Reject if a zone cannot be found by its mark."),
    "P155-A": (
        "Keep a finger on SWEET while the switch moves. The second melody changes sides, its intervals stay.",
        "Flip BELOW ten times in tempo with a finger on SWEET. Reject if SWEET moves into another zone."),
    "P155-B": (
        "SWEET sets where each phrase starts, so ride it from phrase to phrase and not inside one.",
        "Hold SWEET at 3RD and plug S-CV. Reject if the plug or its cable touches the hand."),
}

# study: arrangement of Compact, arrangement of Play
GROUPS = {
    "P151": ("All cables hang at the left edge, inputs above outputs. One thumb goes from ROOT to SPREAD and down to the switch.",
             "Outputs stand in the order of the chord, inputs below them. SPREAD and ROOT are far enough apart for one hand each."),
    "P152": ("STRICT is at the top beside NOTE and CHORD, the two voltages it judges. ROOT and the switch are below, out of its way.",
             "NOTE and CHORD come in at the left, STRICT pulls at the right, and the results leave at the bottom."),
    "P153": ("V3, V2 and V1 follow each other downward like the notes they carry. The thumb works in one column beside them.",
             "Inputs at the left, voices at the right in the order of their pitch. The hand stands between two curtains of cables."),
    "P154": ("Three faders side by side for three fingers of one hand, as narrow as their caps allow.",
             "Each fader has its own output straight below it. The fingers get 14 mm each, and ROOT stays with the other hand."),
    "P155": ("LEAD above ONE and MATE above TWO, each input over its own output. SWEET and the switches share the thumb column.",
             "LEAD and ONE at the left, MATE and TWO at the right. SWEET stands between the two melodies."),
}
SPECIAL = {
    ("P153-B", 0): "ROOT and CENTER sit above REACH, so the thumb can hold REACH while two fingers turn CENTER. V3 to V1 follow each other downward.",
    ("P153-B", 1): "REACH and CENTER stand side by side for two hands. Inputs at the left, voices at the right in the order of their pitch.",
    ("P155-A", 1): "LEAD and ONE at the left, MATE and TWO at the right with BELOW at the head of that column. SWEET stands between them.",
    ("P154-Core", 0): "V1, V2 and V3 hang under their own faders. IN and ROOTV drop between them, so no cable crosses the three fingers.",
}
