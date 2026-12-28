"""Panel coordinates in mm. The paths are contour guides through C19's directed blocks."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

ROUTES = {
    91: ("iIN path oA", "iIN path oB", "sTIME1 path oA", "sTIME2 path oB",
         "iXCV sPASS path oB", "sRETURN path oA", "tKILL time path oB",
         "iIN path kDAMP kWET oMIX", "iIN kWET oMIX"),
    92: ("iIN kHPF sHIT path oDRIVE", "iFIRE time path oDRIVE",
         "kOPEN path time path oDRIVE", "iPICK sWASH sBRAKE path oWET",
         "sBRAKE path oMIX", "iIN path oMIX", "tTHRU time path oMIX"),
    93: ("iIN path clock path oLOOP", "iIN sBLEND path oMIX", "tHOLD clock path oLOOP",
         "iGRAB clock path oLOOP", "iPOS sHEAD path clock path oLOOP",
         "sSPAN kFADE path clock path oLOOP", "kSPEED path clock path oLOOP"),
    94: ("iIN path clock path oSUM", "iCV sLAG path clock path oSHIFT",
         "kRATE sDEPTH path clock path oSHIFT", "kDAMP path clock path oSHIFT",
         "tINVERT clock path oSHIFT", "tINVERT clock path oSUM", "sMIX path clock path oSUM"),
    95: ("iIN path clock path oLEFT", "iIN path clock path oRIGHT",
         "iKEY kKEYHP path clock path oENV", "kKEYHP sDUCK sEARLY path clock path oLEFT",
         "kSIZE sLATE path clock path oRIGHT", "kMIX path clock path oLEFT",
         "kMIX path clock path oRIGHT"),
}
CHANGE = {
    91: ("iPAUSE time path oA", "tFLIP time path oA"),
    92: ("iKICK time path oDRIVE", "iPICK path oROOM"),
    93: ("iREV clock path oLOOP", "sSPAN path clock path oEND"),
    94: ("sRETURN path clock path oSHIFT", "iANCHOR path clock path oSUM"),
    95: ("iFREEZE clock path oRIGHT", "sEARLY path clock path oTAPS"),
}
PAIRS = {
    91: ["sTIME1 sTIME2", "sRETURN tKILL", "sPASS sRETURN"],
    92: ["sWASH sBRAKE", "sHIT sBRAKE"],
    93: ["tHOLD sHEAD", "sSPAN kFADE"],
    94: ["sMIX tINVERT", "sLAG sDEPTH"],
    95: ["sEARLY sLATE", "sDUCK kKEYHP"],
}


def plan(key, play=False):
    n = int(key[1:4])
    variant = key[5:]
    a, b = variant == "A", variant == "B"
    hp = {91: (11, 15), 92: (9, 16 if a or b else 14), 93: (9, 14),
          94: (9 if a or b else 8, 15 if a else 13), 95: (9, 14)}[n][play]
    w = widths.WIDTHS[hp]
    points, offsets = [], []

    def put(name, x, y, group, flip=False, shift=0):
        points.append(dict(control=name, x=round(x, 3), y=round(y, 3),
                           rotation=180 if flip else 0, group=group))
        if shift:
            offsets.append(dict(control=name, dx=shift, dy=-6.6))

    def cables(names, bottom):
        for j, ref in enumerate(names):
            if bottom:
                inset = 5.2 if n == 94 else 5.9
                y = 106 if n == 94 and j % 2 == 0 else 109
                put(ref, inset+j*(w-2*inset)/(len(names)-1), y, "Patch rail")
            else:
                put(ref, 5.45, 19+j*90/(len(names)-1), "Patch column", shift=6.5 if j else 0)

    def bank(names, axes, y, group):
        for j, (ref, x) in enumerate(zip(names, axes, strict=True)):
            put("s"+ref, x, y, group, j % 2 == 1)

    if n == 91:
        cables((["iPAUSE"] if a else [])+["iIN", "iXCV"]+["oA", "oB", "oMIX"], play)
        if play:
            bank(["TIME1"], [10], 40, "First line")
            bank(["TIME2"], [26], 40, "Second line")
            bank(["PASS", "RETURN"], [48, 65], 40, "Regeneration")
            put("kDAMP", 10, 81, "Colour")
            put("kWET", 30, 81, "Colour")
            put("tKILL", 65, 80, "Regeneration")
            if b:
                put("tFLIP", 48, 80, "Regeneration")
        else:
            put("sTIME1", 17, 35, "Delay pair")
            put("sTIME2", 31.15, 35, "Delay pair")
            put("sPASS", 17, 88, "Matrix")
            put("sRETURN", 31.15, 88, "Matrix")
            put("tKILL", 47, 97, "Matrix")
            put("kDAMP", 46.3, 24, "Mix bus")
            put("kWET", 46.3, 48, "Mix bus")
            if b:
                put("tFLIP", 47, 73, "Matrix")
    elif n == 92:
        cables(["oDRIVE", "iPICK", "iIN", "iFIRE"]+(["iKICK"] if a else [])+
               (["oROOM"] if b else [])+["oWET", "oMIX"], play)
        if play:
            bank(["HIT"], [11], 43, "Drive")
            bank(["WASH", "BRAKE"], [w-28, w-9], 43, "Recovery")
            put("kHPF", 11, 82, "Drive")
            put("kOPEN", 32, 82, "Drive")
            put("tTHRU", w-16, 82, "Blend")
        else:
            bank(["HIT", "WASH", "BRAKE"], [16.95, 28.35, 39.75], 42, "Strike and stop")
            put("kHPF", 22.6, 74, "Strike")
            put("kOPEN", 35.8, 88, "Strike")
            put("tTHRU", 23, 105, "Blend")
    elif n == 93:
        cables(["iGRAB", "iIN", "iPOS"]+(["iREV"] if a else [])+
               ["oMIX", "oLOOP"]+(["oEND"] if b else []), play)
        if play:
            put("tHOLD", 9, 30, "Capture")
            bank(["HEAD", "SPAN"], [26, 44], 42, "Read window")
            bank(["BLEND"], [61], 42, "Monitor")
            put("kFADE", 44, 82, "Read window")
            put("kSPEED", 21, 82, "Read window")
        else:
            bank(["SPAN", "BLEND", "HEAD"], [16.95, 28.35, 39.75], 43, "Scan")
            put("kFADE", 22, 74, "Window")
            put("kSPEED", 23, 104, "Window")
            put("tHOLD", 38, 89, "Capture")
    elif n == 94:
        cables((["iANCHOR"] if b else [])+["iIN", "iCV", "oSUM", "oSHIFT"], not (play or b))
        names = ["LAG", "DEPTH"]+(["RETURN"] if a else [])+["MIX"]
        if play:
            bank(names, [21+13*j for j in range(len(names))], 74, "Sweep")
            put("kRATE", 21, 25, "Motion")
            put("kDAMP", 41, 25, "Motion")
            put("tINVERT", w-8, 28, "Polarity")
        elif b:
            bank(names, [16.95, 28.285, 39.62], 40, "Sweep")
            put("kRATE", 22, 74, "Motion")
            put("kDAMP", 23, 104, "Motion")
            put("tINVERT", 38, 89, "Polarity")
        else:
            bank(names, [5.7+j*(w-11.4)/(len(names)-1) for j in range(len(names))], 40, "Sweep")
            put("kRATE", 9.3, 74, "Modulation")
            put("kDAMP", w-9.3, 74, "Colour")
            put("tINVERT", w/2, 87, "Polarity")
    else:
        cables((["iFREEZE"] if a else [])+["iIN", "iKEY"]+["oLEFT", "oRIGHT"]+
               (["oTAPS"] if b else [])+["oENV"], play)
        if play:
            bank(["EARLY", "LATE"], [11, 31], 42, "Reflections")
            bank(["DUCK"], [59], 42, "Detector")
            put("kSIZE", 31, 81, "Reflections")
            put("kKEYHP", 59, 81, "Detector")
            put("kMIX", 11, 81, "Balance")
        else:
            bank(["LATE", "EARLY", "DUCK"], [16.95, 28.35, 39.75], 42, "Room to detector")
            put("kSIZE", 22, 74, "Room")
            put("kMIX", 23, 104, "Balance")
            put("kKEYHP", 35.8, 88, "Detector")

    routes = list(ROUTES[n])
    pairs = PAIRS[n].copy()
    if a or b:
        routes.append(CHANGE[n][b])
    if n == 91 and b:
        pairs.append("tFLIP sPASS")
    if n == 94 and a:
        pairs.append("sRETURN sLAG")
    return hp, points, dict(signal=[r.split() for r in routes], pairs=[p.split() for p in pairs],
                            offsets=offsets, faders=adapter.tracks(points))
