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
    hp = {41: (7 if a or b else 6, 13 if a or b else 12),
          42: (7 if a or b else 6, 16 if a else 13),
          43: (9, 17), 44: (9, 16), 45: (7, 16 if b else 14)}[n][play]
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
                put(name, 5.1 if n == 42 else 6, 18 + 91*j/(len(names)-1), group, dx=6.6 if j else 0)
            else:
                put(name, 6 + (w-12)*j/(len(names)-1), 109, group)

    def short_stack(names):
        # Four cords down the left, one free socket under the dial column.
        for name, y, dx in zip(names, (64, 79, 96 if n == 41 else 94, 110, 110), (0, 6.25, 6.12, 6.35, 0), strict=True):
            group = "Sources" if name.startswith("i") else "Events" if name == "oEDGE" else "Sends"
            x = (23 if hp == 6 else 27) if name == names[-1] else 5.1
            put(name, x, y, group, dx=dx)

    def feed(sources, sinks):
        paths.extend([s, "path", d] for s in sources.split() for d in sinks.split())

    if n == 41:
        names = ["iA", "iB", "iW-CV"] + (["iTRIG"] if a else []) + ["oEDGE", "oJOIN"] + (["oSWAP"] if b else [])
        if play or a or b:
            sockets(names, not play)
        else:
            short_stack(names)
        if play:
            bank("sWIDTH sSOFT", [14, 33], 49, "Window")
            put("kLEVEL", w-10, 63, "Insert")
            put("bSHIFT", w-10, 28, "Detector")
        elif hp == 6:
            bank("sWIDTH sSOFT", [7, 23], 33, "Window")
            put("kLEVEL", 20.9, 66, "Insert")
            put("bSHIFT", 20.9, 86, "Detector")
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
        names = ["iIN", "iR-CV"] + (["iI", "iQ"] if a else []) + ["oUP", "oDOWN", "oBOTH"]
        if play or a:
            sockets(names, not play)
        else:
            short_stack(names)
        if play:
            put("kRANGE", 12, 21, "Coarse")
            put("kRATE", w-13, 21, "Carrier")
            bank("sBLEND sDEPTH", [13, w-13], 63, "Balance and rate CV")
            if b:
                put("sLOOP", w/2, 55, "Return")
        elif a:
            put("kRATE", 24, 20, "Carrier")
            put("kRANGE", 25, 43, "Coarse")
            bank("sBLEND sDEPTH", [18.1, 29.4], 76, "Balance and rate CV")
        else:
            x = 24 if b else 20.9
            put("kRATE", x, 66, "Carrier")
            put("kRANGE", x, 86, "Coarse")
            bank("sBLEND sDEPTH"+(" sLOOP" if b else ""),
                 [5.65, 17.5, 29.4] if b else [7, 23], 33, "Balance and rate CV")
        pairs = [["kRATE", "sBLEND"]] + ([["sLOOP", "sBLEND"]] if b else [])
        feed("iIN kRATE kRANGE"+(" iI iQ" if a else ""), "oUP oDOWN")
        paths += [["iR-CV", "sDEPTH", "path", "oUP"],
                  ["iIN", "path", "send", "sBLEND", "oBOTH"]]
        if b:
            paths.append(["iIN", "path", "send", "sLOOP", "path", "oUP"])
    elif n == 43:
        if play:
            sockets(["iIN", "iF-CV"] + (["iSPLIT"] if b else []) + ["oWET", "oMIX"], True)
            bank("sDRY sTAP2 sTAP4 sTAP6", [41, 54, 67, 80], 52, "Returns")
            put("sSWEEP", 24, 38, "All corners")
            put("kSPREAD", 24, 83, "Pair offsets")
            if a:
                put("tFLIP", 61, 91, "Polarity")
        else:
            bank("sDRY sTAP2 sTAP4 sTAP6", [5.9, 17.1, 28.3, 39.5], 35, "Returns")
            put("sSWEEP", 6, 85, "All corners")
            put("kSPREAD", 23.5, 67, "Pair offsets")
            if a:
                put("tFLIP", 38.5, 69, "Polarity")
            put("iF-CV", 22.4, 88, "Sources")
            if b:
                put("iSPLIT", 34.05, 88, "Sources")
            put("iIN", 16.6, 109, "Sources")
            put("oWET", 28.25, 109, "Sends")
            put("oMIX", 39.9, 109, "Sends")
        pairs = [["sTAP6", "sSWEEP"]]
        paths.append(["iIN", "sDRY", "path", "oMIX"])
        for tap in ("sTAP2", "sTAP4", "sTAP6"):
            source = "iSPLIT" if b and tap != "sTAP2" else "iIN"
            paths.append([source, "path", tap, "path", "oWET"])
        feed("sTAP2 sTAP4 sTAP6 iF-CV sSWEEP kSPREAD"+(" tFLIP" if a else ""), "oMIX")
    elif n == 44:
        if play:
            sockets(["iVOICE", "iCARR"] + (["iHOLD"] if b else []) + ["oENV", "oOUT"], True)
            bank("sBASS sLOWMID sHIMID sAIR", [22, 38, 54, 70], 39, "Source spectrum")
            put("kATTACK", 24, 84, "Response")
            put("kDECAY", 44, 84, "Response")
            put("bSHIFT", 69, 92, "Destination")
            if a:
                put("tFLIP", 58, 75, "Order")
        else:
            bank("sBASS sLOWMID sHIMID sAIR", [5.8 + j*(w-11.6)/3 for j in range(4)], 34, "Source spectrum")
            # Keep the middle words distinct without changing their type size.
            offsets.append(dict(control="sHIMID", dx=0.8, dy=21))
            inset = 9.2 if a else 10
            put("kATTACK", inset, 68, "Response")
            put("kDECAY", w-inset, 68, "Response")
            put("bSHIFT", 26.4 if b else w/2, 92 if a else 87.5 if b else 87, "Destination")
            if a:
                put("tFLIP", w/2, 74.5, "Order")
            if b:
                put("iHOLD", 11.55, 88, "Events")
                put("iVOICE", 5.25, 109, "Sources")
                put("iCARR", 17.9, 109, "Sources")
                put("oENV", 28.213, 109, "Sends")
                put("oOUT", w-6, 109, "Sends")
            else:
                sockets(["iVOICE", "iCARR", "oENV", "oOUT"], False)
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
            bank("sUP sDOWN sRASP", [5.65, 18.1, 29.5], 33, "Rise, fall and return")
            put("kGAIN", 24, 64, "Target")
            if a:
                put("tLOCK", 8, 64, "Link")
            if b:
                put("oSIGN", 5.1, 64, "Limit")
            put("iU-CV", 5.1, 81, "Rise limit", dx=5.8 if b else 0)
            put("iD-CV", 18.9, 81, "Fall limit")
            put("iIN", 5.1, 96, "Target", dx=3.7)
            put("oMIX", 18.9, 96, "Blend", dx=4.6)
            put("oROUND", 12, 111, "Tracker")
            put("oEDGES", 25.9, 111, "Residual")
        paths += [["iIN", "kGAIN", "path", "oROUND"], ["kGAIN", "path", "oEDGES"],
                  ["kGAIN", "path", "sRASP", "path", "oMIX"]]
        feed("sUP sDOWN iU-CV iD-CV", "oROUND")
        if a:
            feed("tLOCK sDOWN iD-CV", "oMIX")
        if b:
            feed("sUP iU-CV kGAIN", "oSIGN")
    return hp, pts, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(pts))
