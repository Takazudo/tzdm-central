"""Hand positions in mm from the upper left. Keep the panel tools as sole renderer."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
ladder = import_module("prototype.panel-tools.evidence").ladder
render = import_module("prototype.panel-tools.render").render

# Each bank has a different listening order. Paired controls have a span witness.
BANKS = {
    51: ("RISE HAND TAIL", "SHAPE DEPTH", "GATE MOVE", "HIT BOW BOTH", "sHAND bDEPTH"),
    52: ("STEP LEAK CAP", "KNEE", "TRIG CLEAR", "ENV LIMIT", "sCAP kKNEE"),
    53: ("RISE BASE EXTRA", "LIMIT", "GATE RESET", "ENV AGE", "sEXTRA kLIMIT"),
    54: ("RISE DIP RETURN REST TAIL", "FALL AMT", "GATE BEND", "ENV LOW", "sDIP sRETURN"),
    55: ("UP TOP DOWN FLOOR", "SPEED AMT", "RESET PACE", "WAVE FLAT", "sTOP sFLOOR"),
}
# Hands feed the timing logic or analogue path, with a separate sending buffer.
PATHS = {
    51: ["iGATE time path oBOTH", "sRISE path oBOTH", "sTAIL path oBOTH",
         "kSHAPE path oHIT", "iMOVE bDEPTH path oBOW", "sHAND path oHIT", "sHAND path oBOW"],
    52: ["iTRIG time path oENV", "iCLEAR time path oENV", "sSTEP path oENV",
         "sLEAK path oENV", "sCAP path oLIMIT", "kKNEE path oENV"],
    53: ["iGATE time path oAGE", "iRESET time path oAGE", "sRISE path oENV",
         "sBASE path oENV", "sEXTRA path oENV", "kLIMIT path oENV"],
    54: ["iGATE time path oENV", "iBEND bAMT path oENV", "sRISE path oENV",
         "kFALL path oLOW", "sDIP path oLOW", "sRETURN path oENV", "sREST path oENV", "sTAIL path oENV"],
    55: ["iRESET time path oWAVE", "sUP path oWAVE", "sTOP path oFLAT", "sDOWN path oWAVE",
         "sFLOOR path oFLAT", "kSPEED path oFLAT", "bAMT path oFLAT"],
}
CHANGES = {
    "P051-A": ["iTAKE time path oBOW"], "P051-B": ["sGAP path oBOW"],
    "P052-A": ["iSUB time path oENV"], "P052-B": ["kMARK path oHIGH", "sCAP path oHIGH"],
    "P053-A": ["tINVERT time path oENV"], "P053-B": ["tLAST time path oENV"],
    "P054-A": ["tREPEAT time path oENV"], "P054-B": ["tWAIT time path oLOW", "iLIFT time path oENV"],
    "P055-A": ["iNEXT time path oFLAT"],
    "P055-B": ["iHI bAMT path oFLAT", "iLO bAMT path oFLAT"],
}
# Width, track axes, knob axes, optional lever. Offset the paired rests as two phrases.
COMPACT = {
    51: (7, [5.8, 17.5, 29.2], [9.3, 25.9], None),
    52: (7, [5.9, 17.1, 29], [25], None),
    53: (7, [5.8, 17.8, 29.1], [25], 8),
    54: (12, [6, 17.4, 30.2, 43, 54.5], [16, 44], 30),
    55: (9, [5.65, 16.8, 28.5, 39.65], [12, 33], None),
    "P051-A": (8, [6.7, 20, 33.6], [10, 30], None),
    "P051-B": (9, [5.7, 16.9, 28.4, 39.6], [11, 34], None),
    "P052-A": (7, [5.8, 17.3, 29.2], [25.9], None),
    "P052-B": (7, [5.8, 17.3, 29.2], [25.9, 9.3], None),
}
PLAY = {
    51: (13, [27, 43, 59], [33, 56], None),
    52: (13, [26, 40, 59], [56], None),
    53: (13, [26, 44, 59], [56], 29),
    54: (20, [27, 43, 64, 80, 95], [36, 91], 63),
    55: (17, [27, 43, 63, 79], [41, 75], None),
    "P051-B": (17, [27, 43, 62, 79], [36, 68], None),
    "P052-B": (14, [26, 41, 64], [60, 34], None),
}


def arrange(key, play):
    n = int(key[1:4])
    tracks, knobs, inputs, outputs, pair = [s.split() for s in BANKS[n]]
    hp, xs, pots, lever = (PLAY if play else COMPACT).get(key, (PLAY if play else COMPACT)[n])
    paths = PATHS[n] + CHANGES.get(key, [])
    pairs = [pair]
    if key == "P051-A":
        inputs.insert(1, "TAKE")
    if key == "P051-B":
        tracks.insert(2, "GAP")
        pairs.append(["sHAND", "sGAP"])
    if key == "P052-A":
        inputs.insert(1, "SUB")
    if key == "P052-B":
        knobs.append("MARK")
        outputs.insert(0, "HIGH")
        pairs.append(["kMARK", "kKNEE"])
    if key == "P054-B":
        inputs.insert(1, "LIFT")
    if key == "P055-A":
        inputs.insert(1, "NEXT")
    if key == "P055-B":
        inputs = ["RESET", "HI", "LO"]
    elif n == 55:
        paths.append("iPACE bAMT path oFLAT")
    switch = {"P053-A": "INVERT", "P053-B": "LAST", "P054-A": "REPEAT", "P054-B": "WAIT"}.get(key)
    points = []

    def put(cid, x, y, group, half_turn=False):
        points.append(dict(control=cid, x=round(x, 3), y=y, group=group, rotation=180 if half_turn else 0))

    for j, (name, x) in enumerate(zip(tracks, xs, strict=True)):
        group = ("Rest" if name in ("TOP", "FLOOR") else "Ramp") if n == 55 else {
            51: "Transfer" if name in ("HAND", "GAP") else "Envelope",
            52: "Ceiling" if name == "CAP" else "Charge",
            53: "Attack" if name == "RISE" else "Release",
            54: "Breath" if name in ("DIP", "RETURN", "REST") else "Edges",
        }[n]
        y = 34
        if group == "Rest":
            y += 8 if play else 4
        if play and (name in ("HAND", "DIP", "RETURN", "CAP") or (n == 53 and name == "RISE")):
            y += 5
        put("s"+name, x, y, group, not play and j % 2 == 1)
    for name, x in zip(knobs, pots, strict=True):
        signed = name in ("DEPTH", "AMT")
        y = 76 if play else 69
        if hp == 7 and len(pots) == 2:
            y = 64 if x < 15 else 73
        put(("b" if signed else "k")+name, x, y,
            "Signed CV" if signed else "Response")
    if switch:
        put("t"+switch, lever, 75 if play else 69, "Mode")

    width = widths.WIDTHS[hp]
    if play:
        # Stagger the two top sockets. Their hanging leads miss every lower legend.
        put("i"+inputs.pop(0), 6.5, 23, "Timing")
        put("i"+inputs.pop(0), 15, 47, "Cue or modulation")
        bottom = ["i"+x for x in inputs] + ["o"+x for x in outputs]
        for j, cid in enumerate(bottom):
            group = "Timing" if cid == "iCLEAR" else ("Readout" if cid[0] == "o" else "Modulation")
            put(cid, 26+j*(width-34)/(len(bottom)-1), 106, group)
    else:
        # Two interleaved rows, black row above red. Use the gaps for the hanging leads.
        count = len(inputs)+len(outputs)
        slots = [5.3+i*(width-10.6)/(count-1) for i in range(count)]
        black = slots[1::2] if len(inputs) < len(outputs) else slots[::2]
        red = [x for x in slots if x not in black]
        for name, x in zip(inputs, black, strict=True):
            put("i"+name, x, 91, "Timing" if name in ("GATE","TRIG","RESET","CLEAR") else "Cue or modulation")
        for name, x in zip(outputs, red, strict=True):
            put("o"+name, x, 109, "Readout")
    return hp, points, dict(signal=[p.split() for p in paths], pairs=pairs, offsets=[], faders=adapter.tracks(points))
