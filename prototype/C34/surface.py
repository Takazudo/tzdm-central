"""What each control does, its legend, normal and electrical load."""

from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

SWITCH = {
    "MINOR": ["MINOR", "MAJOR"],
    "FAIR": ["RANDOM", "FAIR"],
    "DOT": ["BAR", "DOT"],
    "ZERO": ["NOW", "ZERO"],
}
SCALE = {
    "ROOT": ("Key of the scale", "12 zones C…B, 10% of a zone as hysteresis", "secondary"),
    "MINOR": ("Major or natural minor", "2 states, read every 1 ms, accepted after 8 equal reads", "setup"),
}
ROLE = {
    166: {
        "STEPS": ("Number of stairs between −5 and +5 V", "2…16 in 15 zones", "live"),
        "ROUND": ("Time in which one stair bends into the next", "0…250 ms", "live"),
        "OFFSET": ("Slides the input under the stairs. With nothing in IN it climbs them by hand", "−5…+5 V", "live"),
        "IN": ("Voltage to cut into stairs", "−5…+5 V, survives ±12 V", "patch"),
        "S-CV": ("Adds to STEPS", "−5…+5 V, 3 stairs per volt", "patch"),
        "OUT": ("The stairs", "−5…+5 V", "patch"),
        "EDGE": ("One pulse 1 ms after a stair begins", "0/5 V, 2 ms", "patch"),
        "CLK": ("A rising edge lets OUT go to the stair under IN", "rises at 1.83 V, falls at 1.33 V", "patch"),
        "REST": ("What the stairs threw away, IN minus OUT", "−10…+10 V", "patch"),
    },
    167: {
        "FUZZ": ("Width of the zone in which chance decides", "0…100% of the gap between two notes", "live"),
        **SCALE,
        "IN": ("Pitch to place on the scale", "0…5 V, survives ±12 V", "patch"),
        "TRIG": ("A rising edge asks for one decision", "rises at 1.83 V, falls at 1.33 V", "patch"),
        "OUT": ("The chosen note", "0…5 V, 1 V/oct, 0 V = C", "patch"),
        "UPPER": ("The note above won", "0/5 V, 2 ms", "patch"),
        "LOWER": ("The note below won", "0/5 V, 2 ms", "patch"),
        "F-CV": ("Adds to FUZZ", "−5…+5 V, 20% per volt", "patch"),
        "FAIR": ("Independent draws, or shares paid back exactly", "2 states, read every 1 ms", "live"),
    },
    168: {
        "TOP": ("Voltage at which G6 lights", "0…5 V", "live"),
        "BOTTOM": ("Voltage at which G1 lights", "0…5 V", "live"),
        "HYST": ("How far a gate must fall below its line before it goes out", "16…229 mV", "secondary"),
        "IN": ("Voltage that climbs the ladder", "0…5 V, survives ±12 V", "patch"),
        **{f"G{k}": (f"Rung {k}" + (", at BOTTOM" if k == 1 else ", at TOP" if k == 6 else ""), "0/5 V", "patch")
           for k in range(1, 7)},
        "DOT": ("Fill the ladder up to the voltage, or light only the last rung", "2 states", "live"),
        "LATCH": ("High keeps all six gates as they are", "holds above 1.83 V, frees below 1.33 V", "patch"),
    },
    169: {
        "IN": ("Audio or slow voltage", "±5 V nominal, ±10 V before clipping", "patch"),
        "G-CV": ("Adds to GAIN", "−5…+5 V, 12 dB per volt", "patch"),
        "GAIN": ("Level that the ladder walks to", "0…−60 dB, silence at the bottom", "live"),
        "STEP": ("Height of one rung", "12 zones 1…12 dB", "live"),
        "FADE": ("Time for one rung", "0…200 ms", "live"),
        "OUT": ("IN at the present rung", "±10 V", "patch"),
        "MOVE": ("One pulse when a rung is left", "0/5 V, 2 ms", "patch"),
        "ZERO": ("Leave a rung at once, or when IN crosses 0 V", "2 states, read every 1 ms", "setup"),
        "CLK": ("One rung per rising edge", "rises at 1.83 V, falls at 1.33 V", "patch"),
    },
    170: {
        "SWEEP": ("Filter note, snapped to the scale", "C2…C7", "live"),
        "RING": ("How long the filter rings", "Q 1…47 nominal", "live"),
        **SCALE,
        "IN": ("Audio into the filter", "±5 V, survives ±12 V", "patch"),
        "F-CV": ("Adds to SWEEP before the scale", "−5…+5 V, 1 V/oct", "patch"),
        "OUT": ("Band around the note", "±5 V", "patch"),
        "PITCH": ("The note as a voltage", "0…5 V, 1 V/oct, 0 V = C2", "patch"),
        "HIT": ("A rising edge strikes the filter", "rises at 1.83 V, falls at 1.33 V", "patch"),
        "GLIDE": ("Time to slide from note to note", "0…500 ms", "secondary"),
        "MOVE": ("One pulse on arrival at a new note", "0/5 V, 2 ms", "patch"),
    },
}
PLUGGED = {
    166: "No cable: OUT follows IN freely",
    167: "No cable: follows IN and draws 8 times per second",
    169: "No cable: rungs follow each other freely",
}
GATE_IN = ("CLK", "TRIG", "HIT", "LATCH")
GATE_OUT = ("EDGE", "UPPER", "LOWER", "MOVE")


