"""Physical gestures and functional paths for the five timbre studies. Units are mm."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
evidence = import_module("prototype.panel-tools.evidence")
renderer = import_module("prototype.panel-tools.render")


def surface(key, layout):
    instrument, variant = key.split("-")
    compact = layout == "Compact"
    a, b = variant == "A", variant == "B"
    points, paths, pairs = [], [], []

    def group(name, *members):
        for part, x, y, *turn in members:
            points.append(dict(control=part, x=x, y=y, group=name, rotation=180 if turn else 0))

    def row(name, y, controls, xs):
        group(name, *((c, x, y) for c, x in zip(controls.split(), xs, strict=True)))

    def trace(*lines):
        paths.extend(line.split() for line in lines)

    def together(*lines):
        pairs.extend(line.split() for line in lines)

    if instrument == "P036":
        # Both taps precede the drawbars. ROOT takes the direct drive branch.
        for src in ("iIN", "iD-CV", "kDRIVE"):
            trace(f"{src} drive draw sROOT draw oOUT")
        for bar, tap in (("sH2", "oEVEN"), ("sH3", "oODD")):
            trace(f"kDRIVE drive multiply draw {tap}", f"iIN drive multiply draw {bar} draw oOUT")
            if b:
                trace(f"iX multiply draw {tap}", f"iX multiply draw {bar} draw oOUT")
        if a:
            trace("iIN drive multiply match tMATCH match drive draw sROOT")
        together("sH2 sH3", "sH3 kDRIVE")
        hp = 8 if compact else 10
        if compact:
            group("Partials", ("sROOT", 6, 34), ("sH2", 20.1, 34), ("sH3", 34.2, 34))
            group("Excitation", ("kDRIVE", 25, 69))
            if a:
                group("Level control", ("tMATCH", 9, 70))
            if b:
                group("Other voice", ("iX", 28, 90))
            row("Excitation", 90, "iIN iD-CV", [6, 17] if b else [13, 27])
            row("Mix and taps", 109, "oOUT oEVEN oODD", [11.5, 22.5, 34] if b else [6, 20.1, 34.2])
        else:
            group("Partials", ("sROOT", 6, 49), ("sH2", 20.1, 49), ("sH3", 34.2, 49))
            group("Excitation", ("kDRIVE", 41, 17.5), ("iIN", 12, 85), ("iD-CV", 25, 85))
            if a:
                group("Level control", ("tMATCH", 45, 55))
            if b:
                group("Other voice", ("iX", 45, 62))
            row("Mix and taps", 108, "oOUT oEVEN oODD", [6, 18.5, 32])

    elif instrument == "P037":
        for src in ["sLOW", "sHIGH", "iL-CV", "iH-CV", "bSHIFT"] + (["iLOCK"] if b else []):
            trace(f"{src} edges poles kSLOPE")
        route = "kSLOPE tORDER" if a else "kSLOPE"
        trace(f"iIN poles {route} oBAND", f"{route} poles subtract oREST", "iIN poles subtract oREST")
        if a:
            trace("iIN poles tORDER oBAND")
        together("sLOW sHIGH", "sHIGH bSHIFT")
        hp = (9 if b else 8) if compact else 11
        if compact:
            row("Pass edges", 34, "sLOW sHIGH", [9, 31])
            if a:
                group("Pass or outside", ("tORDER", 20, 32))
            row("Shape and translate", 69, "kSLOPE bSHIFT", [10, 30])
            row("Modulation", 90, "iL-CV iH-CV", [6, 32] if b else [10.5, 28])
            if b:
                group("Capture both", ("iLOCK", 19, 90))
            row("Sound", 109, "iIN oBAND oREST", [12.5, 25.5, 39] if b else [5.5, 20, 34.5])
        else:
            row("Pass edges", 37, "sLOW sHIGH", [7, 24])
            group("Shape and translate", ("kSLOPE", 44, 24), ("bSHIFT", 44, 55))
            if a:
                group("Pass or outside", ("tORDER", 44, 82))
            if b:
                group("Capture both", ("iLOCK", 41, 82))
            row("Modulation", 79, "iL-CV iH-CV", [7, 24])
            row("Sound", 109, "iIN oBAND oREST", [14, 31, 49])

    elif instrument == "P038":
        trace("iIN kBREATH source tract voice oVOICE", "kBREATH source tract voice oHIGH")
        for src in ("sF1", "sF2", "sF3", "sWIDTH", "bSIZE", "iSCALE"):
            trace(f"{src} pitch tract voice oVOICE")
        trace("sF3 pitch tract voice oHIGH")
        if a:
            trace("kBREATH source notch sNASAL notch tract voice oVOICE")
            together("sF2 sNASAL")
        if b:
            trace("iWHISP source tract voice oVOICE", "iWHISP source tract voice oHIGH")
        together("sWIDTH bSIZE", "sF2 sF3")
        hp = (12 if a else 10) if compact else (15 if a else 13)
        if compact:
            group("Peaks", ("sF1", 6, 34), ("sF2", 17.5, 34, 180), ("sF3", 29, 34))
            x = 54 if a else 44
            group("All bands", ("sWIDTH", x, 43), ("bSIZE", x-4, 77))
            group("Source", ("kBREATH", 12, 70))
            if a:
                group("Middle cut", ("sNASAL", 41, 43))
            if b:
                group("Air gate", ("iWHISP", 25, 88))
            row("Source and pitch", 108, "iIN iSCALE", [6, 18])
            row("Mean and solo", 108, "oVOICE oHIGH", [x-12, x])
        else:
            row("Peaks", 37, "sF1 sF2 sF3", [8, 23, 38])
            group("All bands", ("sWIDTH", 58, 68), ("bSIZE", 56, 23))
            group("Source", ("kBREATH", 32, 78))
            if a:
                group("Middle cut", ("sNASAL", 70, 43))
            if b:
                group("Air gate", ("iWHISP", 10, 78))
            row("Source and pitch", 109, "iIN iSCALE", [16, 29])
            row("Mean and solo", 109, "oVOICE oHIGH", [45, 58])

    elif instrument == "P039":
        read = "dac tCODE" if a else "dac error"
        for src in ("iIN kDRIVE", "sSTEP", "iS-CV", "bBIAS"):
            trace(f"{src} span compare {read} oSTAIR")
        trace("iIN span error oERROR", "iIN sBLEND oMIX",
              f"kDRIVE span compare {read} sBLEND oMIX")
        if a:
            trace("tCODE dac error oERROR")
        else:
            trace("kDRIVE span compare dac error oERROR")
        if b:
            trace("iCLOCK dac error oSTAIR")
        together("sSTEP bBIAS", "sSTEP sBLEND")
        hp = (9 if b else 8) if compact else 11
        if compact:
            group("Thresholds", ("sSTEP", 9, 34), ("bBIAS", 10, 69), ("kDRIVE", 30, 69))
            group("Wet level", ("sBLEND", 31, 34))
            if a:
                group("Step signs", ("tCODE", 20, 35))
            row("Excitation", 90, "iIN iS-CV", [19.6, 6] if b else [27, 13])
            if b:
                group("Sample", ("iCLOCK", 33, 90))
            row("Code, loss and wet", 109, "oSTAIR oERROR oMIX", [12.8, 26.3, 39.5] if b else [6, 20, 34])
        else:
            group("Thresholds", ("sSTEP", 8, 40), ("bBIAS", 26, 48), ("kDRIVE", 26, 21))
            group("Wet level", ("sBLEND", 47, 40))
            if a:
                group("Step signs", ("tCODE", 44, 81))
            row("Excitation", 81, "iS-CV iIN", [8, 26])
            if b:
                group("Sample", ("iCLOCK", 44, 81))
            row("Code, loss and wet", 108, "oSTAIR oERROR oMIX", [15, 33, 50])

    elif instrument == "P040":
        for src in ("iIN", "sDRIVE", "iD-CV", "bOFFSET"):
            trace(f"{src} push knee kKNEE", f"{src} push residual oCUT")
        for dst in ("oCLIP", "oCUT"):
            trace(f"kKNEE knee shave residual {dst}", f"sTOP limits shave residual {dst}",
                  f"sBOTTOM limits shave residual {dst}")
        if a:
            trace("tLINK limits shave residual oCLIP", "sBOTTOM limits residual oCLIP")
        if b:
            trace("iRETURN sADD residual oCLIP")
            together("sADD sDRIVE")
        together("sTOP sBOTTOM", "sBOTTOM sDRIVE", "sDRIVE kKNEE")
        hp = (10 if b else 8) if compact else (14 if b else 11)
        if compact:
            group("Stops", ("sTOP", 6, 34), ("sBOTTOM", 18, 34, 180))
            group("Push and round", ("sDRIVE", 33, 38), ("kKNEE", 30, 72), ("bOFFSET", 10, 72))
            if a:
                group("Stop mode", ("tLINK", 20, 90))
            if b:
                group("Reinsert", ("sADD", 44.5, 34), ("iRETURN", 44, 90))
            row("Feed", 91, "iIN iD-CV", [7, 33])
            row("Kept and removed", 110, "oCLIP oCUT", [14, 26])
        else:
            row("Stops", 34, "sTOP sBOTTOM", [9, 25])
            group("Push and round", ("sDRIVE", 46, 65), ("kKNEE", 45, 21), ("bOFFSET", 25, 69))
            if a:
                group("Stop mode", ("tLINK", 8, 71))
            if b:
                group("Reinsert", ("sADD", 63, 65), ("iRETURN", 63, 108))
            row("Feed", 90, "iIN iD-CV", [8, 25])
            row("Kept and removed", 108, "oCLIP oCUT", [16, 39])
    else:
        raise ValueError(key)
    if not compact and instrument in ("P037", "P040"):
        # Close horizontal gaps in the side-control studies, preserving vertical hierarchy.
        target = 9 if instrument == "P037" else (11 if b else 10)
        ratio = widths.WIDTHS[target] / widths.WIDTHS[hp]
        points = [dict(p, x=round(p["x"]*ratio, 3)) for p in points]
        hp = target
        for point in points:
            if point["control"] in ("sHIGH", "sBOTTOM"):
                point["rotation"] = 180
    # Audio tracks have explicit low and high terminals in the circuit.
    # Only position tracks may turn over to alternate beside them.
    for point in points:
        if key == "P038-A" and (point["control"] == "sWIDTH" or
                                 compact and point["control"] in ("sF1", "sF2", "sF3")):
            point["rotation"] = 180 - point["rotation"]
        if key == "P040-B" and point["control"] == "sDRIVE":
            point["rotation"] = 180
    return hp, points, dict(signal=paths, pairs=pairs, faders=adapter.tracks(points), offsets=[])
