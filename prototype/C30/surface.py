"""Printed words, control tables and wiring of the 15 fronts."""
from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

from .hardware import Quantizer

LABEL = {"kSCALEA": "SCALE A", "kSCALEB": "SCALE B", "bDEG1": "1ST", "bDEG2": "2ND", "bDEG3": "3RD",
         "bDEG4": "5TH", "bDEG5": "6TH", "bDEG6": "4TH", "bDEG7": "7TH"}
WHY = {"kSCALEA": "A space makes the letter readable", "kSCALEB": "A space makes the letter readable"}
STATES = {"tMINOR": ["MINOR", "MAJOR"], "tSEVEN": ["FIVE", "SEVEN"], "tSLIDE": ["STEP", "SLIDE"]}
ROOTS = ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"]

# id: (function, range, what an unused or untouched control does)
COMMON = {
    "iIN": ("Melody to be put on notes", "0…5 V at 1 V per octave, survives ±12 V", "0 V, the lowest note"),
    "oOUT": ("Pitch for an oscillator", "0…5 V in tune, −0.29…+6.1 V at the limits", "Keeps the last note"),
    "oMOVE": ("One trigger for each new note, after the pitch has settled", "0 or 5 V for 2 ms", "Low"),
    "kROOT": ("Name of the first note of the scale", "12 zones C…B", "Stays in its zone until 1.2 % past a line"),
    "tMINOR": ("Picks the third, sixth and seventh of the scale", "Two positions", "As thrown"),
}
STUDY = {
    146: {
        "kSCALEA": ("Scale at the left end of BLEND", "8 zones, dark to bright", "Stays in its zone until 1.2 % past a line"),
        "kSCALEB": ("Scale at the right end of BLEND", "8 zones, dark to bright", "Stays in its zone until 1.2 % past a line"),
        "sBLEND": ("Hands the notes of A over to B, one at a time", "Bottom is A, top is B, one step for each note that differs", "Holds the mixture"),
        "iB-CV": ("Adds to BLEND", "−5…+5 V moves BLEND over its whole travel", "0 V, the fader alone decides"),
        "iSWAP": ("Exchanges A and B while high", "0/5 V, on above 1.8 V, off below 1.5 V", "0 V, not exchanged"),
        "oDIFFER": ("High while pure A and pure B would play different notes", "0 or 5 V, changes at most every 2 ms", "Low"),
    },
    147: {
        "iHEAR": ("Line that teaches the scale", "0…5 V at 1 V per octave, survives ±12 V", "The signal at IN"),
        "iMARK": ("Rising edge stores the note now at HEAR", "0/5 V for 1 ms or more", "0 V, nothing is learned"),
        "iCLEAR": ("Rising edge empties the memory", "0/5 V for 1 ms or more", "0 V, the memory stays"),
        "sKEEP": ("How many of the latest different notes may sound", "12 zones 1…12 notes", "Holds the number"),
        "oCOUNT": ("Number of notes that may sound now", "0…4.8 V, 0.4 V per note", "0 V while the memory is empty"),
        "iFREEZE": ("Ignores MARK while high", "0/5 V, on above 1.8 V, off below 1.5 V", "0 V, learning is on"),
        "kFADE": ("Life of a note that is not marked again", "Never at the left stop, then 60 s down to 1 s", "Holds the time"),
    },
    148: {
        **{f"bDEG{n}": (f"Bends every {word} of the scale down or up", "−50…+50 cents, zero in the click", "In the click the note is in equal temperament")
           for n, word in enumerate(("first", "second", "third", "fifth", "sixth", "fourth", "seventh"), 1)},
        "sAMOUNT": ("How much of all bends is heard", "0…100 %, exactly 0 in the lowest 3 %", "Holds the depth"),
        "iA-CV": ("Adds to AMOUNT", "−5…+5 V moves AMOUNT over its whole travel", "0 V, the fader alone decides"),
        "tSEVEN": ("Adds the fourth and the seventh to the scale", "Two positions", "As thrown"),
    },
    149: {
        **{f"s{word}": (f"Width of the catch zone of the {name}", "0…100 % weight, off below 2 %", "Holds the width")
           for word, name in (("ONE", "root"), ("TWO", "second"), ("THREE", "third"), ("FIVE", "fifth"), ("SEVEN", "seventh"))},
        "iPULL": ("Widens ONE at the cost of its neighbours", "0…5 V adds up to four full faders to ONE", "0 V, no extra width"),
        "kHYST": ("Extra distance past a border before the note changes", "0…40 cents", "Holds the distance"),
        "oNEAR": ("Distance from IN to the nearest border", "0…5 V, 1 V per semitone", "5 V while no note is on"),
    },
    150: {
        "sSPLIT": ("Border between the slow melody and the fast movement", "0.5…8 Hz, equal ratios", "Holds the border"),
        "sKEEP": ("How much of the fast movement comes back on the note", "0…100 %", "Holds the amount"),
        "oWARP": ("The fast movement alone", "−5…+5 V, 1 V per semitone", "0 V while IN stands still"),
        "iK-CV": ("Adds to KEEP", "−5…+5 V moves KEEP over its whole travel", "0 V, the fader alone decides"),
        "tSLIDE": ("Lets a long glide through without steps", "Two positions", "As thrown"),
    },
}
PRIORITY = {"kROOT": "secondary", "tMINOR": "setup", "tSEVEN": "setup", "tSLIDE": "setup", "kHYST": "secondary",
            "kFADE": "secondary", "kSCALEA": "secondary", "kSCALEB": "secondary"}
