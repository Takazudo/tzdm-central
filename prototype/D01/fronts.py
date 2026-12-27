"""Step memory. All coordinates are panel millimetres, measured from top left."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def path_map(n, variant):
    """Control paths for the contour artist. Intermediate names denote C01 blocks."""
    paths = []

    def route(starts, tail):
        for start in starts.split():
            paths.append([start, *tail.split()])

    if n == 1:
        for i in range(1, 5):
            route(f"sLV{i}", "path oCV")
            route(f"kLEN{i}", "time oENTER")
        route("iCLK", "time oWRAP")
        route("iCLK iRESET", "time path oCV")
        if variant == "A":
            route("tTIE1 tTIE2 tTIE3 tTIE4", "time oENTER")
        if variant == "B":
            route("iSTART", "time path oCV")
            route("tONCE", "time oDONE")
        pairs = [["kLEN2", "sLV2"], ["sLV2", "sLV3"]]
        if variant == "A":
            pairs.append(["sLV2", "tTIE2"])
        if variant == "B":
            pairs.append(["sLV4", "tONCE"])
    elif n == 2:
        for lane in "AB":
            route("iTRIG"+lane, "time oHIT")
            route("iTRIG"+lane, "time oWHO")
            for i in range(1, 4):
                route(f"s{lane}{i}", "path oCV")
                if variant == "B":
                    route(f"s{lane}{i}", "path oCV"+lane)
        route("iRESET", "time path oCV")
        route("kGLIDE", "path oCV")
        if variant == "A":
            route("kLOCK", "time oLOST")
        pairs = [["sA3", "sB1"], ["kGLIDE", "kLOCK" if variant == "A" else "sB1"]]
    elif n == 3:
        for i in range(1, 5):
            route("iIN", f"path oQ{i}")
            route(f"sTAP{i}", "path kLEVEL path oSUM")
        route("iCLK iCLEAR", "time path oSUM")
        if variant == "A":
            route("kRETURN", "path oQ1")
        if variant == "B":
            route("iFREEZE", "time oTHAW")
            route("iFREEZE", "time path oQ4")
        pairs = [["sTAP1", "sTAP4"], ["kLEVEL", "kRETURN" if variant == "A" else "sTAP4"]]
    elif n == 4:
        for i in range(1, 4):
            route("sSPAN", f"bINC{i} path oCV")
        route("sHOME", "path oCV")
        route("iRESET", "time path oCV")
        route("iCLK", "time oLAP")
        route("iCLK", "time path time oEDGE")
        if variant == "A":
            route("tREHOME", "time path oCV")
        if variant == "B":
            route("iADD", "path bDEPTH path oCV")
        pairs = [["bINC2", "bINC3"], ["bINC3", "bDEPTH" if variant == "B" else "sSPAN"]]
        if variant == "A":
            pairs.append(["sHOME", "tREHOME"])
    else:
        route("iSCAN bSHIFT kHYST", "path time oSTEP")
        route("iSCAN", "path time oTOP")
        route("sBAND1 sBAND2 sBAND3 sBAND4 sBAND5", "path oCV")
        if variant == "A":
            route("tFALL", "time path oCV")
        if variant == "B":
            route("iCLOCK", "time path oCV")
        pairs = [["sBAND4", "sBAND5"], ["bSHIFT", "sBAND5"]]
        if variant == "A":
            pairs.append(["tFALL", "bSHIFT"])
    return paths, pairs


def panel(key, play):
    n, v = int(key[1:4]), key[5:]
    points = []
    offsets = []

    def put(name, x, y, group, invert=False):
        points.append(dict(control=name, x=round(x, 3), y=y, rotation=180 if invert else 0, group=group))

    def row(names, y, left, right, group):
        names = names.split()
        for i, name in enumerate(names):
            put(name, left + i*(right-left)/(len(names)-1), y, group)

    def stack(names, x, y, step, group):
        for i, name in enumerate(names.split()):
            put(name, x, y+step*i, group)

    if key == "P001-A":
        hp = 16 if play else 11
        for i in range(4):
            x = 10.45 + 20*i if play else 9.1 + 12.42*i
            group = f"Source {i+1}"
            put(f"sLV{i+1}", x, 34 if play else 53, group, i%2)
            put(f"kLEN{i+1}", x, 67 if play else (91.5 if i%2 else 15), group)
            put(f"tTIE{i+1}", x, 89 if play else (24 if i%2 else 82), group)
            if not play and i%2 == 0:
                offsets.append(dict(control=f"tTIE{i+1}", dx=0, dy=7.7))
        inset = 6 if play else 5.4
        row("iCLK iRESET oCV oENTER oWRAP", 109 if play else 110, inset,
            widths.WIDTHS[hp]-inset, "Clock and events")
    elif key == "P001-B":
        hp = 17 if play else 10
        for i in range(4):
            x = 21 + 18.4*i if play else 8.45 + 11.2*i
            group = f"Cue {i+1}"
            put(f"sLV{i+1}", x, 40 if play else 52, group, i%2)
            dial = x if play else (9.15, 20.75, 30.85, 41.35)[i]
            put(f"kLEN{i+1}", dial, 78 if play else (82 if i%2 else 19), group)
        if play:
            put("tONCE", 6, 60, "Launch")
            row("iSTART iCLK iRESET oENTER oCV oWRAP oDONE", 107, 6, 80, "Cue transport")
        else:
            put("tONCE", 45.25, 19, "End mode")
            put("iSTART", 9.7, 96.5, "Launch")
            put("oDONE", 29.9, 96.5, "End cue")
            row("iCLK iRESET oCV oENTER oWRAP", 110.5, 5.05, 45.45, "Clock and events")
            for name in ("iRESET", "oENTER"):
                offsets.append(dict(control=name, dx=1.25, dy=-6.55))
    elif n == 1:
        hp = 16 if play else 10
        for i in range(4):
            x = 10.45+20*i if play else 8.45+11.2*i
            group = f"Position {i+1}"
            put(f"sLV{i+1}", x, 41 if play else 52, group, i%2)
            dial = x if play else max(9.15, min(41.35, x))
            put(f"kLEN{i+1}", dial, 79 if play else (86 if i%2 else 19), group)
        row("iCLK iRESET oCV oENTER oWRAP", 108, 5.05, widths.WIDTHS[hp]-5.05, "Clock and events")
    elif n == 2:
        hp = (21 if play else 16) if v=="B" else (19 if play else 14)
        w = widths.WIDTHS[hp]
        for i in range(3):
            x = 7.2 + 12.5*i if play else 5.8 + 11.3*i
            put(f"sA{i+1}", x, 56 if play else 49, "First phrase", i%2)
            put(f"sB{3-i}", w-x, 56 if play else 64, "Answer", i%2)
        if play:
            put("kGLIDE", w/2, 39 if v=="A" else 56, "Shared slide")
            if v=="A":
                put("kLOCK", w/2, 73, "Interruption")
        else:
            put("kGLIDE", 27 if v=="A" else w/2, 17, "Shared slide")
            if v=="A":
                put("kLOCK", 51, 17, "Interruption")
        names = {"Core":"iTRIGA iTRIGB iRESET oCV oHIT oWHO",
                 "A":"iTRIGA iTRIGB iRESET oCV oHIT oWHO oLOST",
                 "B":"iTRIGA iTRIGB iRESET oCVA oCVB oCV oHIT oWHO"}[v]
        if play:
            names = {"Core":"iTRIGA iRESET oHIT oCV oWHO iTRIGB",
                     "A":"iTRIGA iRESET oHIT oLOST oCV oWHO iTRIGB",
                     "B":"iTRIGA oCVA iRESET oHIT oCV oWHO oCVB iTRIGB"}[v]
        inset = 6 if play or v=="Core" else 5.08
        row(names, 105, inset, w-inset, "Requests and responses")
    elif n == 3:
        count = 5 if v=="B" else 4
        hp = (16 if play else 12) if count==5 else (15 if play else 10)
        w = widths.WIDTHS[hp]
        if play:
            # Keep an input side and fan out the taps under their own weights.
            put("iIN", 6, 25, "Write")
            put("iCLK", 6, 48, "Transfer")
            put("iCLEAR", 6, 80, "Transfer")
            for name in ["iCLK", "iCLEAR"] + (["iFREEZE"] if v=="B" else []):
                offsets.append(dict(control=name, dx=8, dy=-5))
            if v=="B":
                put("iFREEZE", 6, 105, "Back pair")
                put("oTHAW", w-5.2, 105, "Back pair")
            put("oSUM", 34, 105, "Mean")
            put("kLEVEL", 30, 18, "Mean")
            if v=="A":
                put("kRETURN", w-11, 18, "Feedback")
            for i in range(4):
                x = 27+14*i
                put(f"sTAP{i+1}", x, 51, f"Tap {i+1}", i%2)
                put(f"oQ{i+1}", x, 86, f"Tap {i+1}")
        else:
            pitch = (w-16.15)/(count-1)
            for i in range(4):
                x = 10.5+i*pitch
                put(f"sTAP{i+1}", x, 52, f"Tap {i+1}", i%2)
                put(f"oQ{i+1}", x, 107, f"Tap {i+1}")
            if v=="B":
                put("oTHAW", w-5.65, 107, "Resume")
                offsets.append(dict(control="oTHAW", dx=1, dy=-6.55))
            put("kLEVEL", w/2 if v!="A" else w-11, 18, "Mean")
            if v=="A":
                put("kRETURN", 11, 18, "Feedback")
            names = "iIN iCLK iCLEAR iFREEZE oSUM" if v=="B" else "iIN iCLK iCLEAR oSUM"
            row(names, 85, 5.5, w-11.5, "Source, timing and mix")
    elif n == 4:
        hp = (13 if v=="B" else 12) if play else 8
        w = widths.WIDTHS[hp]
        if play:
            put("sHOME", 12, 39, "Origin")
            put("sSPAN", 29, 39, "Range", True)
            if v == "A":
                put("tREHOME", 49, 37, "Boundary action")
            row("bINC1 bINC2 bINC3", 78, 10, w-10, "Signed steps")
            if v=="B":
                put("bDEPTH", w-11, 38, "Second hand")
                row("iCLK iRESET oLAP oEDGE oCV iADD", 107, 6, w-6, "Clock and walk")
            else:
                row("iCLK iRESET oLAP oEDGE oCV", 107, 6, w-6, "Clock and walk")
        else:
            put("sHOME", 5.55, 36, "Origin")
            put("sSPAN", 16.65, 36, "Range", True)
            stack("bINC1 bINC2 bINC3", w-9.05, 17, 21, "Signed steps")
            if v=="B":
                put("bDEPTH", 17, 72, "Second hand")
                row("iCLK iRESET iADD", 91, 5.6, 29.2, "Clock and steering")
            else:
                if v == "A":
                    put("tREHOME", 12, 72, "Boundary action")
                row("iCLK iRESET", 90 if v == "A" else 81, 12, w-12, "Timing")
            row("oLAP oEDGE oCV", 108, 11.2 if v=="B" else 6, 35.2 if v=="B" else w-6, "Walk")
    else:
        hp = 16 if play else 12
        w = widths.WIDTHS[hp]
        for i in range(5):
            put(f"sBAND{i+1}", 6.3+i*(11.8 if play else 12), 51 if not play else 48, "Low to high", i%2)
        if v == "A" and play:
            stack("bSHIFT kHYST tFALL", w-10, 24, 27, "Scan adjustment")
        elif v == "A":
            put("tFALL", 7, 18, "Descending lookup")
            put("kHYST", 25, 17, "Release width")
            put("bSHIFT", 46, 17, "Scan offset")
        elif play:
            stack("bSHIFT kHYST", w-10, 32, 37, "Scan adjustment")
        else:
            put("bSHIFT", 40, 17, "Scan offset")
            put("kHYST", 17, 17, "Release width")
        names = "iSCAN iCLOCK oCV oSTEP oTOP" if v=="B" else "iSCAN oCV oSTEP oTOP"
        row(names, 102, 7, w-7, "Address and response")

    paths, pairs = path_map(n,v)
    return hp, points, dict(signal=paths, pairs=pairs, faders=adapter.tracks(points), offsets=offsets)
