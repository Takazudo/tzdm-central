"""Independent physical arrangements. Stable IDs also key the functional paths."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
ladder = import_module("prototype.panel-tools.evidence").ladder
render = import_module("prototype.panel-tools.render").render

# Left to right in the lower rows. In Play the last entry reads top to bottom.
PORTS = {
    96: ("iPIEZO oGATE", "oHIT oRUB", "iPIEZO oHIT oRUB oGATE"),
    97: ("iIN iRET iMOVE", "oPED oMAIN oCUE", "iIN oPED iRET iMOVE oMAIN oCUE"),
    98: ("iA iB", "oNULL oMATCH", "iA iB oNULL oMATCH"),
    99: ("iTHRU iPROBE", "oSEND oSEEN oMON", "iTHRU oSEND iPROBE oMON oSEEN"),
    100: ("iSTART iBACK", "oEARLY oGOOD oLATE oMISS", "iSTART iBACK oEARLY oGOOD oLATE oMISS"),
}
# Row, socket position, new jack and index in the side column.
ADDITION = {
    "P096-A": (1, 0, "oBODY", 1), "P096-B": (1, 0, "iMUTE", 1),
    "P097-B": (1, 1, "iCLEAN", 4), "P098-B": (1, 1, "oPEAK", 3),
    "P099-A": (0, 1, "iEXT", 0), "P100-A": (0, 2, "oCV", 6),
    "P100-B": (0, 2, "iCLEAR", 2),
}


def paths(n, v):
    a, b = v == "A", v == "B"
    if n == 96:
        drive = "iPIEZO tPAD sGAIN kSPLIT "
        lines = [drive+"sKNOCK oHIT", drive+"sSCRAPE oRUB", drive+"path time oGATE",
                 "kGUARD path time oGATE"]
        if a:
            lines.append("iPIEZO oBODY")
        if b:
            lines.append("iMUTE time oGATE")
        pairs = ["sGAIN tPAD", "sKNOCK sSCRAPE"]
    elif n == 97:
        lines = ["iIN sSEND oPED", "iIN path oMAIN", ("iCLEAN" if b else "iIN")+" path oCUE"]
        for source in ["iRET kHPF sBACK tPHASE", "sTHROW", "iMOVE"]:
            lines.extend(source+" path "+bus for bus in ["oMAIN", "oCUE"])
        if b:
            lines.append("iIN path oCUE")  # unpatched comparison
        if a:
            lines += ["tTAIL time hands oPED", "tTAIL time path oMAIN", "tTAIL time path oCUE"]
        pairs = ["sSEND sBACK", "sBACK sTHROW"] + (["tTAIL sTHROW"] if a else [])
    elif n == 98:
        test = "iB kPHASE" if a else "iB"
        lines = ["iA path sREF oMATCH"]
        for source in ["iA", test+" kLEVEL tFLIP", test+" bFINE tFLIP"]:
            lines.append(source+" path sRESID oNULL")
            if b:
                lines.append(source+" path oPEAK")
        pairs = ["kLEVEL tFLIP", "bFINE sRESID"] + (["bFINE kPHASE"] if a else [])
    elif n == 99:
        lines = ["kFREQ sLEVEL path oSEND", "iTHRU path oSEND", "iPROBE sLISTEN path oMON",
                 "iPROBE path oSEEN"]
        for source in ["sSPACE", "kGATE", "tBURST"]:
            lines.append(source+" time path oSEND")
            if b:
                lines.append(source+" time path oMON")
        if b:
            lines.append("tSILENT time path oMON")
        if a:
            lines.append("iEXT sLEVEL path oSEND")
        pairs = ["iPROBE sLISTEN", "sSPACE sLISTEN"] + (["tSILENT sLISTEN"] if b else [])
    else:
        lines = []
        for event, criteria in [("oEARLY", "sOPEN"), ("oGOOD", "sOPEN sCLOSE"),
                                ("oLATE", "sCLOSE sWAIT"), ("oMISS", "sWAIT")]:
            for source in ("iSTART iBACK kTHR "+criteria+(" iCLEAR" if b else "")).split():
                lines.append(source+" path "+event)
        if a:
            lines.extend(x+" path oCV" for x in ("tHOLD", "iSTART", "iBACK"))
        pairs = ["sOPEN sCLOSE", "sCLOSE sWAIT"] + (["tHOLD sCLOSE"] if a else [])
    return [p.split() for p in lines], [p.split() for p in pairs]


def panel(key, play):
    model, v = key.split("-")
    n = int(model[1:])
    a, b = v == "A", v == "B"
    hp = (11 if play else 8)
    if n == 100 or (n == 97 and b) or (n == 99 and b):
        hp += 1
    points, offsets = [], []

    def place(group, ref, x, y, reverse=False):
        points.append(dict(group=group, control=ref, x=round(x, 3), y=y, rotation=180 if reverse else 0))

    rows = [r.split() for r in PORTS[n]]
    if key in ADDITION:
        row, i, ref, j = ADDITION[key]
        rows[row].insert(i, ref)
        rows[2].insert(j, ref)
    if play:
        stack = rows[2]
        pitch = min(19, 92/(len(stack)-1))
        for j, ref in enumerate(stack):
            place("Side patch", ref, 5.8, round(64+(j-(len(stack)-1)/2)*pitch, 2))
            offsets.append(dict(control=ref, dx=9.8, dy=-2))
    else:
        # Upper cables fall in the spaces between names in the row below.
        for row, sockets in enumerate(rows[:2]):
            if len(rows[1]) == 4:
                if n == 97:
                    xs = [10.6, 23.9, 35.6] if row == 0 else [5.2, 17.25, 29.8, 40.1]
                    if row == 1:
                        offsets.append(dict(control="oCUE", dx=.65, dy=-6.55))
                else:
                    xs = [11.9, 24.4, 35.25] if row == 0 else [5.2, 18.15, 29.85, 40.1]
                    if row == 1:
                        offsets.append(dict(control="oMISS", dx=.8, dy=-6.55))
                if len(sockets) == 2:
                    xs = xs[::2]
            elif len(rows[1]) == 2:
                xs = [8, 25] if row == 0 else [15, 32]
            elif len(rows[0]) == 3:
                xs = [5.3, 17, 28.7] if row == 0 else [11.2, 22.9, 34.9]
            else:
                xs = [13, 27.3] if row == 0 else [5.8, 20.15, 34.5]
            for ref, x in zip(sockets, xs, strict=True):
                place("Upper sockets" if not row else "Lower sockets", ref, x, 96 if not row else 111)

    if n == 96:
        place("Pickup", "sGAIN", 22 if play else 6, 43 if play else 33)
        place("Pickup", "tPAD", 22 if play else 6, 78 if play else 64)
        place("Impact", "sKNOCK", 36 if play else 19, 34, True)
        place("Friction", "sSCRAPE", 49 if play else 33, 34)
        place("Crossover", "kSPLIT", 28 if play else 17, 102 if play else 76)
        place("Impact", "kGUARD", 45 if play else 31, 76 if play else 64)
    elif n == 97:
        place("Calibration", "sSEND", 22 if play else 6, 36 if play else 33)
        place("Calibration", "sBACK", 34 if play else 18, 33, True)
        place("Exchange", "sTHROW", 49 if play else 34, 68 if play else 33)
        # CLEAN adds a seventh socket in B. Align PHASE under HPF to clear MAIN.
        phase_x = 28 if b else 23
        place("Return", "tPHASE", phase_x if play else 5, 92 if play else 69)
        place("Return", "kHPF", 28 if play else 19, 68)
        if a:
            place("Exchange", "tTAIL", 45 if play else 34, 106 if play else 69)
    elif n == 98:
        place("Monitor", "sRESID", 35 if play else 6, 34)
        place("Monitor", "sREF", 49 if play else 19, 34, True)
        place("Polarity", "tFLIP", 22 if play else 33, 32)
        place("Match", "kLEVEL", 27 if play else 10, 72 if play else 64)
        place("Match", "bFINE", 45.5 if play else 30, 75 if play else 64)
        if a:
            place("Time trim", "kPHASE", 28 if play else 20, 99 if play else 79.4)
    elif n == 99:
        place("Injection", "sLEVEL", 22 if play else 6, 34)
        place("Clock", "sSPACE", 35 if play else 20, 34, True)
        place("Monitor", "sLISTEN", 49 if play else 34, 68 if play else 34)
        place("Injection", "kFREQ", 26 if play else 10, 69 if play else 64)
        place("Clock", "kGATE", 26 if play else 24, 95 if play else 76)
        place("Clock", "tBURST", 38 if play else 35.7, 80 if play else 65)
        if b:
            place("Monitor", "tSILENT", 51 if play else 40, 106 if play else 81)
    else:
        place("Window", "sOPEN", 22 if play else 6, 34)
        place("Window", "sCLOSE", 35 if play else 18, 34, True)
        place("Deadline", "sWAIT", 54 if play else 38, 69 if play else 46)
        place("Input trip", "kTHR", 28 if play else 10, 80 if play else 69)
        if a:
            place("Capture", "tHOLD", 48 if play else 25, 106 if play else 69)
    lines, pairs = paths(n, v)
    return hp, points, dict(signal=lines, pairs=pairs, offsets=offsets, faders=adapter.tracks(points))
