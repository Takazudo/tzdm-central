"""Function, range and priority of every control. Labels are the source IDs without their first letter."""

LEGENDS = {"MINOR": ["MINOR", "MAJOR"], "BELOW": ["ABOVE", "BELOW"]}
GATE = "0…5 V, high above 1.83 V, low below 1.33 V"
ROOT = ("Choose the note that the scale starts on", "12 zones C…B", "setup")
MINOR = ("Change the scale between major and natural minor", "MINOR or MAJOR", "setup")

CONTROLS = {
    "P151": {
        "SPREAD": ("Open the chord by one octave jump of one voice at a time", "5 zones, close to open", "live"),
        "ROOT": ROOT,
        "MINOR": MINOR,
        "IN": ("Set the chord root, rounded to the scale", "0…5 V, 1 V/oct", "patch"),
        "TRIG": ("Take a new chord at each rising edge. Empty, the chord follows IN", GATE, "patch"),
        "ONE": ("Root of the chord. SPREAD never moves it", "0…5.08 V, 1 V/oct", "patch"),
        "THREE": ("Third of the chord, one or two octaves up when spread", "0.25…7.42 V, 1 V/oct", "patch"),
        "FIVE": ("Fifth of the chord, one or two octaves up when spread", "0.5…7.67 V, 1 V/oct", "patch"),
        "SEVEN": ("Seventh of the chord, one or two octaves up when spread", "0.83…7.92 V, 1 V/oct", "patch"),
        "S-CV": ("Add to SPREAD. 5 V is the full fader", "−5…+5 V", "patch"),
    },
    "P152": {
        "STRICT": ("Pull the melody harder towards the chord", "Scale, chord plus ninth, chord only", "live"),
        "ROOT": ROOT,
        "MINOR": MINOR,
        "NOTE": ("Melody before it is pulled", "0…5 V, 1 V/oct", "patch"),
        "CHORD": ("Set the chord root, rounded to the scale", "0…5 V, 1 V/oct", "patch"),
        "OUT": ("Melody after the pull", "0…5.25 V, 1 V/oct", "patch"),
        "BASS": ("Root of the present chord", "0…5.08 V, 1 V/oct", "patch"),
        "MOVE": ("One pulse when OUT has changed to another note", "0/5 V, 5 ms", "patch"),
        "LAND": ("High pulls the melody onto a chord note, whatever STRICT says", GATE, "patch"),
        "THIRD": ("Third of the present chord, above BASS", "0.25…5.42 V, 1 V/oct", "patch"),
    },
    "P153": {
        "CHORD": ("Set the chord root, rounded to the scale. The octave is ignored", "0…5 V, 1 V/oct", "patch"),
        "TRIG": ("Move to the chord at each rising edge. Empty, a new chord moves by itself", GATE, "patch"),
        "ROOT": ROOT,
        "MINOR": MINOR,
        "REACH": ("Let voices jump further so that the lowest voice can take the root", "2…10 semitones", "live"),
        "V1": ("Lowest voice", "1.83…3.25 V, 1 V/oct", "patch"),
        "V2": ("Middle voice", "2.42…3.58 V, 1 V/oct", "patch"),
        "V3": ("Highest voice", "2.75…4.17 V, 1 V/oct", "patch"),
        "MOVED": ("One pulse when any voice has changed", "0/5 V, 5 ms", "patch"),
        "RESET": ("Return to a close chord with its root lowest", GATE, "patch"),
        "CENTER": ("Move the register in which the voices stay", "1…5 V", "live"),
    },
    "P154": {
        "ADD1": ("Set the scale steps from the root to V1", "10 zones, 0…9 steps", "live"),
        "ADD2": ("Set the scale steps from the root to V2", "10 zones, 0…9 steps", "live"),
        "ADD3": ("Set the scale steps from the root to V3", "10 zones, 0…9 steps", "live"),
        "ROOT": ROOT,
        "MINOR": MINOR,
        "IN": ("Set the root note, rounded to the scale", "0…5 V, 1 V/oct", "patch"),
        "ROOTV": ("The root note itself", "0…8 V, 1 V/oct", "patch"),
        "V1": ("Root plus ADD1 scale steps", "0…8 V, 1 V/oct", "patch"),
        "V2": ("Root plus ADD2 scale steps", "0…8 V, 1 V/oct", "patch"),
        "V3": ("Root plus ADD3 scale steps", "0…8 V, 1 V/oct", "patch"),
        "LATCH": ("High keeps the sounding chord, whatever the pitch and the faders do", GATE, "patch"),
        "SHIFT": ("Slide the whole chord along the scale. 1 V is seven steps", "−5…+5 V", "patch"),
        "TOP": ("Highest of V1, V2 and V3", "0…8 V, 1 V/oct", "patch"),
    },
    "P155": {
        "SWEET": ("Allow fewer intervals between the two voices", "5 zones, any note to fifths and octaves", "live"),
        "ROOT": ROOT,
        "MINOR": MINOR,
        "LEAD": ("First voice, rounded to the scale", "0…5 V, 1 V/oct", "patch"),
        "MATE": ("Second voice before it is matched", "0…5 V, 1 V/oct", "patch"),
        "ONE": ("First voice in the scale", "0…5.08 V, 1 V/oct", "patch"),
        "TWO": ("Second voice at an allowed interval from ONE", "0…6 V, 1 V/oct", "patch"),
        "CLASH": ("High while TWO is more than a semitone away from MATE", "0/5 V", "patch"),
        "BELOW": ("Keep the second voice on one side of the first", "ABOVE or BELOW", "live"),
        "S-CV": ("Add to SWEET. 5 V is the full fader", "−5…+5 V", "patch"),
    },
}

# A version whose added part changes the range of a Core control.
RANGE = {
    ("P151-A", "SPREAD"): "7 zones, close to open",
    ("P153-B", "V1"): "0…5.25 V, 1 V/oct",
    ("P153-B", "V2"): "0.42…5.58 V, 1 V/oct",
    ("P153-B", "V3"): "0.75…6.17 V, 1 V/oct",
}
