"""Hand-placed parts of 30 fronts, in mm from the upper left corner."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

ROOTS = ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"]
ZONES = {
    "kROOT": ROOTS,
    "kSCALEA": ["PH", "MI", "DO", "m5", "M5", "MX", "MA", "LY"],
    "kSCALEB": ["PH", "MI", "DO", "m5", "M5", "MX", "MA", "LY"],
}
KEEP = ["1", "", "3", "", "5", "", "7", "", "9", "", "", "12"]

# Which controls really act on an output. OUT listens to all of them.
ACTS = {
    146: {"oMOVE": "iIN kSCALEA kSCALEB sBLEND iB-CV kROOT iSWAP", "oDIFFER": "iIN kSCALEA kSCALEB kROOT"},
    147: {"oMOVE": "iIN iHEAR iMARK iCLEAR sKEEP iFREEZE kFADE", "oCOUNT": "iMARK iCLEAR sKEEP iFREEZE kFADE"},
    148: {"oMOVE": "iIN kROOT tSEVEN"},
    149: {"oMOVE": "iIN sONE sTWO sTHREE sFIVE sSEVEN kROOT tMINOR iPULL kHYST",
          "oNEAR": "iIN sONE sTWO sTHREE sFIVE sSEVEN kROOT tMINOR"},
    150: {"oMOVE": "iIN sSPLIT kROOT tMINOR tSLIDE", "oWARP": "iIN sSPLIT"},
}
PAIRS = {
    146: "kSCALEA sBLEND, kSCALEB sBLEND",
    147: "sKEEP kFADE",
    148: "bDEG3 sAMOUNT, bDEG1 bDEG4, bDEG6 bDEG3",
    149: "sONE sFIVE, sTWO sSEVEN, kHYST sTHREE",
    150: "sSPLIT sKEEP",
}
SCANNED = ("iSWAP", "iMARK", "iCLEAR", "iFREEZE")


def paths(ids, n):
    """Directed path of every control to every output it changes."""
    out = []
    for o in (c for c in ids if c[0] == "o"):
        for c in ids:
            if c[0] == "o" or o in ACTS[n] and c not in ACTS[n][o].split():
                continue
            out.append([c, *(["brain", "path"] if c[0] == "t" or c in SCANNED else ["path", "brain", "path"]), o])
    return out


def compact(n, v):
    a, b = v == "A", v == "B"
    if n == 146:
        jacks = ["iIN", "iB-CV"] + (["iSWAP"] if a else []) + ["oOUT", "oMOVE"] + (["oDIFFER"] if b else [])
        return 10, [("kSCALEB", 21.8, 20), ("sBLEND", 21.8, 54), ("kSCALEA", 21.8, 90), ("kROOT", 38.4, 55)] + column(jacks, 5.6)
    if n == 147:
        learn = ["iHEAR", "iMARK", "iCLEAR"] + (["iFREEZE"] if a else [])
        play = ["iIN", "oOUT", "oMOVE", "oCOUNT"]
        fade = [("kFADE", 20.5, 92)] if b else []
        return 9, [("sKEEP", 19.8, 42 if b else 56)] + fade + column(learn, 5.6) + column(play, 39.7)
    if n == 148:
        order = ["bDEG1", "bDEG2", "bDEG3"] + (["bDEG6"] if b else []) + ["bDEG4", "bDEG5"] + (["bDEG7"] if b else [])
        rows = [(k, i % 2, i // 2) for i, k in enumerate(order)]
        place = [(k, 9.6 + 19.4 * x, 19 + (21 if b else 24) * y) for k, x, y in rows]
        place += [("kROOT", 29, 84 if b else 72), ("sAMOUNT", 44.6, 42)] + ([("tSEVEN", 44.6, 84)] if b else [])
        return 10, place + row(["iIN"] + (["iA-CV"] if a else []) + ["oOUT", "oMOVE"], 50.5, 108)
    if n == 149:
        five = ["sONE", "sTWO", "sTHREE", "sFIVE", "sSEVEN"]
        return 12, [(k, 7 + 11.65 * i, 38) for i, k in enumerate(five)] + \
            [("kROOT", 14, 82), ("tMINOR", 32, 82)] + ([("kHYST", 48, 82)] if b else []) + \
            row(["iIN"] + (["iPULL"] if a else []) + ["oOUT", "oMOVE"] + (["oNEAR"] if b else []), 60.6, 108)
    jacks = ["iIN"] + (["iK-CV"] if a else []) + ["oOUT", "oMOVE", "oWARP"]
    down = [19, 37, 55, 72.6, 109] if a else [19, 45.8, 72.6, 109]
    return 7, [("sSPLIT", 17, 40), ("sKEEP", 28.6, 40), ("kROOT", 21, 79), ("tMINOR", 20.1 if b else 23, 102)] + \
        ([("tSLIDE", 30, 102)] if b else []) + [(c, 5.6, y) for c, y in zip(jacks, down)]


def play(n, v):
    a, b = v == "A", v == "B"
    if n == 146:
        jacks = ["iIN", "iB-CV"] + (["iSWAP"] if a else []) + ["oOUT", "oMOVE"] + (["oDIFFER"] if b else [])
        return 11, [("kSCALEA", 12.6, 66), ("sBLEND", 27.7, 42), ("kSCALEB", 42.8, 66), ("kROOT", 12.6, 24)] + row(jacks, 55.48, 107, 5.6)
    if n == 147:
        learn = ["iHEAR", "iMARK", "iCLEAR"] + (["iFREEZE"] if a else [])
        return 11, [("sKEEP", 46.7, 50)] + ([("kFADE", 27.5, 58)] if b else []) + column(learn, 5.6, 22, 76) + \
            [(c, 18.6 + 10.4 * i, 108) for i, c in enumerate(("iIN", "oOUT", "oMOVE", "oCOUNT"))]
    if n == 148:
        w = 85.96
        lower = [("bDEG1", 9.6, 66), ("bDEG3", 28, 66), ("bDEG4", 46.4, 66)]
        upper = [("bDEG2", 18.8, 45), ("bDEG5", 55.6, 45)] + ([("bDEG6", 37.2, 45), ("bDEG7", 64.8, 66)] if b else [])
        return 17, lower + upper + [("sAMOUNT", 79.6, 50), ("kROOT", 14, 22)] + ([("tSEVEN", 40, 22)] if b else []) + \
            row(["iIN"] + (["iA-CV"] if a else []) + ["oOUT", "oMOVE"], w, 107)
    if n == 149:
        five = ["sONE", "sTWO", "sTHREE", "sFIVE", "sSEVEN"]
        return 18, [(k, 9 + 14.5 * i, 58 - (i % 2) * 6) for i, k in enumerate(five)] + \
            [("kROOT", 79, 24), ("tMINOR", 82, 52)] + ([("kHYST", 81.5, 80)] if b else []) + \
            row(["iIN"] + (["iPULL"] if a else []) + ["oOUT", "oMOVE"] + (["oNEAR"] if b else []), 91.3, 107)
    jacks = ["iIN"] + (["iK-CV"] if a else []) + ["oOUT", "oMOVE", "oWARP"]
    if a:
        return 11, [("sSPLIT", 8, 52), ("sKEEP", 47.4, 52), ("kROOT", 27.7, 30), ("tMINOR", 27.7, 66)] + row(jacks, 55.48, 107, 5.6)
    return 9, [("sSPLIT", 6.2, 52), ("sKEEP", 39.1, 52), ("kROOT", 22.6, 30), ("tMINOR", 17.6 if b else 22.6, 66)] + \
        ([("tSLIDE", 27.8, 66)] if b else []) + row(jacks, 45.32, 107, 5.6)


def column(ids, x, top=19, foot=109):
    step = (foot - top) / (len(ids) - 1)
    return [(c, x, top + step * i) for i, c in enumerate(ids)]


def row(ids, width, y, inset=7):
    step = (width - 2 * inset) / (len(ids) - 1)
    return [(c, inset + step * i, y) for i, c in enumerate(ids)]


GROUP = {"i": "Patch", "o": "Patch", "s": "Sweep", "b": "Tuning", "k": "Setting", "t": "Setting"}


def plan(circuit, second):
    n, v = circuit["key"].split("-")
    n = int(n[1:])
    ids = [c["id"] for c in circuit["controls"]]
    hp, places = (play if second else compact)(n, v)
    turned = () if second else {149: ("sTWO", "sFIVE"), 150: ("sKEEP",)}.get(n, ())
    points = [dict(control=c, x=round(x, 3), y=round(y, 3), rotation=180 if c in turned else 0,
                   group=GROUP[c[0]]) for c, x, y in places]
    offsets = shifts(n, v, second, points, widths.WIDTHS[hp])
    zones = {c: marks for c, marks in ZONES.items() if c in ids}
    if n == 147:
        zones["sKEEP"] = KEEP
    pairs = [p.split() for p in PAIRS[n].split(", ") if set(p.split()) <= set(ids)]
    return hp, points, dict(signal=paths(ids, n), pairs=pairs, offsets=offsets, faders=adapter.tracks(points),
                            sectors=dict(zones=zones, provisional=True))


def shifts(n, v, second, points, width):
    """Names in a jack column stand beside the cable, towards the middle of the panel."""
    if n not in (147,) and (second or n not in (146, 150)):
        return []
    out = []
    for side in (True, False):
        jacks = [p for p in points if p["control"][0] in "io" and (p["x"] < width / 2) == side
                 and (p["x"] < 6 or p["x"] > width - 6)]
        for p in jacks[1:]:
            size = 3 + (len(p["control"]) - 1) * .8
            out.append(dict(control=p["control"], dx=round(size if side else -size, 2), dy=-6.55))
    return out
