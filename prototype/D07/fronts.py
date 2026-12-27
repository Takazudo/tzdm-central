"""Proposed control centres in mm, positive y down. All paths follow C07."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play):
    model, variant = key.split("-")
    a, b = variant == "A", variant == "B"
    points, offsets, paths, pairs = [], [], [], []

    def put(ref, x, y, group, inverted=False, dx=0):
        points.append(dict(control=ref, x=round(x, 3), y=round(y, 3),
                           group=group, rotation=180 if inverted else 0))
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=-6.55))

    def sockets(refs, axes, y):
        for ref, x in zip(refs.split(), axes, strict=True):
            put(ref, x, y, "Send" if ref.startswith("o") else "Patch")

    def column(refs):
        names = refs.split()
        for j, ref in enumerate(names):
            put(ref, 6.5, 18 + 92*j/(len(names)-1), "Send" if ref.startswith("o") else "Patch",
                dx=0 if not j else 8 if ref in ("iFOLLOW", "iSOURCE") else 7)

    def tune(x, x2, y, y2):
        put("kFREQ", x, y, "Pitch")
        put("bTUNE", x2, y2, "Pitch")

    def trace(*routes):
        paths.extend(route.split() for route in routes)

    if model == "P031":
        hp = (12, 19 if b else 17)[play]
        ports = "iPITCH iEXT " + ("iSTART " if a else "iCV " if b else "") + "oMIX oLOW"
        if play:
            column(ports)
            tune(30, 51, 90, 90)
            put("sDRY", 78, 37, "Source")
            if b:
                put("sCHOP", 87, 89, "Lower gate")
        else:
            if b:
                put("iCV", 24, 91, "Lower gate")
                sockets("iPITCH iEXT oMIX oLOW", [6, 17, 31, 42.5], 108)
            else:
                sockets(ports, [6, 17, 28, 39, 50] if a else [7, 19, 39, 52], 108)
            tune(13, 35, 74, 74)
            put("sDRY", 54.6, 40 if b else 46, "Source")
            if b:
                put("sCHOP", 54.6, 90, "Lower gate")
        for i, d in enumerate("2357"):
            ref = "sDIV"+d
            put(ref, 23+13*i if play else 6+11.5*i, 45 if play else 35, "Registers", i % 2)
            trace(f"{ref} path oMIX")
            if i > 1:
                trace(f"{ref} path oLOW")
        pairs = [["sDIV3", "sDIV5"]]
        trace("iPITCH kFREQ bTUNE path hands time path oMIX", "iEXT time path oLOW", "sDRY path oMIX")
        if a:
            trace("iSTART time path oMIX")
        if b:
            trace("iCV sCHOP path oLOW", "sCHOP path oMIX")
            pairs.append(["sCHOP", "sDIV7"])

    elif model == "P032":
        hp = (9 if b else 7, 11)[play]
        w = widths.WIDTHS[hp]
        if play:
            column("iPITCH iMOVE "+("iFOLLOW " if b else "")+"oSIN oCOS oTURN"+(" oPROD" if b else ""))
            tune(26, 46, 21, 21)
            put("sANGLE", 24, 64, "Arc")
            put("sDEPTH", 46, 83, "Excursion")
            if a:
                put("tHALF", 46, 44, "Quadrant")
        else:
            tune(9.2, w-9.2, 17, 25 if not b else 17)
            put("sANGLE", 7, 51, "Arc")
            put("sDEPTH", w-7, 57 if not b else 51, "Excursion")
            if a:
                put("tHALF", w/2, 53, "Quadrant")
            if b:
                sockets("iPITCH iMOVE iFOLLOW", [11.3, 22.66, 34], 90)
                sockets("oSIN oCOS oTURN oPROD", [5.6, 17, 28.32, 39.72], 110)
            else:
                sockets("iPITCH iMOVE", [w*.32, w*.68], 90)
                sockets("oSIN oCOS oTURN", [5.5, w/2, w-5.5], 110)
        pairs = [["sANGLE", "sDEPTH"]]
        trace("iPITCH kFREQ bTUNE path oSIN", "bTUNE path oCOS", "iMOVE sDEPTH sANGLE path oTURN")
        if a:
            trace("tHALF time path oSIN", "tHALF time path oCOS", "tHALF time path oTURN")
        if b:
            trace("iFOLLOW path oPROD", "sANGLE path oPROD")

    elif model == "P033":
        hp = (8 if b else 7, 12)[play]
        if play:
            column("iS-CV iR-CV "+("iSOURCE " if a else "")+"oTICKS oGRAIN")
            put("sSPARKS", 23, 46, "Detector")
            put("sREST", 36, 46, "Quiet", True)
            put("sWIDTH", 54, 77, "Burst")
            put("kCOLOR", 51, 32, "Burst")
            if b:
                put("kPAIR", 31, 91, "Second burst")
        else:
            put("sSPARKS", 5.9, 34, "Detector")
            put("sREST", 17.4, 34, "Quiet", True)
            put("sWIDTH", 34 if b else 29, 38, "Burst")
            put("kCOLOR", 30 if b else 22.66, 71, "Burst")
            if b:
                put("kPAIR", 10, 71, "Second burst")
            if a:
                sockets("iS-CV iR-CV iSOURCE", [5.08, 17.16, 30.08], 91)
                sockets("oTICKS oGRAIN", [11.12, 23.62], 110)
            else:
                sockets("iS-CV iR-CV", [6, 23], 91)
                sockets("oTICKS oGRAIN", [13.5, 30], 110)
        pairs = [["sREST", "kCOLOR"]]
        trace("iS-CV sSPARKS path time oTICKS", "iR-CV sREST path time oTICKS",
              "sWIDTH time path oGRAIN", "kCOLOR path oGRAIN", "sWIDTH time oTICKS")
        if a:
            trace("iSOURCE path time oTICKS")
        if b:
            trace("kPAIR time oTICKS", "kPAIR time path oGRAIN")

    elif model == "P034":
        hp = (8, 12)[play]
        if play:
            column("iB-CV iG-CV "+("iALT " if a else "")+"oRAW oDIFF"+(" oSUM" if b else ""))
            put("kBASE", 27, 20, "Carriers")
            put("kGAP", 50, 20, "Carriers")
            put("bTRIM", 50, 45, "Null")
            put("sLEAK", 26, 72, "Spill")
            put("sDRIVE", 50, 85, "Multiplier")
        else:
            put("kBASE", 10, 18, "Carriers")
            put("kGAP", 30.3, 18, "Carriers")
            put("bTRIM", 20.15, 72, "Null")
            put("sLEAK", 6, 51, "Spill")
            put("sDRIVE", 34.3, 51, "Multiplier")
            if a:
                sockets("iB-CV iG-CV iALT", [6, 20.15, 34.3], 91)
                sockets("oRAW oDIFF", [13, 27.3], 110)
            else:
                sockets("iB-CV iG-CV", [13, 27.3], 91)
                sockets("oRAW oDIFF"+(" oSUM" if b else ""), [6, 20.15, 34.3] if b else [6, 34.3], 110)
        pairs = [["kGAP", "bTRIM"], ["sLEAK", "sDRIVE"]]
        trace("iB-CV kBASE path oRAW", "iG-CV kGAP bTRIM path oRAW",
              "sDRIVE path oRAW", "sDRIVE path oDIFF", "sLEAK path oDIFF")
        if a:
            trace("iALT sDRIVE path oRAW", "iALT sLEAK path oDIFF")
        if b:
            trace("sDRIVE path oSUM")

    else:
        assert model == "P035"
        hp = (9, 14)[play]
        if play:
            column("iPITCH iMOD iI-CV "+("iFREEZE " if b else "")+"oFULL oREV oSIGN")
            tune(28, 49, 20, 20)
            put("tAC", 64, 25, "Coupling")
            put("sINDEX", 25, 66, "Turn")
            put("bBIAS", 44, 55, "Turn")
            put("sBACK", 63, 83, "Reverse")
            if a:
                put("bBAL", 44, 97, "Feedback")
        else:
            tune(9.4, 26.2, 17, 25.2)
            put("tAC", 40.4, 17, "Coupling")
            put("sINDEX", 7, 54, "Turn")
            put("bBIAS", 22.66, 50 if a else 55, "Turn")
            put("sBACK", 38.32, 54, "Reverse")
            if a:
                put("bBAL", 22.66, 71, "Feedback")
            sockets("iPITCH iMOD iI-CV"+(" iFREEZE" if b else ""),
                    [5.5, 16.94, 28.38, 39.82] if b else [5.5, 16.94, 28.38], 91)
            sockets("oFULL oSIGN oREV", [11.22, 22.66, 34.1], 110)
        pairs = [["sINDEX", "bBIAS"], ["bBIAS", "sBACK"]]
        trace("iPITCH kFREQ bTUNE path oFULL", "iMOD path time oSIGN",
              "tAC time path oFULL", "iI-CV sINDEX path oFULL", "bBIAS path time oSIGN",
              "sBACK path oREV", "sINDEX path time path oREV")
        if a:
            trace("bBAL path oFULL", "bBAL path time oSIGN")
            pairs.append(["bBAL", "sBACK"])
        if b:
            trace("iFREEZE time path oFULL", "iFREEZE time path oREV")

    return hp, points, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(points))
