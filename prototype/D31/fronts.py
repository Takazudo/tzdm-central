"""Hand-placed fronts of P151 to P155, in millimetres from the top left corner."""

from importlib import import_module

from panels import panel_art as art

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

NOTES = ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"]
STEPS = [str(n) for n in range(10)]
LEFT = 5.5              # jack column at the left edge, its cables hang at x = 3.5…7.5


def zones(key):
    """Marks beside ROOT and the zoned fader. SPREAD counts octave jumps, ADD counts scale steps."""
    study, version = key.split("-")
    marks = {"kROOT": NOTES}
    if study == "P151":
        marks["sSPREAD"] = STEPS[:7 if version == "A" else 5]
    if study == "P154":
        marks.update({f"sADD{i}": STEPS for i in (1, 2, 3)})
    if study == "P155":
        marks["sSWEET"] = ["ALL", "", "3RD", "", "5TH"]
    return dict(zones=marks, provisional=True)


# What each control really acts on, in the order of the signal.
PATHS = {
    "P151": "iIN>oONE iTRIG>oONE sSPREAD>oTHREE sSPREAD>oFIVE sSPREAD>oSEVEN kROOT>oONE tMINOR>oTHREE iS-CV>oTHREE",
    "P152": "iNOTE>oOUT iCHORD>oBASS iCHORD>oOUT sSTRICT>oOUT kROOT>oBASS tMINOR>oOUT iNOTE>oMOVE iLAND>oOUT iCHORD>oTHIRD tMINOR>oTHIRD",
    "P153": "iCHORD>oV1 iTRIG>oMOVED sREACH>oV1 kROOT>oV2 tMINOR>oV2 sREACH>oV3 iRESET>oV1 kCENTER>oV3 kCENTER>oV1",
    "P154": "iIN>oROOTV sADD1>oV1 sADD2>oV2 sADD3>oV3 kROOT>oROOTV tMINOR>oV1 iLATCH>oV3 iSHIFT>oROOTV sADD3>oTOP sADD1>oTOP",
    "P155": "iLEAD>oONE iMATE>oTWO sSWEET>oTWO iLEAD>oTWO kROOT>oONE tMINOR>oTWO iMATE>oCLASH sSWEET>oCLASH tBELOW>oTWO iS-CV>oTWO",
}
PAIRS = {
    "P151": "sSPREAD kROOT", "P152": "sSTRICT kROOT", "P153": "sREACH kROOT, sREACH kCENTER",
    "P154": "sADD1 sADD2, sADD2 sADD3, sADD1 sADD3", "P155": "sSWEET kROOT, sSWEET tBELOW",
}


def side(name, sign=1):
    """Name beside a hanging cable: its near edge stays 0.5 mm away from the 2 mm lead."""
    left, _, right, _ = art.text(0, 0, name[1:], 2.8).bounds
    return round(sign * (2.6 + (right - left) / 2), 2), -6.55


def column(names, x, ys, sign=1, first=True):
    """Jacks from top to bottom on one cable line. Only the first name may stand above its jack."""
    at = dict(zip(names, ((x, y) for y in ys), strict=True))
    return at, {n: side(n, sign) for i, n in enumerate(names) if i or not first}


