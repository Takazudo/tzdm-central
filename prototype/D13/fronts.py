"""Hand centres in mm from the panel's upper left. Paths follow the C13 blocks."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play):
    model, version = key.split("-")
    a, b = version == "A", version == "B"
    parts, paths, offsets = [], [], []

    def put(ref, x, y, group, offset=0, inverted=False):
        parts.append(dict(control=ref, x=round(x, 3), y=y, group=group, rotation=180 if inverted else 0))
        if offset:
            offsets.append(dict(control=ref, dx=offset, dy=-6.55))

    def column(refs):
        for i, ref in enumerate(refs):
            put(ref, 5.5 if model == "P065" else 7, 20 + 88*i/(len(refs)-1), "Patch", (6.6 if model == "P065" else 6.7) if i else 0)

    def row(refs, start, pitch, y=108, stagger=0):
        for i, ref in enumerate(refs):
            put(ref, start+pitch*i, y-stagger*(i%2), "Patch")

    if model == "P061":
        hp = (12 if not b else 14) if play else (9 if a else 8)
        pairs = [["sPLAY", "sDECAY"], ["sPLAY", "kSENSE"]]
        ports = ["oPOS", "oUP", "oDOWN"]
        if a:
            ports.append("oLAST")
            paths += [["sPLAY", "path", "time", "path", "oLAST"], ["iCLEAR", "time", "path", "oLAST"]]
        if b:
            ports.append("oSTILL")
            paths += [[k, "path", "time", "path", "oSTILL"] for k in ("sPLAY", "kDWELL")]
            pairs.append(["sPLAY", "kDWELL"])
        if play:
            column((["iCLEAR"] if a else []) + ports)
            put("kSENSE", 28, 21, "Response")
            put("bBIAS", 28, 43, "Response")
            put("sDECAY", 28, 84, "Response")
            put("sPLAY", 60 if b else 51, 61, "Stroke")
            if b:
                put("kDWELL", 51, 20, "Rest")
        else:
            put("kSENSE", 17.8 if a else 10, 20, "Response")
            put("bBIAS", 36 if a else 30, 20, "Response")
            put("sDECAY", 17.8 if a else 10, 52, "Response")
            put("sPLAY", 36 if a else 30, 52, "Stroke")
            if a:
                put("iCLEAR", 6, 54, "Reset")
                offsets.append(dict(control="oPOS", dx=1.6, dy=-6.55))
            if b:
                put("kDWELL", 20, 82, "Rest")
            row(ports, 10.25 if a else 5.3 if b else 7, 9.9 if a or b else 13, stagger=3 if a or b else 0)
        paths.append(["sPLAY", "path", "oPOS"])
        for out in ("oUP", "oDOWN"):
            paths += [["sPLAY", "path", "kSENSE", "path", out], ["bBIAS", "path", out],
                      ["sDECAY", "path", out]]

    elif model == "P062":
        hp = (12 if b else 11) if play else (8 if b else 7)
        pairs = [["sLEFT", "sRIGHT"]]
        ports = ["oMID", "oGAP", "oLEAD"]
        if play:
            column(["iSHIFT"] + (["iRCV"] if b else []) + ports)
            left, right = 25, 46
            put("kWIDTH", 27 if a or b else 36, 98, "Interval")
            if a:
                put("tSIGN", 46, 98, "Interval")
            if b:
                put("bAMT", 49, 98, "Remote")
        else:
            left, right = (19, 33) if b else (15, 29)
            put("kWIDTH", 10 if b else 24, 21, "Interval")
            put("iSHIFT", 6, 86, "Transpose")
            if a:
                put("tSIGN", 7, 22, "Interval")
            if b:
                put("bAMT", 30, 21, "Remote")
                put("iRCV", 6, 47, "Remote")
                offsets.append(dict(control="iSHIFT", dx=6, dy=-6.55))
            if not b:
                offsets.append(dict(control="oMID", dx=4, dy=-6.55))
            row(ports, 11 if b else 8, 11.5 if b else 10.5)
        for ref, x in (("sLEFT", left), ("sRIGHT", right)):
            put(ref, x, 48 if play else 55, "Crossing")
        for ref in ["sLEFT", "sRIGHT"] + (["iRCV"] if b else []):
            source = [ref] + (["bAMT"] if ref == "iRCV" else []) + ["path"]
            paths.extend([source+["oMID"], source+["oLEAD"],
                          source+(["tSIGN"] if a else [])+["kWIDTH", "oGAP"]])
        paths.append(["iSHIFT", "path", "oMID"])

    elif model == "P063":
        hp = (20 if b else 13) if play else (14 if b else 8)
        pairs = [["sSCAN", "sOVER"]]
        outs = ["o"+letter for letter in "ABCD"]
        if play:
            put("iTRAVEL", 7, 23, "Remote")
            put("bDEPTH", 26, 23, "Remote")
            put("kSOFT", 48, 23, "Windows")
            put("sOVER", 25, 65, "Windows")
            put("sSCAN", 47, 65, "Sweep", inverted=b)
            if a:
                put("tWRAP", 59, 44, "Return")
            if b:
                levels = [59, 71, 83, 95]
                row(outs, 59, 12)
            else:
                row(outs, 16, 14)
        else:
            put("bDEPTH", 10, 21, "Remote")
            put("kSOFT", 30, 21, "Windows")
            if b:
                put("iTRAVEL", 7, 108, "Remote")
                levels = [30, 41.5, 53, 64.5]
                row(outs, 30, 11.5)
                scan, over = 6, 18
            else:
                put("iTRAVEL", 6, 80, "Remote")
                if a:
                    put("tWRAP", 7, 46, "Return")
                row(outs, 5.3, 9.9, stagger=3)
                offsets.append(dict(control="oA", dx=4.5, dy=-6.55))
                scan, over = 33, 18
            put("sSCAN", scan, 56, "Sweep")
            put("sOVER", over, 56, "Windows", inverted=b)
        if b:
            pairs.append(["sSCAN", "sLD"])
            for j, x in enumerate(levels):
                put("sL"+"ABCD"[j], x, 58 if play else 56, "Accents", inverted=bool(j%2))
        for out in outs:
            tail = (["sL"+out[1]] if b else ["tWRAP"] if a and out == "oA" else [])+[out]
            for source in (["sSCAN"], ["iTRAVEL", "bDEPTH"], ["sOVER"], ["kSOFT"]):
                paths.append(source+["path"]+tail)

    elif model == "P064":
        hp = (14 if b else 12) if play else (9 if b else 8)
        pairs = [["bXA", "bYB"], ["sAMOUNT", "sBASE" if b else "kROUND"]]
        if play:
            column(["iX", "iY", "oPROD", "oMASK"])
            put("bXA", 27, 23, "First factor")
            put("bYB", 27, 46, "Second factor")
            put("kROUND", 27, 96 if a else 79, "Shape")
            put("sAMOUNT", 49, 61, "Product")
            if a:
                put("tSQUARE", 27, 70, "Operand")
            if b:
                put("sBASE", 64, 61, "Dry")
        else:
            put("bXA", 10, 20, "First factor")
            put("bYB", 34 if b else 30, 20, "Second factor")
            put("kROUND", 10, 58, "Shape")
            put("sAMOUNT", 26 if b else 30, 56, "Product")
            if a:
                put("tSQUARE", 10, 82, "Operand")
            if b:
                put("sBASE", 39, 56, "Dry", inverted=True)
            row(["iX", "iY", "oPROD", "oMASK"], 6 if b else 5.3, 11 if b else 9.9, stagger=0 if b else 3)
        for source, bias in (("iX", "bXA"), ("iY", "bYB")):
            for out in ("oPROD", "oMASK"):
                paths.append([source, "path", "kROUND", "sAMOUNT", "path", out])
                paths.append([bias, "path", "kROUND", "sAMOUNT", "path", out])
            if a:
                paths.append([source, "path", "tSQUARE", "path", "kROUND", "sAMOUNT", "path", "oPROD"])
        if b:
            paths.append(["iX", "sBASE", "path", "oPROD"])

    else:
        assert model == "P065"
        hp = 10 if play else 6
        pairs = [["sAXIS", "bFINE"]]
        ports = ["iNOTE", "iROOT"] + (["iSET"] if a else []) + ["oUP", "oDOWN"]
        if play:
            row(ports, 5.4 if a else 7, 9.9 if a else 12, stagger=3 if a else 0)
            put("kRANGE", 12, 21, "Span")
            put("bFINE", 12, 55, "Tuning")
            put("sAXIS", 39, 53, "Pivot")
            if b:
                put("tPAIR", 12, 80, "Motion")
        else:
            column(ports)
            x = 20.5
            put("kRANGE", x, 20, "Span")
            put("bFINE", x, 108, "Tuning")
            put("sAXIS", x, 71 if b else 61, "Pivot")
            if b:
                put("tPAIR", x, 40, "Motion")
        for source in (["iNOTE"], ["iROOT"], ["kRANGE", "sAXIS"], ["bFINE"]):
            paths.append(source+["path"]+(["tPAIR"] if b else [])+["oDOWN"])
        paths += [[ref, "path", "oUP"] for ref in ("iNOTE", "iROOT")]
        if a:
            paths.append(["iSET", "time", "path", "oDOWN"])

    return hp, parts, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
