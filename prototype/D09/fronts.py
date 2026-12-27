"""Timbre controls, panel coordinates and representative directed paths."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def front(key, play):
    model, change = key.split("-")
    a, b = change == "A", change == "B"
    n = int(model[1:])
    hp = {41: (7, 13 if a or b else 12),
          42: (10 if b else 8, 16 if a else 13),
          43: (12, 17), 44: (10 if a or b else 9, 16), 45: (9 if b else 8, 16 if b else 14)}[n][play]
    w = widths.WIDTHS[hp]
    pts, offsets, paths, pairs = [], [], [], []

    def put(name, x, y, group, rotation=0, dx=0):
        pts.append(dict(control=name, x=round(x, 3), y=round(y, 3), group=group, rotation=rotation))
        if dx:
            offsets.append(dict(control=name, dx=dx, dy=-6.55))

    def bank(names, xs, y, group):
        for j, (name, x) in enumerate(zip(names.split(), xs, strict=True)):
            put(name, x, y, group, 180*(j % 2))

    def sockets(names, side):
        for j, name in enumerate(names):
            group = "Sources" if name.startswith("i") else "Sends"
            if name in ("iTRIG", "iHOLD", "oEDGE", "oSIGN"):
                group = "Events"
            if side:
                put(name, 6, 18 + 91*j/(len(names)-1), group, dx=6.6 if j else 0)
            else:
                edge = 5.05 if n == 44 and b else 6
                put(name, edge + (w-2*edge)*j/(len(names)-1), 109, group)

    def feed(sources, sinks):
        paths.extend([s, "path", d] for s in sources.split() for d in sinks.split())

    if n == 41:
        sockets(["iA", "iB", "iW-CV"] + (["iTRIG"] if a else []) +
                ["oEDGE", "oJOIN"] + (["oSWAP"] if b else []), not play)
        if play:
            bank("sWIDTH sSOFT", [14, 33], 49, "Window")
            put("kLEVEL", w-10, 63, "Insert")
            put("bSHIFT", w-10, 28, "Detector")
        else:
            bank("sWIDTH sSOFT", [18.2, w-5.7], 33, "Window")
            put("kLEVEL", 23, 70, "Insert")
            put("bSHIFT", 23, 96, "Detector")
        pairs = [["sWIDTH", "sSOFT"]]
        feed("iA sWIDTH sSOFT iW-CV", "oJOIN")
        paths.append(["iB", "kLEVEL", "path", "oJOIN"])
        for src in ["iA", "bSHIFT"] + (["iTRIG"] if a else []):
            paths.append([src, "path", "time", "path", "oEDGE"])
        if b:
            feed("iA kLEVEL sWIDTH sSOFT", "oSWAP")
    elif n == 42:
        sockets(["iIN", "iR-CV"] + (["iI", "iQ"] if a else []) +
                ["oUP", "oDOWN", "oBOTH"], not play)
        if play:
            put("kRANGE", 12, 21, "Coarse")
            put("kRATE", w-13, 21, "Carrier")
            bank("sBLEND sDEPTH", [13, w-13], 63, "Balance and rate CV")
            if b:
                put("sLOOP", w/2, 55, "Return")
        else:
            put("kRATE", w-11, 20, "Carrier")
            put("kRANGE", 25, 43, "Coarse")
            bank("sBLEND sDEPTH"+(" sLOOP" if b else ""),
                 [21, 32.6, 44.2] if b else [21, 34], 76, "Balance and rate CV")
        pairs = [["kRATE", "sBLEND"]] + ([["sLOOP", "sBLEND"]] if b else [])
        feed("iIN kRATE kRANGE"+(" iI iQ" if a else ""), "oUP oDOWN")
        paths += [["iR-CV", "sDEPTH", "path", "oUP"],
                  ["iIN", "path", "send", "sBLEND", "oBOTH"]]
        if b:
            paths.append(["iIN", "path", "send", "sLOOP", "path", "oUP"])
    elif n == 43:
        sockets(["iIN", "iF-CV"] + (["iSPLIT"] if b else []) + ["oWET", "oMIX"], play)
        if play:
            bank("sDRY sTAP2 sTAP4 sTAP6", [41, 54, 67, 80], 52, "Returns")
            put("sSWEEP", 24, 38, "All corners")
            put("kSPREAD", 24, 83, "Pair offsets")
            if a:
                put("tFLIP", 61, 91, "Polarity")
        else:
            bank("sDRY sTAP2 sTAP4 sTAP6", [5.9, 17.2, 28.5, 39.8], 35, "Returns")
            put("sSWEEP", 54, 53, "All corners")
            put("kSPREAD", 31, 77, "Pair offsets")
            if a:
                put("tFLIP", 10, 77, "Polarity")
        pairs = [["sTAP6", "sSWEEP"]]
        paths.append(["iIN", "sDRY", "path", "oMIX"])
        for tap in ("sTAP2", "sTAP4", "sTAP6"):
            source = "iSPLIT" if b and tap != "sTAP2" else "iIN"
            paths.append([source, "path", tap, "path", "oWET"])
        feed("sTAP2 sTAP4 sTAP6 iF-CV sSWEEP kSPREAD"+(" tFLIP" if a else ""), "oMIX")
    elif n == 44:
        sockets(["iVOICE", "iCARR"] + (["iHOLD"] if b else []) + ["oENV", "oOUT"], play)
        if play:
            bank("sBASS sLOWMID sHIMID sAIR", [22, 38, 54, 70], 39, "Source spectrum")
            put("kATTACK", 24, 84, "Response")
            put("kDECAY", 44, 84, "Response")
            put("bSHIFT", 69, 92, "Destination")
            if a:
                put("tFLIP", 58, 75, "Order")
        else:
            bank("sBASS sLOWMID sHIMID sAIR", [5.8 + j*(w-11.6)/3 for j in range(4)], 34, "Source spectrum")
            if not (a or b):
                # Keep the middle words distinct without changing their type size.
                offsets.append(dict(control="sHIMID", dx=0.8, dy=21))
            put("kATTACK", 10, 68, "Response")
            put("kDECAY", w-10, 68, "Response")
            put("bSHIFT", w/2, 87, "Destination")
            if a:
                put("tFLIP", w/2, 67, "Order")
        pairs = [["sLOWMID", "sHIMID"]]
        for f in "sBASS sLOWMID sHIMID sAIR".split():
            paths.append(["iVOICE", "path", f, "path", "oENV"])
        feed("iCARR bSHIFT kATTACK kDECAY sLOWMID sHIMID"+(" tFLIP" if a else " iHOLD" if b else ""), "oOUT")
    else:
        pairs = [["sUP", "sDOWN"]]
        if play:
            sockets(["iIN", "iU-CV", "iD-CV", "oROUND", "oEDGES", "oMIX"] + (["oSIGN"] if b else []), False)
            pitch = (w-12)/(6 if b else 5)
            bank("sUP sDOWN", [6+pitch, 6+2*pitch], 55, "Slope limits")
            put("sRASP", 6+4*pitch, 41, "Residual")
            put("kGAIN", 14, 18, "Target")
            if a:
                put("tLOCK", 49, 82, "Link")
        else:
            bank("sUP sDOWN sRASP", [6, 20, 34], 34, "Rise, fall and return")
            put("kGAIN", 21, 69, "Target")
            if a:
                put("tLOCK", 35, 69, "Link")
            put("iIN", 6, 69, "Target")
            put("iU-CV", 6, 89, "Rise limit", dx=5.9)
            put("iD-CV", 20, 89, "Fall limit")
            put("oMIX", 34, 89, "Blend")
            put("oROUND", 13, 109, "Tracker")
            put("oEDGES", 27, 109, "Residual")
            if b:
                put("oSIGN", 40, 109, "Limit")
        paths += [["iIN", "kGAIN", "path", "oROUND"], ["kGAIN", "path", "oEDGES"],
                  ["kGAIN", "path", "sRASP", "path", "oMIX"]]
        feed("sUP sDOWN iU-CV iD-CV", "oROUND")
        if a:
            feed("tLOCK sDOWN iD-CV", "oMIX")
        if b:
            feed("sUP iU-CV kGAIN", "oSIGN")
    return hp, pts, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(pts))