def compact(study, v):
    """One cable column at the left, one thumb column at the right.

    The marks around ROOT need free space at the left, so the jacks leave a gap of 22 mm beside it.
    """
    if study == "P151":
        names = ["iIN", "iTRIG"] + ["iS-CV"] * (v == "B") + ["oONE", "oTHREE", "oFIVE"] + ["oSEVEN"] * (v == "A")
        ys = [19, 45, 59.5, 75, 91.5, 109] if len(names) == 6 else [19, 45, 65, 87, 109]
        at, names = column(names, LEFT, ys)
        at.update(kROOT=(19, 28), sSPREAD=(20, 66), tMINOR=(22, 102))
        return 6, at, names
    if study == "P152":
        names = ["iNOTE", "iCHORD"] + ["iLAND"] * (v == "A") + ["oOUT", "oMOVE", "oBASS"]
        ys = [17.5, 31.3, 45.1, 58.9, 72.7, 95] if v == "A" else [18, 35.5, 53.5, 72, 95.5]
        if v == "B":
            names, ys = names[:-1] + ["oTHIRD", "oBASS"], [17.5, 31.3, 45.1, 58.9, 72.7, 95]
        at, names = column(names, LEFT, ys)
        at.update(sSTRICT=(23, 41), kROOT=(19, 78.5), tMINOR=(22, 104))
        return 6, at, names
    if study == "P153":
        names = ["iCHORD", "iTRIG"] + ["iRESET"] * (v == "A") + ["oMOVED", "oV3", "oV2", "oV1"]
        ys = {"Core": [19, 35, 51, 67, 84, 107], "A": [16.2, 30, 43.8, 57.6, 71.4, 85.2, 108],
              "B": [16.5, 39, 64, 79, 94, 109]}[v]
        at, names = column(names, LEFT, ys)
        if v == "B":
            at.update(kROOT=(19, 22), kCENTER=(19, 43.5), sREACH=(23, 74.3), tMINOR=(22, 107))
        else:
            at.update(tMINOR=(22, 21), sREACH=(23, 52), kROOT=(19, 91))
        return 6, at, names
    if study == "P154" and v == "Core":
        # V1, V2 and V3 hang under their own faders. IN and ROOTV drop between them.
        return 8, dict(kROOT=(12.8, 23), tMINOR=(31, 24), sADD1=(5.8, 53.8), sADD2=(19.8, 53.8), sADD3=(33.8, 53.8),
                       iIN=(12.8, 88), oROOTV=(26.8, 88), oV1=(5.8, 106), oV2=(19.8, 106), oV3=(33.8, 106)), {}
    if study == "P154":
        names = ["iIN", "iLATCH" if v == "A" else "iSHIFT", "oROOTV", "oV1", "oV2", "oV3"] + ["oTOP"] * (v == "B")
        at, names = column(names, LEFT, [17, 42.6, 56.4, 70.2, 84, 97.8, 111.6] if v == "B" else [18, 43, 59, 75, 91, 107])
        at.update(kROOT=(25, 27), tMINOR=(39, 27), sADD1=(16.4, 85), sADD2=(27.6, 85, 180), sADD3=(38.8, 85))
        if v == "B":        # TOP needs the space where the names of the faders would stand
            at.update(sADD1=(16.4, 87), sADD2=(27.6, 87, 180), sADD3=(38.8, 87))
            names.update(sADD1=(1.4, -21), sADD2=(0, -21), sADD3=(0, -21))
        return 9, at, names
    names = ["iLEAD", "oONE", "iMATE", "oTWO"] + ["iS-CV"] * (v == "B") + ["oCLASH"]
    at, names = column(names, LEFT, [21, 44, 60, 76, 92.5, 109] if v == "B" else [17.2, 40.5, 65, 87, 111] if v == "A" else [21, 44, 65, 87, 109])
    if v == "A":
        at.update(kROOT=(19, 23), tMINOR=(22, 44.5), sSWEET=(20, 75.2), tBELOW=(22, 107))
        names["sSWEET"] = (0, -21.2)
    else:
        at.update(kROOT=(19, 28), tMINOR=(22, 53), sSWEET=(20, 88))
    return 6, at, names


