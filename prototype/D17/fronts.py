"""D17 playing surfaces. Coordinates in mm from the top left."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def routes(n, v):
    """Directed influences, including alternative states, for the contour master."""
    paths = []
    def trace(*steps):
        paths.append(list(steps))

    if n == 81:
        for i, letter in enumerate("ABC", 1):
            source, level, out = f"iIN{i}", "s"+letter, f"oDIF{i}"
            trace(source, level, "path", out)
            trace(level, "path", "oAVG")
            trace(level, "path", "kTRIM", "sREJECT", "path", out)
        if v == "A":
            trace("iREF", "kTRIM")
        if v == "B":
            trace("tOMIT", "time", "path", "oAVG")
    if n == 82:
        for side, out in (("iL","oLEFT"), ("iR","oRIGHT")):
            trace(side, "path", "bLEAN", "path", out)
            trace("tMONO", "time", "path", out)
            trace(side, "path", "sBASS", "path", "kTRIM")
            trace(side, "path", "sAIR", "path", "kTRIM")
            trace("kTRIM", "path", out)
            trace("iWIDTH", "path", out)
        for control in ("sBASS", "sAIR"):
            trace("kSPLIT", "path", control)
        trace("kTRIM", "path", "oSIDE")
        trace("iWIDTH", "path", "oSIDE")
        if v == "A":
            trace("iSIDEIN", "sAIR")
        if v == "B":
            trace("tCROSS", "time", "path", "sAIR")
    if n == 83:
        for i, lane in enumerate("AB", 1):
            trim, fx = "k"+lane+"LEV", "sFX"+lane
            trace("iIN", "kSEND", "path", trim, f"oSEND{i}")
            trace("iRET"+lane, "path", fx, "path", "oSUM")
            trace("tINV"+lane, "time", "path", fx)
        trace("iIN", "sDRY", "path", "oSUM")
        if v == "A":
            trace("iRETA", "kSEND", "path", "kBLEV", "oSEND2")
            trace("tORDER", "time", "path", "kBLEV")
        if v == "B":
            trace("iDUCK", "path", "oSUM")
    if n == 84:
        trace("iORBIT", "bDEPTH", "path", "kCURVE")
        trace("sANGLE", "path", "kCURVE")
        trace("iIN", "sSPILL")
        if v == "A":
            trace("iREAR", "sSPILL")
        for corner in ("oNW", "oNE", "oSE", "oSW"):
            for control in ("iIN", "sSPILL", "kCURVE"):
                trace(control, "path", corner)
        if v == "B":
            for out in ("oL", "oR"):
                trace("tFOLD", "path", out)
                trace("kCURVE", "path", out)
    if n == 85:
        for lane in "ABC":
            trace("iIN"+lane, "s"+lane, "path", "hands", "oSUM")
            trace("iKEY"+lane, "path", "time", "hands", "oBUSY")
            trace("iKEY"+lane, "path", "time", "path", "hands", "oSUM")
            if v == "B":
                trace("s"+lane, "path", "hands", "oREST")
        trace("kHOLD", "path", "time", "hands", "oBUSY")
        for out in ["oSUM"] + (["oREST"] if v == "B" else []):
            trace("tORDER", "time", "path", "hands", out)
            for control in ("sBED", "kFADE"):
                trace(control, "path", "hands", out)
        if v == "A":
            trace("iLOCK", "time", "hands", "oBUSY")
            trace("iLOCK", "time", "path", "hands", "oSUM")
    return paths


def arrange(key, play):
    study, v = key.split("-")
    n, a, b = int(study[1:]), v == "A", v == "B"
    parts, offsets = [], []

    def put(group, key, x, y, reverse=False, label=None):
        parts.append(dict(control=key, x=x, y=y, group=group, rotation=180 if reverse else 0))
        if label:
            offsets.append(dict(control=key, dx=label[0], dy=label[1]))

    def bank(names, xs, y):
        for j, (name, x) in enumerate(zip(names, xs, strict=True)):
            put(name, "s"+name, x, y, j % 2)

    def ports(names, xs, y, group):
        for name, x in zip(names, xs, strict=True):
            if name:
                put(group, name, x, y)

    def rail(left, right):
        # Park the names beside the leads, away from the cable axes.
        for column, names in enumerate((left, right)):
            for j, name in enumerate(names):
                if name:
                    put("patch "+str(j+1), name, 6+20*column, 22+22*j, label=(10,0))

    if n == 81:
        pairs = [["sC","sREJECT"], ["sREJECT","kTRIM"]]
        if play:
            hp = 20
            rail(["iIN1","iIN2","iIN3","iREF" if a else None], ["oDIF1","oDIF2","oDIF3","oAVG"])
            bank(["A","B","C"], [42,57,72], 52)
            put("subtraction", "sREJECT", 91, 76)
            put("subtraction", "kTRIM", 91, 27)
            if b:
                put("mean", "tOMIT", 71, 96)
        else:
            hp = 11 if a else 10
            bank(["A","B","C","REJECT"], [6,18,30,47 if a else 44], 34)
            put("subtraction", "kTRIM", 44 if a else 40, 66)
            if b:
                put("mean", "tOMIT", 23, 68)
            ports(["iIN1","iIN2","iIN3","iREF" if a else "oAVG"], [6,18,30,42], 88, "sources and reference")
            ports(["oDIF1","oDIF2","oDIF3","oAVG" if a else None], [12,24,36,48], 109, "listen")
    if n == 82:
        pairs = [["sBASS","sAIR"], ["tMONO","bLEAN"], ["sAIR","kSPLIT"]]
        if play:
            hp = 17
            rail(["iL","iR","iWIDTH","iSIDEIN" if a else None], ["oLEFT","oRIGHT","oSIDE"])
            bank(["BASS","AIR"], [43,76], 42)
            put("bands", "kSPLIT", 59.5, 40)
            put("spread", "kTRIM", 44, 84)
            put("monitor", "bLEAN", 64, 84)
            put("monitor", "tMONO", 78, 102)
            if b:
                put("bands", "tCROSS", 45, 105)
        else:
            hp = 10 if a else 9
            bank(["BASS","AIR"], [6,18], 34)
            put("bands", "kSPLIT", 34, 20)
            put("monitor", "tMONO", 28.82 if b else 34, 43)
            put("spread", "kTRIM", 11, 68)
            put("monitor", "bLEAN", 32, 68)
            if b:
                put("bands", "tCROSS", 39.82, 43)
            ports(["iL","iR","iWIDTH","iSIDEIN" if a else None], [6,19,32,45], 90, "input")
            ports(["oLEFT","oRIGHT","oSIDE"], [12.5,25.5,38.5], 110, "decode")
    if n == 83:
        pairs = [["tINVA","kALEV"], ["sFXA","sFXB"], ["tINVB","kBLEV"]]
        if play:
            hp = 20
            rail(["iRETA","iRETB","iIN","iDUCK" if b else None], ["oSEND1","oSEND2","oSUM"])
            bank(["FXA","FXB","DRY"], [46,65,91], 39)
            for x, lane in [(46,"A"),(65,"B")]:
                put(lane, "tINV"+lane, x, 74)
                put(lane, "k"+lane+"LEV", x, 99)
            put("drive", "kSEND", 91, 99)
            if a:
                put("drive", "tORDER", 91, 74)
        else:
            hp = 11
            bank(["FXA","FXB","DRY"], [9.2,27.6,46], 32.5)
            for x, lane in [(9.2,"A"),(27.6,"B")]:
                put(lane, "tINV"+lane, x, 82)
                put(lane, "k"+lane+"LEV", x, 62.5)
            put("drive", "kSEND", 46, 62.5)
            if a:
                put("drive", "tORDER", 46, 82)
            ports(["iRETA","iRETB","iIN","iDUCK" if b else None], [6,20,34,48], 96, "returns and source")
            ports(["oSEND1","oSEND2","oSUM"], [13,27,41], 111, "sends and mix")
    if n == 84:
        pairs = [["sANGLE","oSW"], ["sANGLE","sSPILL"], ["sANGLE","bDEPTH"]]
        if play:
            hp = 14
            for j, name in enumerate(["iIN","iORBIT","iREAR" if a else None]):
                if name:
                    put("sources", name, 6, 19+20*j, label=(10,0))
            bank(["ANGLE","SPILL"], [42,61], 39)
            put("motion","bDEPTH",42,82)
            put("motion","kCURVE",61,82)
            ports(["oNW","oNE"], [12,27], 87, "north")
            put("south", "oSW", 12, 109, label=(5,-6.55))
            put("south", "oSE", 27, 109, label=(5,-6.55))
            if b:
                put("audition","tFOLD",23,60)
                ports(["oL","oR"], [42,61], 109, "audition")
        else:
            hp = 10 if b else 9 if a else 8
            bank(["ANGLE","SPILL"], [10,30], 33)
            put("motion","bDEPTH",10,66)
            put("motion","kCURVE",30,66)
            ports(["oNW","oNE","iORBIT","oL" if b else "iREAR" if a else None], [6,17.5,29,40], 89, "north and modulation")
            ports(["oSW","oSE","iIN","oR" if b else None], [11.75,23.25,34.75,45], 109, "south and source")
            if b:
                put("audition","tFOLD",44,66)
    if n == 85:
        pairs = [["sBED","tORDER"], ["sB","sC"], ["tORDER","kFADE"]]
        if play:
            hp = 20
            rail(["iINA","iINB","iINC","oSUM","oREST" if b else None], ["iKEYA","iKEYB","iKEYC","oBUSY","iLOCK" if a else None])
            bank(["A","B","C","BED"], [42,57,72,92], 42)
            put("tail","kHOLD",46,93)
            put("tail","kFADE",66,93)
            put("priority","tORDER",91,94)
        else:
            hp = 11 if a or b else 10
            bank(["A","B","C","BED"], [6,17.2,28.4,44], 34)
            put("tail","kHOLD",10,66)
            put("tail","kFADE",30,66)
            put("priority","tORDER",44,67)
            ports(["iINA","iINB","iINC","oBUSY","iLOCK" if a else "oREST" if b else None],
                  [5.4,16.6,27.8,39,50.2], 89, "programme and status")
            ports(["iKEYA","iKEYB","iKEYC","oSUM"], [11,22.2,33.4,44.6], 110, "requests and mix")
    return hp, parts, dict(signal=routes(n,v), pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