GATES = ("iSWAP", "iMARK", "iCLEAR", "iFREEZE")


def label(control):
    return LABEL.get(control, control[1:])


def load(b, c):
    if c in GATES:
        return "100 kΩ"
    if c[0] == "i":
        return "1 MΩ" if c != "iHEAR" else "1 MΩ, the switched contact brings IN"
    if c in ("oMOVE", "oDIFFER"):
        return "1.5 kΩ source, for inputs of 47 kΩ or more"
    if c[0] == "o":
        return "Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable"
    return {"s": "10 kΩ track on 3.0 V", "b": "10 kΩ track on 3.0 V, centre click", "k": "100 kΩ track on 3.0 V, followed",
            "t": "10 kΩ to 3.2 V"}[c[0]]


def assemble(ident):
    b = Quantizer(ident)
    ids = ident["controls"]
    terms = {**COMMON, **STUDY[b.idx]}
    wipers, digital, second = [], [], None
    if b.gates:
        b.r("tripHi", "10k", "TRACK", "TRIP", 4, "hands")
        b.r("tripLo", "12k1", "TRIP", "GND", 4, "hands")
        b.c("tripCalm", "100n", "TRIP", "GND", 4, "hands")
    for c in ids:
        block, lamp = "hands", None
        action, span, idle = terms[c]
        if c in GATES:
            digital.append(b.gate(c))
        elif c[0] == "i":
            wipers.append((c, b.tip(c, "the signal at IN, after its follower" if c == "iHEAR" else "0 V")))
        elif c[0] == "t":
            digital.append(b.toggle(c))
        elif c[0] == "o":
            block = "send"
            b.plug(c, c not in ("oMOVE", "oDIFFER"))
        else:
            wipers.append((c, b.travel(c)))
            if c[0] == "s":
                lamp = "Red, brighter with travel, dark at the bottom"
        normal = b.plan["local"] and next((x["normal"] for x in b.plan["local"] if x.get("control") == c and "normal" in x), idle)
        b.controls.append(dict(
            id=c, label=label(c), role=ROLES[c[0]], role_alias=None,
            reason=(WHY.get(c) or "The printed word names the scale step, DEG and a number would not") if label(c) != c[1:] else None,
            function=action, priority="live" if c[0] in "sb" else PRIORITY.get(c, "patch"), range=span, normal=normal,
            load=load(b, c), states=STATES.get(c, []), lamp=lamp, centre_zero=c[0] == "b", block=block, instance="unallocated"))
        if c in ("oCOUNT", "oNEAR", "oWARP"):
            second = c[1:]

    # Engine side: which converter reads what
    b.supply_tracks()
    b.pitch_out(second)
    b.read("TRACK", "TRACK")
    banks = []
    for c, net in wipers:
        n = c[1:].replace("-", "")
        if c == "iIN":
            b.pitch_in() if b.sar else b.read(n, net, "half")
        elif c in ("iHEAR", "iPULL"):
            b.read(n, net, "half")
        elif c[0] == "i":
            b.read(n, net, "signed")
        elif c[0] == "b":
            banks.append((n, net))
        else:
            b.read(n, net)
    for i in range(0, len(banks), 4):
        name = "BEND" + str(1 + i // 4)
        for n, net in banks[i:i + 4]:
            b.select(net, n + "go", name + "w")
        b.amp(name, name + "w")
        b.read(name, name)
    b.level("MOVE")
    outs = ["MOVEv"]
    if "oDIFFER" in ids:
        b.level("DIFFER")
        outs.append("DIFFERv")
    if b.idx == 147:
        for source, node, name, idle in (("OUTr", "NOTEx", "NOTEgo", "3V2"), ("INb", "PASSx", "PASSgo", "GND")):
            b.r(name + "arm", "1k", source, node, 6)
            b.select(node, name, "OUTv", idle)
    outs.append("OUTv")
    if second:
        outs.append(second + "v")
    if b.idx != 147:
        rename(b)
    if digital:
        b.cross("brain", "hands", "3.2 V for contacts", ["3V2", "GND"])
        b.cross("hands", "brain", "contacts and gates", digital)
    b.cross("hands", "path", "voltages of the hand and the patch", [net for _, net in wipers])
    b.cross("path", "send", "outputs", outs)
    b.edge("path", "brain", "converter pins and serial data", "0…3.0 V and SPI")
    b.edge("brain", "path", "serial data and switch lines", "SPI and 3.2 V")
    for i, net in enumerate(b.adc):
        b.pins["A" + net] = 40 + i
    assert len(b.adc) <= 8, b.adc
    for i, net in enumerate(digital):
        b.pins[net] = 12 + i
    for i, net in enumerate(b.selects):
        b.pins[net] = 20 + i
    finish(b, ids)
    b.plan["extras"].append(dict(id="cables", category="lead", description="Mono patch cables when every jack is used",
                                 qty=sum(c[0] in "io" for c in ids), controls=[]))
    b.pack()
    return b


def rename(b):
    """Without the P147 switch the note stage feeds the output driver directly."""
    for x in b.plan["local"]:
        x["need"]["terminals"] = x["need"]["terminals"].replace("OUTr", "OUTv")
        x["need"]["role"] = x["need"]["role"].replace("OUTr", "OUTv")
        x["reason"] = x["reason"].replace("OUTr", "OUTv")
        x["test"] = x["test"].replace("OUTr", "OUTv")
    for jobs in b.jobs.values():
        jobs[:] = [j.replace("OUTr", "OUTv") for j in jobs]
