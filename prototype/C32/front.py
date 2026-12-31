"""Printed names and electrical contract of every control, per study."""

# Upper throw first, open contact. Up is what the switch is named after.
CONTACTS = {"MINOR": ["MINOR", "MAJOR"], "ABOVE": ["ABOVE", "BELOW"], "REV": ["REV", "FWD"]}
LEGEND = {}

GATE = "100 kΩ to ground, 100 kΩ to the comparator"
CV = "1 MΩ, 4.7 kΩ series"
HAND = "10 kΩ track on 3V2"
LAMP = "10 kΩ track, lamp servo beside it"
JACK = "1.5 kΩ, use ≥100 kΩ and ≤10 nF"
OUT = "Holds the last note, TN open"
LOW = "Low, TN open"


def key(note):
    return {"ROOT": ("Root note, twelve zones from C to B clockwise. "+note, "12 zones, C…B", "Where it was left", HAND, "secondary"),
            "MINOR": ("Third, sixth and seventh of the scale", "natural minor or major", "Lever position",
                      "10 kΩ pull-up, open then grounded", "setup")}


def pitch(span, text):
    return {"OUT": (text, span, OUT, JACK, "patch")}


FACE = {
    "P156": {
        **key("A turn starts one run into the new key"), **pitch("−2…+5.1 V", "The note of the run, 1 V per octave"),
        "SPEED": ("Notes per second, up is faster", "1…40 notes/s", "Up increases", LAMP, "live"),
        "SPAN": ("How much of IN reaches the scale, up is wider", "0…100%", "Up increases",
                 "10 kΩ track fed by the IN follower", "live"),
        "IN": ("Slow voltage that draws the melody", "±5 V", "0 V", CV, "patch"),
        "HIT": ("One pulse per note", "0/5 V, 5 ms", LOW, JACK, "patch"),
        "TURN": ("Pulse with the first note after a change of direction", "0/5 V, 5 ms", LOW, JACK, "patch"),
        "CLK": ("Play one waiting note per rise, SPEED rests", "0…5 V, rise at 1.8 V", "PROBE", GATE, "patch"),
        "GAP": ("Silence after each note", "0…500 ms", "Clockwise increases", HAND, "live"),
        "IDLE": ("High while no note waits", "0/5 V", "High at rest, TN open", JACK, "patch"),
    },
    "P157": {
        **key("Heard on the next clock"), **pitch("0…4.92 V", "The present degree, 1 V per octave, root C at 2 V"),
        "LEAP": ("Largest step in scale degrees, up is wilder", "0…7 degrees, 8 zones", "Up increases", LAMP, "live"),
        "HOME": ("Pull towards the root, up is stronger", "0…100%", "Up increases", LAMP, "live"),
        "CLK": ("Take one step", "0…5 V, rise at 1.8 V", "0 V", GATE, "patch"),
        "RESET": ("Make the next clock play the root", "0…5 V, rise at 1.8 V", "0 V", GATE, "patch"),
        "HIT": ("One pulse per clock, also on a repeated note", "0/5 V, 5 ms", LOW, JACK, "patch"),
        "SOURCE": ("Choose the step: low is far down, high is far up", "0…5 V, clipped outside", "PROBE", CV, "patch"),
        "REPEAT": ("Chance that the note stays", "0…100%", "Clockwise increases", HAND, "live"),
        "SAME": ("Pulse with HIT when the note stayed", "0/5 V, 5 ms", LOW, JACK, "patch"),
    },
    "P158": {
        **key("The stored degrees are read in the new key"), **pitch("0…+6.1 V", "The slot that plays, 1 V per octave"),
        "IN": ("Line to stamp", "0…5 V, clipped outside", "0 V", CV, "patch"),
        "CLK": ("Next slot", "0…5 V, rise at 1.8 V", "0 V", GATE, "patch"),
        "WRITE": ("High stores IN in the slot that this clock reaches", "0…5 V, high above 1.8 V", "0 V", GATE, "patch"),
        "RESET": ("Make the next clock play the first slot", "0…5 V, rise at 1.8 V", "0 V", GATE, "patch"),
        "LENGTH": ("Slots in the loop", "1…8, 8 zones", "Clockwise increases", HAND, "secondary"),
        "MOVE": ("Lift the phrase by scale degrees", "0…7 degrees, 8 zones", "Up increases", LAMP, "live"),
        "HIT": ("One pulse per filled slot", "0/5 V, 5 ms", LOW, JACK, "patch"),
        "REV": ("Reading direction, also while writing", "backward or forward", "Lever position",
                "10 kΩ pull-up, open then grounded", "live"),
        "M-CV": ("Add to MOVE", "±5 V for ±7 degrees", "0 V", CV, "patch"),
        "WRAP": ("Pulse when the first slot is reached", "0/5 V, 5 ms", LOW, JACK, "patch"),
    },
    "P159": {
        **key("Heard on the next note, also inside an ornament"), **pitch("−0.2…+5.3 V", "Main note and neighbour, 1 V per octave"),
        "IN": ("Note to decorate", "0…5 V, clipped outside", "0 V", CV, "patch"),
        "TRIG": ("Start an ornament. Without a cable every new note starts one", "0…5 V, rise at 1.8 V", "PROBE", GATE, "patch"),
        "RATE": ("Speed inside the ornament, up is faster", "3…30 notes/s", "Up increases", LAMP, "live"),
        "TURNS": ("How often the neighbour is touched", "0…8, 9 zones", "Clockwise increases", HAND, "live"),
        "ABOVE": ("Side of the neighbour", "one scale step up or down", "Lever position",
                  "10 kΩ pull-up, open then grounded", "live"),
        "HIT": ("One pulse per note, main note included", "0/5 V, up to 5 ms", LOW, JACK, "patch"),
        "R-CV": ("Bend RATE while the ornament runs", "±5 V for ±1.66 octaves of speed", "0 V", CV, "patch"),
        "SWELL": ("Speed up towards the end, up is stronger", "1…4 × speed at the last note", "Up increases", LAMP, "live"),
        "END": ("Pulse with the last note", "0/5 V, up to 5 ms", LOW, JACK, "patch"),
    },
    "P160": {
        **key("Repeats still to come move into the new key"), **pitch("−2…+7 V", "Note and its repeats, 1 V per octave"),
        "IN": ("Note to repeat", "0…5 V, clipped outside", "0 V", CV, "patch"),
        "TRIG": ("Play IN and start a new tail. Without a cable every new note does", "0…5 V, rise at 1.8 V", "PROBE", GATE, "patch"),
        "DELAY": ("Time between repeats, up is longer", "40…1500 ms", "Up increases", LAMP, "live"),
        "REPEAT": ("How many repeats follow", "0…8, 9 zones", "Up increases", LAMP, "live"),
        "STEP": ("Scale degrees added on every repeat", "−4…+4, zero at the click", "Middle click repeats the same note",
                 HAND, "live"),
        "HIT": ("One pulse per note and per repeat", "0/5 V, 5 ms", LOW, JACK, "patch"),
        "CLK": ("Sets the delay. DELAY then picks a ratio", "0…5 V, rise at 1.8 V", "PROBE", GATE, "patch"),
        "KILL": ("Rise ends the tail, high keeps it off", "0…5 V, high above 1.8 V", "0 V", GATE, "patch"),
        "LAST": ("Pulse with the last repeat", "0/5 V, 5 ms", LOW, JACK, "patch"),
    },
}

# Only where a version changes what a shared control reaches.
WIDER = {("P158-B", "OUT"): "−1…+7.1 V", ("P160-A", "DELAY"): "40…1500 ms, with a clock 8 zones ¼…2"}
