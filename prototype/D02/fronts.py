"""Panel coordinates in mm. Signal paths refer to the C02 blocks and physical controls."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def action(n, v):
    paths = []
    pairs = []

    def route(inputs, tail):
        paths.extend([[name, *tail.split()] for name in inputs.split()])

    def together(a, b):
        pairs.append([a, b])

    if n == 6:
        for i in range(1, 5):
            route("kSPAN", f"sNOTE{i} path oCV")
            if v == "A":
                route(f"sNOTE{i}", "path oOPP")
            if v == "B":
                route(f"iCV{i}", "path oCV")
        route("iCLK iRESET tDESC", "time path oCV")
        route("iCLK", "time oHIT")
        route("iCLK", "time oTOP")
        together("sNOTE2", "sNOTE3")
        together("kSPAN", "tDESC")
        if v == "A":
            route("tDESC", "time path oOPP")
            together("tDESC", "sNOTE4")
        if v == "B":
            route("tSOURCE", "time path oCV")
            together("tSOURCE", "sNOTE1")
    elif n == 7:
        route("iCLK", "time oBEAT")
        route("iCLK", "time oBAR")
        dest = "sLIVE oACC" if v == "B" else "oACC"
        for i in range(1, 5):
            route("iENV", f"path sGAIN{i} path " + dest)
        route("tHOLD iRESET iCLK", "time path " + dest)
        together("tHOLD", "sGAIN4")
        if v == "A":
            route("tWIDTH", "time path oACC")
            route("kTHRESH", "path time path oACC")
            together("tWIDTH", "kTHRESH")
        if v == "B":
            route("iENV", "sLIVE oACC")
            route("iENV", "oRAW")
            together("sLIVE", "sGAIN4")
    elif n == 8:
        for i in range(1, 5):
            route(f"kCUT{i}", "path time oLEAP")
            route(f"sV{i}", "path oCV")
            together(f"kCUT{i}", f"sV{i}")
        route("iPATH", "path time oLEAP")
        route("iCLK", "time oHIT")
        route("iRESET iCLK", "time path oCV")
        if v == "A":
            route("bBIAS sV1 sV2 sV3 sV4", "path time oLEAP")
            route("tSELF", "time path time oLEAP")
            together("bBIAS", "sV2")
        if v == "B":
            route("iRETURN iCLK", "time oHOME")
            route("iRETURN", "time oHIT")
            together("iRETURN", "sV1")
    elif n == 9:
        for i, name in enumerate(["sNOW", "sAGE1", "sAGE2", "sAGE3"]):
            route(name, "path oCV")
            route(f"tBIT{i}", "time oMATCH")
            together(name, f"tBIT{i}")
        route("iDATA iCLK iCLEAR", "time path oCV")
        route("iCLK", "time oMATCH")
        if v == "A":
            route("tINVERT", "time path oCV")
            together("tINVERT", "tBIT3")
        if v == "B":
            route("tBIT0 tBIT1 tBIT2 tBIT3", "time path oSCORE")
            route("kMIN", "path time oNEAR")
            together("kMIN", "tBIT2")
    else:
        for axis, bank in [("Y", "ROW"), ("X", "COL")]:
            route(f"i{axis}CLK", f"time path o{axis}CV")
            route(f"i{axis}CLK", "time oHOME")
            for i in range(1, 4):
                route("kRANGE", f"s{bank}{i} path o{axis}CV")
                route(f"s{bank}{i}", "path oSUM")
        route("iRESET", "time path oSUM")
        together("sROW3", "sCOL1")
        together("sROW2", "sCOL2")
        if v == "A":
            route("iDIAG", "time oMOVE")
            route("iDIAG", "time path oSUM")
            together("iDIAG", "sCOL1")
        if v == "B":
            route("kLIMIT", "path time oHIGH")
            together("kLIMIT", "sROW2")
    return paths, pairs


def panel(key, play):
    n, v = int(key[1:4]), key[5:]
    hp = {
        6: (10 if v == "B" else 9, 14 if v != "B" else 15),
        7: (12 if v == "B" else 9, 15 if v == "B" else 14),
        8: (14 if v == "A" else 11, 21 if v == "A" else 18),
        9: (10 if v == "B" else 9, 15 if v == "B" else 14),
        10: (14, 18),
    }[n][play]
    w = widths.WIDTHS[hp]
    points, offsets = [], []

    def put(name, x, y, group, flip=False):
        points.append(dict(control=name, x=round(x, 3), y=y, group=group, rotation=180 if flip else 0))

    def row(names, y, left, right, group):
        names = names.split()
        for i, name in enumerate(names):
            put(name, left + i*(right-left)/(len(names)-1), y, group)

    def left_bank(names):
        for i, name in enumerate(names.split()):
            put(name, 5.4, 22+i*23, "Incoming leads")
            if i:
                offsets.append(dict(control=name, dx=7.8, dy=-8.5 if n == 9 else -5.5))

    if n == 6:
        for i in range(4):
            x = (21+14.6*i if play else (7+12.1*i if v == "B" else 5.8+11.2*i))
            put(f"sNOTE{i+1}", x, 51 if play else 52, "Chord", i%2)
            if v == "B" and play:
                put(f"iCV{i+1}", x, 86, "External chord")
        put("kSPAN", 29 if play else 13, 18, "Tuning")
        put("tDESC", 58 if play else 40, 19, "Read direction")
        if v == "B":
            put("tSOURCE", 44 if play else 28, 19, "Bank choice")
        if play:
            left_bank("iCLK iRESET")
            row("oCV oOPP oHIT oTOP" if v == "A" else "oCV oHIT oTOP", 108, 14 if v == "B" else 18, w-6, "Voice and cues")
        elif v == "A":
            row("iCLK iRESET oHIT", 87, 5.4, 32.8, "Transport")
            row("oCV oOPP oTOP", 108, 12.25, 39.65, "Counterpoint")
        elif v == "B":
            row("iRESET oHIT oCV oTOP", 86, 10.1, 40.4, "Reset and rank")
            row("iCLK iCV1 iCV2 iCV3 iCV4", 108, 5.05, 45.45, "Clock and external chord")
        else:
            row("iCLK iRESET", 87, 13, 32, "Transport")
            row("oCV oHIT oTOP", 108, 5.8, 39.4, "Pitch and cues")
    elif n == 7:
        for i in range(4):
            x = 20+12.2*i if play else 5.7+11.3*i
            put(f"sGAIN{i+1}", x, 45 if play else 52, "Beat trims", i%2)
        put("tHOLD", 54 if play else 40, 79 if play else 19, "Bar memory")
        if v == "A":
            put("kTHRESH", 25 if play else 11, 79 if play else 18, "Articulation")
            put("tWIDTH", 41 if play else 26, 79 if play else 19, "Articulation")
        if v == "B":
            put("sLIVE", w-6, 49 if play else 42, "Blend")
            put("oRAW", w-6, 107 if play else 87, "Dry envelope")
        if play:
            left_bank("iENV iCLK iRESET")
            row("oACC oBEAT oBAR", 107, 18, 55, "Replay and clock")
        else:
            row("iENV iCLK iRESET", 87, 5.4, 32.8, "Write")
            row("oACC oBEAT oBAR", 107, 12.25, 39.65, "Read")
    elif n == 8:
        for i in range(4):
            x = (24+19*i if play else 9.1+12.42*i)
            lane = f"Departure {i+1}"
            put(f"kCUT{i+1}", x, 23 if play else 16+(i%2)*14, lane)
            put(f"sV{i+1}", x, 63 if play else 62, lane, i%2)
        if v == "A":
            put("tSELF", w-6, 51, "Branch source")
            put("bBIAS", w-9.1, 77, "Branch source")
        if play:
            left_bank("iPATH iCLK iRESET iRETURN" if v == "B" else "iPATH iCLK iRESET")
            row("oCV oHIT oLEAP oHOME" if v == "B" else "oCV oHIT oLEAP", 108, 23, w-9, "Arrival")
        elif v == "A":
            row("iCLK iRESET iPATH oCV oHIT oLEAP", 108, 6, 63.5, "Decision and result")
        else:
            row("iCLK iRESET iPATH iRETURN" if v == "B" else "iCLK iRESET",
                94, 5.3, 43.4 if v == "B" else 18, "Requests")
            if v == "Core":
                put("iPATH", 30.7, 94, "Branch source")
            row("oCV oHIT oLEAP oHOME" if v == "B" else "oCV oHIT oLEAP",
                110, 11.65, 49.75 if v == "B" else 37.05, "Arrivals")
    elif n == 9:
        for i, name in enumerate(("sNOW", "sAGE1", "sAGE2", "sAGE3")):
            x = 20+12.8*i if play else 5.7+11.3*i
            lane = f"Age {i}"
            put(name, x, 42 if play else 50, lane, i%2)
            put(f"tBIT{i}", x, 77 if play else 18, lane)
        if play:
            left_bank("iDATA iCLK iCLEAR")
            if v == "A":
                put("tINVERT", 58, 104, "Next gate")
            if v == "B":
                put("kMIN", 65, 94, "Tolerance")
            row("oCV oMATCH oSCORE oNEAR" if v == "B" else "oCV oMATCH",
                109, 18, 41 if v == "A" else (55 if v == "B" else w-6), "Readback")
        elif v == "B":
            put("kMIN", 41, 83, "Tolerance")
            row("iDATA iCLK", 85, 5.1, 15.25, "History")
            put("iCLEAR", 26.8, 85, "History")
            row("oCV oNEAR", 108, 10.4, 21, "Gate and weight")
            row("oMATCH oSCORE", 108, 33.9, 44.6, "Agreement")
        else:
            if v == "A":
                put("tINVERT", 39, 84, "Next gate")
            row("iDATA iCLK iCLEAR", 88, 5.2, 25.6, "History")
            row("oCV oMATCH", 108, 10.3, 34, "Readout")
    else:
        for i in range(3):
            x = 6.45+12*i if play else 5.7+11.2*i
            put(f"sROW{i+1}", x, 49, "Y transposition", i%2)
            put(f"sCOL{3-i}", w-x, 49 if play else 60, "X melody", (i+1)%2)
        put("kRANGE", w/2 if play else 35, 37 if play else 17, "Shared ceiling")
        if v == "B":
            put("kLIMIT", w/2 if play else 55, 66 if play else 17, "Gate threshold")
        if play:
            row("iYCLK oYCV", 90, 7, 26, "Y pair")
            row("iXCLK oXCV", 90, w-26, w-7, "X pair")
            row({"Core":"iRESET oSUM oHOME", "A":"iRESET iDIAG oSUM oMOVE oHOME",
                 "B":"iRESET oSUM oHIGH oHOME"}[v], 109, 19 if v == "A" else 16, w-(19 if v == "A" else 16), "Combined movement")
        else:
            if v == "B":
                put("iYCLK", 17, 93, "Y axis")
                put("iRESET", 29, 93, "Origin")
                put("iXCLK", 53, 93, "X axis")
            else:
                row("iYCLK iRESET iDIAG iXCLK" if v == "A" else "iYCLK iRESET iXCLK",
                    93, 17 if v == "A" else 19, 53 if v == "A" else 51, "Clock axes")
            row({"Core":"oYCV oHOME oSUM oXCV", "A":"oYCV oHOME oMOVE oSUM oXCV",
                 "B":"oYCV oHOME oHIGH oSUM oXCV"}[v], 110, 11, 59, "Grid readout")
    paths, pairs = action(n, v)
    return hp, points, dict(signal=paths, pairs=pairs, faders=adapter.tracks(points), offsets=offsets)
