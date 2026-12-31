"""Hand-placed controls in millimetres. x from the left edge, y from the top."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

NOTES = ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"]
COUNT = [str(i) for i in range(9)]
ZONES = {"kROOT": NOTES, "sLEAP": COUNT[:8], "sMOVE": COUNT[:8], "kLENGTH": COUNT[1:], "kTURNS": COUNT, "sREPEAT": COUNT}
RATIO = ["1/4", "1/3", "1/2", "2/3", "3/4", "1", "3/2", "2"]


def column(names, top=15.8, foot=111.65, x=5.4):
    step = (foot-top)/(len(names)-1)
    return {n: (x, top+i*step) for i, n in enumerate(names)}


def rail(names, width, y=108.):
    step = (width-10.8)/(len(names)-1)
    return {n: (5.4+i*step, y) for i, n in enumerate(names)}


def P156(v, play):
    jacks = {"Core": ["iIN"], "A": ["iIN", "iCLK"], "B": ["iIN"]}[v]
    outs = {"Core": ["oTURN", "oHIT", "oOUT"], "A": ["oTURN", "oHIT", "oOUT"], "B": ["oIDLE", "oTURN", "oHIT", "oOUT"]}[v]
    if play:
        hp, w = (10, 50.5) if v == "Core" else (12, 60.6)
        put = {"sSPAN": (9, 48), "sSPEED": (w-9, 48), "kROOT": (w/2, 25), "tMINOR": (w/2, 53), **rail(jacks+outs, w)}
        if v == "B":
            put["kGAP"] = (w/2, 80)
    else:
        hp = 8 if v == "B" else 7
        put = {"kROOT": (24, 23), "sSPAN": (17, 66), "sSPEED": (28.2, 66, 180), "tMINOR": (25, 104), **column(jacks+outs)}
        if v == "B":
            put.update({"kROOT": (27, 23), "sSPAN": (17.2, 66), "sSPEED": (31.4, 66), "kGAP": (20.6, 103), "tMINOR": (34.6, 103)})
    return hp, put


def P157(v, play):
    jacks = ["iCLK", "iRESET"]+(["iSOURCE"] if v == "A" else [])
    outs = (["oSAME"] if v == "B" else [])+["oHIT", "oOUT"]
    if play:
        hp, w = 12, 60.6
        put = {"kROOT": (13, 24), "tMINOR": (13, 53), "sLEAP": (33, 50), "sHOME": (50, 50), **rail(jacks+outs, w)}
        if v == "B":
            put["kREPEAT"] = (13, 81)
    else:
        hp = 8 if v == "B" else 7
        # Names of the lower jacks sit in the gap between the two slots.
        rows = (15.8, 66, 90, 111.65) if v == "Core" else (15.8, 62, 78, 94.8, 111.65)
        put = {"sLEAP": (16.4, 33), "sHOME": (16.4, 96), "kROOT": (24.7, 62.5 if v == "A" else 64), "tMINOR": (28, 25), **dict(zip(jacks+outs, [(5.4, y) for y in rows]))}
        if v == "B":
            put.update({"kROOT": (28, 62), "tMINOR": (31.5, 25), "kREPEAT": (31.2, 100)})
    return hp, put


def P158(v, play):
    ins = ["iIN", "iCLK", "iWRITE", "iRESET"]+(["iM-CV"] if v == "B" else [])
    outs = (["oWRAP"] if v == "B" else [])+["oHIT", "oOUT"]
    if play:
        hp, w = 12, 60.6
        put = {"kLENGTH": (27, 28), "kROOT": (27, 60), "sMOVE": (42, 50), "tMINOR": (27, 92),
               **column(ins, 30), **column(outs, 80, 111, w-5.4)}
        if v == "A":
            put["tREV"] = (42, 92)
    else:
        hp = 7
        put = {"kROOT": (24, 20.5), "kLENGTH": (24.7, 45.4), "sMOVE": (17.8, 87), "tMINOR": (28.4, 98),
               **column([x for x in ins if x != "iM-CV"]+outs)}
        if v == "A":
            put["tREV"] = (28.4, 75)
        if v == "B":
            put.update({"kLENGTH": (24.7, 44.2), "iM-CV": (28.6, 111), "tMINOR": (28.4, 82)})
    return hp, put


def P159(v, play):
    ins = ["iIN", "iTRIG"]+(["iR-CV"] if v == "A" else [])
    outs = (["oEND"] if v == "B" else [])+["oHIT", "oOUT"]
    if play:
        hp, w = (10, 50.5) if v == "Core" else (12, 60.6) if v == "A" else (13, 65.64)
        put = {"kROOT": (13, 24), "tMINOR": (30, 24), "kTURNS": (13, 66), "tABOVE": (28, 66), "sRATE": (42, 60), **rail(ins+outs, w)}
        if v == "B":
            put["sSWELL"] = (57, 60)
    else:
        hp = 8 if v == "B" else 7
        put = {"kTURNS": (24, 23), "sRATE": (16.6, 62), "tABOVE": (28, 54), "tMINOR": (28, 78), "kROOT": (24.4, 104), **column(ins+outs)}
        if v == "B":
            put.update({"kTURNS": (20, 22), "tABOVE": (34.4, 22), "sRATE": (17, 62), "sSWELL": (31.2, 62),
                        "tMINOR": (15.8, 96.5), "kROOT": (29.7, 102)})
    return hp, put


def P160(v, play):
    ins = ["iIN", "iTRIG"]+(["iCLK"] if v == "A" else ["iKILL"] if v == "B" else [])
    outs = (["oLAST"] if v == "B" else [])+["oHIT", "oOUT"]
    if play:
        hp, w = (10, 50.5) if v == "Core" else (12, 60.6) if v == "A" else (13, 65.64)
        put = {"kROOT": (13, 21), "tMINOR": (32, 21), "sDELAY": (8, 66), "bSTEP": (w/2, 72), "sREPEAT": (w-9.5, 66), **rail(ins+outs, w)}
    else:
        hp = 7 if v == "Core" else 8
        put = {"bSTEP": (17, 24.2), "tMINOR": (30.6, 22), "sDELAY": (16.4, 60), "sREPEAT": (27.8, 60, 180), "kROOT": (24.4, 104), **column(ins+outs)}
        if v != "Core":
            put.update({"bSTEP": (19.7, 20), "tMINOR": (33.8, 21), "sDELAY": (17.2, 57), "sREPEAT": (31.4, 57, 0), "kROOT": (27, 102)})
    return hp, put


# Sources that can move each output, by study. OUT hears every control.
HEARD = {
    "P156": {"oIDLE": "iIN sSPAN sSPEED kROOT tMINOR kGAP", "oTURN": "iIN sSPAN sSPEED kROOT tMINOR iCLK kGAP"},
    "P157": {"oHIT": "iCLK", "oSAME": "iCLK iRESET sLEAP sHOME kREPEAT"},
    "P158": {"oHIT": "iCLK iRESET iWRITE kLENGTH tREV", "oWRAP": "iCLK iRESET kLENGTH"},
    "P159": {"oHIT": "iIN iTRIG sRATE kTURNS iR-CV sSWELL", "oEND": "iIN iTRIG sRATE kTURNS sSWELL"},
    "P160": {"oHIT": "iIN iTRIG sDELAY sREPEAT iCLK iKILL", "oLAST": "iIN iTRIG sDELAY sREPEAT iKILL"},
}
EVENTS = {"iCLK", "iTRIG", "iRESET", "iWRITE", "iKILL"}
PAIRS = {"P156": ["sSPAN sSPEED", "sSPEED kGAP"], "P157": ["sLEAP sHOME", "sHOME kREPEAT"],
         "P158": ["sMOVE kLENGTH", "sMOVE tREV"], "P159": ["sRATE kTURNS", "kTURNS tABOVE", "sRATE sSWELL"],
         "P160": ["sDELAY sREPEAT", "bSTEP sREPEAT"]}
PLACE = dict(P156=P156, P157=P157, P158=P158, P159=P159, P160=P160)
GROUP = {"i": "Patch", "o": "Patch", "s": "Gesture", "b": "Gesture", "k": "Gesture", "t": "Setting"}


def plan(c, play):
    study, v = c["key"].split("-")
    ids = [p["id"] for p in c["controls"]]
    hp, spots = PLACE[study](v, play)
    points = []
    for ref, (x, y, *turn) in spots.items():
        points.append(dict(control=ref, x=round(x, 3), y=round(y, 3), rotation=turn[0] if turn else 0,
                           group="Key" if ref in ("kROOT", "tMINOR") else GROUP[ref[0]]))
    signal = []
    for out in (x for x in ids if x[0] == "o"):
        heard = HEARD[study].get(out)
        for x in ids:
            if x[0] != "o" and (heard is None or x in heard.split()):
                signal.append([x, *(["brain"] if x in EVENTS or x[0] == "t" else ["scan", "brain"]), out])
    offsets = []
    for ref, (x, y, *_) in spots.items():
        below = any(o[0] in "io" and abs(p[0]-x) < 4 and p[1] < y for o, p in spots.items() if o != ref)
        if ref[0] in "io" and below:
            side = -1 if x > widths.WIDTHS[hp]/2 else 1
            offsets.append(dict(control=ref, dx=round(side*(2.4+adapter.art.text_width(ref[1:], 2.4)/2), 2), dy=-6.55))
        if study == "P157" and not play and ref[0] == "s":
            offsets.append(dict(control=ref, dx=0., dy=-20.3))
    zones = {k: z for k, z in ZONES.items() if k in ids}
    if c["key"] == "P160-A":
        zones["sDELAY"] = RATIO
    pairs = [p.split() for p in PAIRS[study] if set(p.split()) <= set(ids)]
    return hp, points, dict(signal=signal, pairs=pairs, offsets=offsets, faders=adapter.tracks(points),
                            sectors=dict(zones=zones, provisional=True))