def play(study, v):
    """More room for two hands. Each study places its cables where its own gesture leaves space."""
    if study == "P151":
        # Outputs in chord order above the inputs, both hands free above them.
        at = dict(sSPREAD=(11, 43), kROOT=(37, 27), tMINOR=(37, 57))
        if v == "A":
            at.update(oONE=(6, 87), oTHREE=(18.8, 87), oFIVE=(31.7, 87), oSEVEN=(44.5, 87), iIN=(12.4, 107), iTRIG=(25.2, 107))
        else:
            at.update(oONE=(9.5, 87), oTHREE=(24, 87), oFIVE=(38.5, 87), iIN=(16.7, 107), iTRIG=(31.2, 107))
        if v == "B":
            at["iS-CV"] = (45.2, 107)
        return 10, at, {}
    if study == "P152":
        # Melody and chord enter at the left, the pull is at the right, results leave at the bottom.
        at = dict(kROOT=(21, 27), tMINOR=(20, 58), sSTRICT=(41, 47),
                  iNOTE=(6, 57), iCHORD=(6, 79), oOUT=(16.5, 107), oMOVE=(30, 107), oBASS=(43, 107))
        if v == "A":
            at["iLAND"] = (22.9, 82)
        if v == "B":
            at["oTHIRD"] = (36, 90)
        return 10, at, {"iCHORD": side("iCHORD")}
    if study == "P153":
        # Voices stand at the right in the order of their pitch, the lowest at the bottom.
        left, a = column(["iCHORD", "iTRIG"] + ["iRESET"] * (v == "A"), 5.5, [48, 78, 107][:3 if v == "A" else 2], first=False)
        right, b = column(["oV3", "oV2", "oV1", "oMOVED"], 45, [21, 44, 79, 107], -1)
        at = dict(kROOT=(25.2, 26), **left, **right)
        at.update(dict(sREACH=(17, 72), kCENTER=(32, 62), tMINOR=(24.5, 103.5)) if v == "B" else
                  dict(sREACH=(25.2, 67), tMINOR=(25.2, 105)))
        return 10, at, a | b
    if study == "P154":
        # One finger per voice, one jack under each finger.
        at = dict(kROOT=(11.3, 26), tMINOR=(11.3, 54), sADD1=(26.4, 42), sADD2=(40.4, 42), sADD3=(54.4, 42),
                  oROOTV=(9.4, 84), oV1=(26.4, 84), oV2=(40.4, 84), oV3=(54.4, 84), iIN=(17.7, 107))
        if v == "A":
            at["iLATCH"] = (33.4, 107)
        if v == "B":
            at.update({"iSHIFT": (33.4, 107), "oTOP": (47.4, 107)})
        return 12, at, {}
    # Lead at the left, mate at the right, and SWEET between the two.
    left, a = column(["iLEAD", "oONE"], 5.5, [49, 92], first=False)
    right, b = column(["iMATE", "oTWO"], 45, [49, 92], -1, first=False)
    at = dict(kROOT=(25.2, 26), tMINOR=(8, 22), sSWEET=(25.2, 67), oCLASH=(27, 107), **left, **right)
    if v == "A":
        at["tBELOW"] = (42.2, 22)
    if v == "B":
        at["iS-CV"] = (14, 107)
    return 10, at, a | b


def plan(circuit, wide):
    key = circuit["key"]
    study, v = key.split("-")
    ids = {c["id"] for c in circuit["controls"]}
    hp, at, names = (play if wide else compact)(study, v)
    assert at.keys() == ids, (key, at.keys() ^ ids)
    points = [dict(control=c, x=p[0], y=p[1], rotation=p[2] if len(p) > 2 else 0, group=group(c)) for c, p in at.items()]
    signal = [[a, "path", b] for a, b in (p.split(">") for p in PATHS[study].split()) if {a, b} <= ids]
    pairs = [p.split() for p in PAIRS[study].split(", ") if set(p.split()) <= ids]
    return hp, points, dict(signal=signal, pairs=pairs, faders=adapter.tracks(points), sectors=zones(key),
                            offsets=[dict(control=c, dx=float(d[0]), dy=float(d[1])) for c, d in names.items()])


def group(control):
    return {"i": "Inputs", "o": "Outputs", "s": "Hand", "k": "Key" if control == "kROOT" else "Hand",
            "t": "Key" if control == "tMINOR" else "Hand"}[control[0]]
