"""Gesture groups and coordinates from top left, in mm."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder

# Paths are examples of causal influence, never an electrical connection
# between wipers. Keep the endpoint detectors upstream of the output effects.
def intent(n, a, b):
    if n == 56:
        routes = ["iSPEED path oX", "iSYNC time path oY", "sRATE path oY",
                  "sWIDTH path oX", "sHEIGHT path oY", "bLEAN path oY", "kROUND path oX"]
        if a:
            routes += ["iREV time path oX", "iREV time path oY"]
        if b:
            routes += ["sWIDTH path oDIAG", "sHEIGHT path oDIAG"]
        pairs = ["sWIDTH sHEIGHT"]
    elif n == 57:
        routes = ["iTRIG time path oVEL", "sKICK path oVEL", "sRATE path oPOS",
                  "sDAMP path oVEL", "kDRAG path oVEL", "iPUSH bFORCE path oPOS"]
        if a:
            routes += ["iBRAKE time path oPOS", "iBRAKE time path oVEL"]
        if b:
            routes += ["sWALL path time oHIT", "sKICK path time oHIT"]
        pairs = ["sDAMP bFORCE"] + (["sWALL sKICK"] if b else [])
    elif n == 58:
        routes = ["iPLAY time path oA", "iRESET time path oB", "sRATEA path oA",
                  "sRATEB path oB", "sRATEA path time oPASS", "sRATEB path time oPASS",
                  "sOVER path time path oA", "sOVER path time path oB", "kROUND path oB"]
        if a:
            routes += ["tLEAD time path oB"]
        if b:
            routes += ["iOPPOSE time path oB"]
        pairs = ["sRATEA sRATEB", "sOVER kROUND"]
    elif n == 59:
        routes = ["iGATE time path oVIB", "iTIME path time path oRAMP",
                  "sWAIT path time path oRAMP", "sFAST path oVIB", "sSLOW path oVIB",
                  "kDEPTH path oVIB", "bSKEW path oVIB"]
        if a:
            routes += ["tOFF time path oVIB", "sTAIL path time path oVIB"]
        if b:
            routes += ["sRATE path oVIB", "sSPAN path oRAMP", "sSPAN path oVIB"]
        else:
            routes += ["sOPEN path oRAMP", "sOPEN path oVIB"]
        pairs = ["sFAST sSLOW"] + (["sWAIT sSPAN", "sRATE sSPAN"] if b else ["sWAIT sOPEN"])
        if a:
            pairs += ["sOPEN sTAIL"]
    else:
        routes = ["iHOME time path oPOS", "iMOVE path oPOS", "bDRIVE path oPOS",
                  "kBRAKE path time path oPOS", "sSPEED path time oEND",
                  "sKNEE path oSHAPE", "sPEAK path oSHAPE"]
        if a:
            routes += ["kBACK path oSHAPE", "bDRIVE path time path oSHAPE"]
        if b:
            routes += ["tTURN time path oPOS"]
        pairs = ["bDRIVE kBRAKE"] + (["sKNEE kBACK"] if a else [])
    return [r.split() for r in routes], [p.split() for p in pairs]


def initial_bank(key, play):
    model, version = key.split("-")
    n = int(model[1:])
    a, b = version == "A", version == "B"
    hp = {56: (8, 13), 57: (9 if b else 8, 17 if b else 14),
          58: (8, 14), 59: (12 if a or b else 9, 19 if a or b else 17),
          60: (10 if a else 9 if b else 8, 16 if a or b else 14)}[n][play]
    w = widths.WIDTHS[hp]
    points, offsets = [], []
    paths, pairs = intent(n, a, b)
    tracks = 0

    def put(ref, x, y, group, dx=0, dy=-6.55):
        nonlocal tracks
        slide = ref.startswith("s")
        points.append(dict(control=ref, x=round(x, 3), y=y, group=group,
                           rotation=180 if slide and tracks % 2 else 0))
        tracks += slide
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=dy))

    def bank(group, names, xs, y):
        for name, x in zip(names.split(), xs, strict=True):
            put("s"+name, x, y, group)

    def ports(inputs, outputs):
        ins, outs = inputs.split(), outputs.split()
        if play:
            step = {4: 25, 5: 21, 6: 17.5}[len(ins)+len(outs)]
            for j, ref in enumerate(ins+outs):
                put(ref, 6.5, 19+j*step+(3 if j >= len(ins) else 0),
                    "Sources" if ref in ins else "Sends", 0 if j == 0 else 9, -5.9)
        else:
            # Interleave the sockets so upper leads pass between lower names.
            xs = [6, w/2, w-6]
            inner = [(xs[0]+xs[1])/2, (xs[1]+xs[2])/2]
            upper, lower = (inner, xs) if len(outs) == 3 else (xs, inner)
            if len(ins) == len(outs) == 2:
                upper = [xs[0], xs[2]]
            if len(ins) == len(outs) == 3:
                upper, lower = [5.6, 17.2, 28.8], [11.4, 23, 34.6]
            for ref, x in zip(ins, upper, strict=True):
                put(ref, x, 92, "Sources")
            for ref, x in zip(outs, lower, strict=True):
                put(ref, x, 110, "Sends")

    if n == 56:
        ports("iSPEED iSYNC"+(" iREV" if a else ""), "oX oY"+(" oDIAG" if b else ""))
        bank("Clock", "RATE", [26 if play else 6.5], 56 if play else 34)
        bank("Radii", "WIDTH HEIGHT", [43, 58] if play else [21, 33.8], 36 if play else 37)
        put("kROUND", 31 if play else 10, 96 if play else 71, "Curvature")
        put("bLEAN", 54 if play else 30, 78 if play else 71, "Shear")
    elif n == 57:
        ports("iTRIG iPUSH"+(" iBRAKE" if a else ""), "oPOS oVEL"+(" oHIT" if b else ""))
        bank("Impulse", "KICK", [26 if play else (5.8 if b else 6.4)], 38 if play else 34)
        if play and b:
            bank("Stop", "WALL", [41], 38)
        bank("Return", "RATE DAMP", [w-24, w-8] if play else [17, 28.2] if b else [21, 33.8], 44 if play else 36)
        if b and not play:
            bank("Stop", "WALL", [39.4], 34)
        put("kDRAG", 28 if play else 10, 85 if play else 71, "Fast loss")
        put("bFORCE", w-12 if play else w-10, 96 if play else 71, "Push polarity")
    elif n == 58:
        ports("iRESET iPLAY"+(" iOPPOSE" if b else ""), "oA oB oPASS")
        bank("Rates", "RATEA RATEB", [26, 42] if play else [6.6, 19.1], 37)
        bank("Transfer", "OVER", [62 if play else w-6.4], 63 if play else 33)
        put("kROUND", 39 if play else 29, 91 if play else 71, "Corners")
        if a:
            put("tLEAD", 26 if play else 10, 76 if play else 71, "Reset owner")
    elif n == 59:
        ports("iGATE iTIME", "oVIB oRAMP")
        bank("Endpoints", "FAST SLOW", [26, 41] if play else [5.8, 17.1], 36 if play else 33)
        bank("Onset", "WAIT RATE SPAN" if b else "WAIT OPEN",
             ([56, 72, 88] if b else [60, 76]) if play else ([31, 42.7, 54.4] if b else [31, 42.7] if a else [28.4, 39.7]),
             60 if play else 38)
        if a:
            bank("Decay", "TAIL", [89 if play else 54.4], 36 if play else 33)
            put("tOFF", 89 if play else 52, 93 if play else 71, "Start edge")
        put("bSKEW", 29 if play else 10, 83 if play else 71, "Slope")
        put("kDEPTH", 56 if play else 32, 103 if play else 72, "Span")
    else:
        ports("iHOME iMOVE", "oSHAPE oPOS oEND")
        put("kBRAKE", 29 if play else 9.6, 28 if play else 68, "Stationary band")
        put("bDRIVE", 52 if play else w-9.6, 28 if play else 68, "Demand")
        bank("Travel", "SPEED", [26 if play else 6.5], 77 if play else 34)
        bank("Shoulder", "KNEE PEAK", [45, 62] if play else [w-19, w-6.5], 77 if play else 35)
        if a:
            put("kBACK", 71 if play else w/2, 44 if play else 77.7, "Return")
        if b:
            put("tTURN", 70 if play else w/2, 28 if play else 76, "Reflection")
    return hp, points, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(points))


# These are new Compact trials. The earlier relative contractions stay
# reproducible via initial_bank, including failed trials at the same HP.
REVISED = {"P058-Core", "P058-A", "P058-B", "P060-A", "P060-B"}


def panel(key, play):
    hp, points, study = initial_bank(key, play)
    if play or key not in REVISED:
        return hp, points, study

    if key.startswith("P058"):
        # The first contraction left the rate grips overlapping. Keep the
        # common stop, move only RATEB and retain the step to OVER.
        for p in points:
            x = round(p["x"] * widths.WIDTHS[7] / widths.WIDTHS[8], 4)
            p["x"] = round(x + 0.35, 4) if p["control"] == "sRATEB" else x
        if key == "P058-B":
            sockets = {"iRESET": 5.08, "iPLAY": 15.20, "iOPPOSE": 25.32,
                       "oA": 9.80, "oB": 19.93, "oPASS": 30.08}
            for p in points:
                if p["control"] in sockets:
                    p["x"] = sockets[p["control"]]
            study["offsets"] = [dict(control="oPASS", dx=0.85, dy=-6.55)]
    else:
        # Keep both outer grips off the seams. Drop the third control into
        # the middle and lower the upper sockets to clear its body and hand.
        a = key == "P060-A"
        w = widths.WIDTHS[hp - 1]
        home = 13.50 if a else 13.00
        changes = {"iHOME": (home, 95), "iMOVE": (w-home, 95),
                   "oPOS": (w/2, 110), "oEND": (w-6, 110),
                   "kBRAKE": (9.2, 68), "bDRIVE": (w-9.2, 68),
                   "kBACK": (w/2, 80.4), "tTURN": (w/2, 79.5),
                   "sKNEE": (w-19, 35), "sPEAK": (w-6.5, 35)}
        for p in points:
            if p["control"] in changes:
                x, p["y"] = changes[p["control"]]
                p["x"] = round(x, 2)
    return hp - 1, points, study