def surface(b):
    fields, gates = [], []
    for c in b.ident["controls"]:
        p, n = c[0], c[1:]
        function, span, priority = ROLE[b.idx][n]
        lamp, states, extra = None, [], {}
        normal, load = "Stays where it is put", "Own follower"
        block, op = "hands", {"s": "slider", "k": "knob", "b": "signed", "t": "toggle"}.get(p)
        if p == "i" and n in GATE_IN:
            op, load = "gate", "About 90 kΩ, clamped to 0 V and VCC"
            gates.append(n)
            normal = "0 V"
            if n in ("CLK", "TRIG"):
                normal = "Plug test pattern. " + PLUGGED[b.idx]
                extra = dict(normal=normal, reason="A cable at 0 V must differ from no cable")
        elif p == "i":
            op, normal, load = "input", "0 V", "1 MΩ, 4.7 kΩ in series, clamped to the rails"
            fields.append(n)
        elif p == "o":
            block, normal, load = "send", "Always driven", "10 kΩ or more, up to 10 nF"
            op = None
        elif p == "t":
            states = SWITCH[n]
            normal, load = "Two fixed positions", "10 kΩ to " + ("5 V" if n == "DOT" else "3.2 V")
            if n == "DOT":
                op = None
        elif p == "s":
            lamp = "Red, brighter as the lever goes up"
            fields.append(n)
        elif p == "b":
            normal = "0 V at the centre click"
            fields.append(n)
        else:
            fields.append(n)
        if op:
            b.call(op, block, "front" + c, control=c, **extra)
        b.controls.append(dict(
            id=c, label=n, role=ROLES[p], role_alias=None, reason=None, function=function, priority=priority,
            range=span, normal=normal, load=load, states=states, lamp=lamp, centre_zero=p == "b", block=block,
            instance="pending"))
    home = "brain" if b.digital else "path"
    audio = {169: ["IN"], 170: ["IN", "RING"], 167: ["IN"]}.get(b.idx, [])
    if b.idx == 166 and b.v == "B":
        b.edge("brain", "path", "IN", "signal to subtract from")
    b.cross("hands", home, "setting or voltage", [n for n in fields if n not in audio])
    if audio:
        b.cross("hands", "path", "signal", audio)
    if b.digital:
        b.cross("hands", "brain", "3V2 lever", b.toggles)
        b.cross("hands", "brain", "5 V gate", gates)
    else:
        b.cross("hands", "time", "5 V gate", gates)
    finish(b, b.ident["controls"])
