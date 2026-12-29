"""Performance studies in millimetres. Keep cable exits outside moving hands."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def paths(c):
    """Influence on each jack, through the corresponding C28 conversion or contact path."""
    n = int(c["key"][1:4])
    ids = [p["id"] for p in c["controls"]]
    branches = {
        "oRAW": "kMETAL iMETALCV sSPREAD",
        "oTAIL": "iTRIG iACC iCHOKE kRATE sBELL kDEC kDAMP",
        "oENV": ("iCH iOH iACC kCHD kOHD kRATE iRATECV sSTART" if n == 137 else
                 "iKICK iSC iCV tKEY tEXT kREL iRELCV"),
        "oSEND": "iKICK iCLK tORDER kDIV kFB kROOM kLOW",
        "oWET": "iKICK iCLK iSC iCV tKEY tEXT tORDER kDIV kFB kROOM kLOW kDUCK kREL kDRIVE",
    }
    signal = []
    for out in (x for x in ids if x.startswith("o")):
        sources = branches[out].split() if out in branches else [x for x in ids if x[0] != "o"]
        for x in sources:
            # Contact events enter clock directly. Analog scans pass through path first.
            if x[0] == "t" or x in ("iCH", "iOH", "iCHOKE", "iTRIG", "iCLK"):
                route = ["clock", "path"]
            elif x == "iRET":
                route = ["kTRIM", "path"]
            elif n == 140 and x in ("sMIX", "kCOMP", "kTRIM"):
                route = ["path"]
            else:
                route = ["path", "clock", "path"]
            signal.append([x, *route, out])
            if n == 140 and x == "iKICK" and out == "oOUT":
                signal.append([x, "path", out])  # independent analog dry feed
    pairs = {
        136: ["kMETAL sSPREAD", "kCHD kOHD", "sSPREAD kCUT"],
        137: ["kRATE sSTART", "kCHD kOHD", "sSTART kOHD"],
        138: ["sBELL kDAMP", "sBELL kDEC"],
    }.get(n, ["kDUCK sMIX", "kDUCK kREL", "kDIV kFB", "tKEY tEXT"])
    for extra in ("kSOFT kOHD", "kEND sSTART", "tREV kRATE", "kDRIVE kFB",
                  "kSEND sMIX", "kTRIM kDUCK"):
        if extra.split()[0] in ids:
            pairs.append(extra)
    return signal, [p.split() for p in pairs]


def plan(c, play):
    n, v = c["key"].split("-")
    a, b = v == "A", v == "B"
    hp = {
        "P136": (8, 13 if a else 11),
        "P137": (8, 13 if a else 11),
        "P138": (8 if a or b else 6, 11 if a else 10),
        "P139": (12, 15),
        "P140": (12, 15),
    }[n][play]
    w = widths.WIDTHS[hp]
    points, offsets = [], []

    def put(ref, x, y, group):
        points.append(dict(control=ref, x=round(x, 3), y=round(y, 3), rotation=0, group=group))

    def patch(names, bottom):
        for j, ref in enumerate(names):
            u = j / (len(names)-1)
            if bottom:
                y = 108 if hp != 6 or j == 1 else 104
                inset = 5.2 if hp == 6 else 5.4
                put(ref, inset + u*(w-2*inset), y, "Patch rail")
            else:
                put(ref, 5.45, 36 if ref == "iOH" else 19 + 90*u, "Cable column")
                if j:
                    offsets.append(dict(control=ref, dx=3 + len(ref[1:])*.8, dy=-6.55))

    if n in ("P136", "P137"):
        metal = n == "P136"
        pitch, stroke, colour, last, cv, tap = (
            ("kMETAL", "sSPREAD", "kCUT", "kSOFT", "iMETALCV", "oRAW") if metal else
            ("kRATE", "sSTART", "kTONE", "kEND", "iRATECV", "oENV"))
        patch(["iCH", "iOH", "iACC"] + ([cv, tap] if a else ["iCHOKE"] if b else []) + ["oOUT"], play)
        if play:
            # Spread between pitch and filter, or trim the read head left of both decays.
            put(stroke, w/2 if metal else 7, 43 if metal else 53, "Carrier" if metal else "Read head")
            left, right = (10, w-10) if metal else (w/2-1, w-10)
            put(pitch, left, 21 if metal else 24, "Pitch")
            put(colour, right, 26 if metal else 20, "Band")
            put("kCHD", left, 75 if metal else 70, "Articulation")
            put("kOHD", right, 75 if metal else 70, "Articulation")
            if b:
                put(last, w/2 if metal else left, 82 if metal else 47, "Termination")
        else:
            put(stroke, 16.25, (39 if a else 41) if metal else (92 if a else 54 if b else 76), "Carrier" if metal else "Read head")
            order = [pitch, colour, "kCHD", "kOHD"] if metal else ["kCHD", "kOHD", pitch, colour]
            if b:
                order.insert(4 if metal else 3, last)
            for i, ref in enumerate(order):
                put(ref, 31, (19, 39, 60, 81, 101)[i] if b else (20, 43, 73, 96)[i],
                    "Articulation" if ref in ("kCHD", "kOHD", "kSOFT") else "Source")
    elif n == "P138":
        patch(["iTRIG", "iACC"] + (["iCHOKE", "oTAIL"] if a else ["iRATECV"] if b else []) + ["oOUT"],
              play or not (a or b))
        if play:
            put("sBELL", w-8, 51, "Strike colour")
            put("kRATE", 12, 20, "Read head")
            put("kDEC", 11, 75, "Tail")
            put("kDAMP", 24, 49, "Tail")
            if b:
                put("tREV", 33, 19, "Read head")
        else:
            x = 31 if a or b else 20.9
            put("sBELL", 16.25 if a or b else 6, 33.5 if a else 38 if b else 50, "Strike colour")
            put("kRATE", x, 19, "Read head")
            put("kDEC", x, 69 if b else 49, "Tail")
            put("kDAMP", x, 94 if b else 78, "Tail")
            if b:
                put("tREV", x, 43, "Read head")
    else:
        grid = n == "P139"
        more = (["iTEXT"] if b else []) if grid else (["oSEND", "iRET"] if b else [])
        keys = ["iSC", "iCV"] + (["iRELCV", "oENV"] if a and not grid else [])
        patch(["iKICK", "iCLK"] + more + keys + (["oWET"] if a and grid else []) + ["oOUT"], play)
        extra = ("kDRIVE" if a else "kSEND") if grid else "kTRIM"
        if play:
            # Read order across the top. Climb the fader from the selector pair toward depth.
            put("kDIV", 10, 18, "Delay")
            put("kFB", 30, 19, "Delay")
            put("tORDER", 46, 20, "Routing")
            put("kROOM", w-10, 21, "Space")
            put("kLOW", 11, 46 if grid else 43, "Return")
            if b or (a and grid):
                put(extra, 29 if a else 30, 42, "Interstage" if a else "Texture" if grid else "Insert")
            put("tKEY", 10, 81, "Detector")
            put("tEXT", 23, 81, "Detector")
            put("kDUCK", w-27, 66 if grid else 64, "Reduction")
            put("kREL", w-27, 44 if grid else 42, "Reduction")
            put("sMIX", w-8, 61 if grid else 63, "Balance")
            put("kCOMP", w-29, 86, "Master")
        else:
            put("kDIV", 21, 19, "Delay")
            put("kFB", 40, 19, "Delay")
            put("tORDER", 54, 26, "Routing")
            put("kROOM", 40, 39, "Space")
            if a and grid:
                put("kDRIVE", 21, 39, "Interstage")
                put("kLOW", 22, 82, "Return")
            else:
                put("kLOW", 21, 39, "Return")
            put("kREL", 21, 61 if grid else 63, "Reduction")
            put("kDUCK", 40, 61 if grid else 63, "Reduction")
            put("sMIX", 54.9, 65 if grid else 68, "Balance")
            if b:
                put(extra, 23, 82, "Texture" if grid else "Insert")
            put("tKEY", 20, 102, "Detector")
            put("tEXT", 32, 102, "Detector")
            put("kCOMP", 50, 101 if grid else 103, "Master")
    signal, pairs = paths(c)
    return hp, points, dict(signal=signal, pairs=pairs, offsets=offsets, faders=adapter.tracks(points))
