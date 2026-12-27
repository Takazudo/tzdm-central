"""Proposed fronts. All positions in mm, with fixed openings and hand sizes."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play):
    name, variant = key.split("-")
    a, b = variant == "A", variant == "B"
    hp = {
        "P016": (8 if a or b else 7, 11),
        "P017": (10 if b else 9, 13),
        "P018": (9 if b else 7, 13 if b else 11),
        "P019": (8 if a or b else 7, 11 if a else 10),
        "P020": (9 if a or b else 8, 11 if b else 10),
    }[name][play]
    width = widths.WIDTHS[hp]
    parts, offsets, signal, pairs = [], [], [], []

    def put(ref, x, y, group, reverse=False, shift=0):
        parts.append(dict(control=ref, x=round(x, 3), y=y,
                          rotation=180 if reverse else 0, group=group))
        if shift:
            offsets.append(dict(control=ref, dx=shift, dy=-6.6))

    def bank(names, xs, y, groups):
        for i, (ref, x, group) in enumerate(zip(names, xs, groups, strict=True)):
            put(ref, x, y, group, bool(i % 2))

    def ports(top, foot, xs=None, upper=92):
        if play:
            column = top + foot
            for j, ref in enumerate(column):
                put(ref, 6, round(18 + 92*j/(len(column)-1), 2),
                    "Source" if ref.startswith("i") else "Response", shift=6.55 if j else 0)
            return
        # Stagger the second row so cords pass between its letters.
        xs = xs or [5.3, 17.8, 29.4]
        for j, ref in enumerate(top):
            put(ref, xs[j], upper, "Input" if ref.startswith("i") else "Monitor")
        for j, ref in enumerate(foot):
            put(ref, (xs[j]+xs[j+1])/2 if j+1 < len(xs) else xs[j]+5.6, 110, "Response")

    def trace(*paths):
        signal.extend(path.split() for path in paths)

    if name == "P016":
        bank(["sGAP","sRATIO","sLOSS"], [20,32,48] if play else [6,17.6,width-6],
             43 if play else 35, ["Intervals","Intervals","Accent"])
        put("kFLOOR", 23 if play else width-10, 82 if play else 69, "Minimum interval")
        if a or b:
            put("tFEED" if a else "tSPLIT", 44 if play else 10, 82 if play else 69, "Strike policy")
        ports(["iHIT","iSTOP"] + (["iBOOST"] if a else ["oACC"]),
              ["oTICK"] + (["oALT"] if b else ["oACC"] if a else []) + ["oLAST"])
        pairs = [["sGAP","kFLOOR"],["sRATIO","sLOSS"]]
        trace("iHIT time oTICK","iSTOP time oLAST","sGAP path time oTICK",
              "sRATIO path time oTICK","kFLOOR path time oLAST","sLOSS path oACC",
              "sLOSS path time oLAST","iHIT time path oACC")
        if a:
            trace("iBOOST path time path oACC","tFEED time path oACC")
        if b:
            trace("tSPLIT time oALT","tSPLIT time oTICK")
    elif name == "P017":
        pitches = [20,32,47,59] if play else ([11,22.2,33.4,44.6] if b else [5.9,17.1,28.3,39.5])
        rest = [f"sREST{i}" for i in range(1,5)]
        lanes = [f"Drum {i}" for i in range(1,5)]
        bank(rest, pitches, 42 if play else 35, lanes)
        for j, x in enumerate(pitches):
            put(f"oV{j+1}", x, 105 if play else 110, lanes[j])
            trace(f"{rest[j]} path time oV{j+1}",f"iTRIG time oV{j+1}")
        put("kWIDTH", 52 if play else width-10, 78 if play else 68, "Gate length")
        if a or b:
            put("tOLDEST" if a else "tSTEAL", 26 if play else 12, 78 if play else 68, "Allocation")
        if play:
            put("iTRIG", 6, 18, "Clock")
            put("iRESET", 6, 39, "Clock", shift=6.5)
            put("oSPILL", 6, 76, "Overflow", shift=6.5)
            if b:
                put("oCHOKE", 6, 92, "Overflow", shift=7)
        else:
            put("iTRIG", 5.7 if b else 11.5, 92, "Clock")
            put("iRESET", 16.9 if b else 22.7, 92, "Clock")
            put("oSPILL", 39.3 if b else 33.9, 92, "Overflow")
            if b:
                put("oCHOKE", 28.1, 92, "Overflow")
        pairs = [["sREST4","oSPILL"],["sREST1","sREST4"]]
        trace("kWIDTH path time oSPILL","iTRIG time oSPILL","iRESET time oV1")
        if a:
            trace("tOLDEST time oV2")
        if b:
            trace("tSTEAL time oCHOKE","tSTEAL time oV1")
    elif name == "P018":
        xs = ([19,31,48,59.5] if b else [19,31,47]) if play else (
            [5.9,17.1,28.3,39.5] if b else [6,17.6,29.2])
        bank(["sAMTA","sAMTB","sLEAK"] + (["sWARN"] if b else []), xs, 41 if play else 48 if a else 35,
             ["Charge A","Charge B","Decay"] + (["Early cue"] if b else []))
        put("kLINE", width-10, 82 if play else 78 if a else 69, "Trip")
        if a:
            put("tDRAIN", xs[1], 82 if play else 16, "B polarity")
        ports(["iA","iB","iRESET"],["oLEVEL"] + (["oNEAR"] if b else []) + ["oFIRE"],
              [5.5,18,33] if b else None, upper=95 if a else 92)
        pairs = [["sAMTA","sAMTB"],["sAMTB","kLINE"]]
        for lane in "AB":
            trace(f"i{lane} time path oLEVEL",f"sAMT{lane} path time oFIRE")
        trace("iRESET time path oLEVEL","sLEAK path oLEVEL","kLINE path time oFIRE")
        if a:
            trace("tDRAIN time path oLEVEL")
        if b:
            trace("sWARN path time oNEAR","kLINE path time oNEAR")
    elif name == "P019":
        xs = ([19,35,49] if a else [20,42]) if play else ([6,18,34] if a else [9.6,width-9.6])
        bank(["sWAIT","sWIDTH"] + (["sRATE"] if a else []), xs, 42 if play else 35,
             ["Detection","Pulse shape"] + (["Fill period"] if a else []))
        put("bDEPTH", (22.6 if b else 24) if play else 10, 82 if play else 69, "Threshold modulation")
        if b:
            put("kLONG", 41 if play else 30, 82 if play else 69, "Second timer")
        ports(["iTRIG","iEDIT","oGAP"],["oQUIET","oBACK"] + (["oFILL"] if a else ["oSTOP"] if b else []))
        pairs = [["sWAIT","bDEPTH"]]
        trace("iTRIG time path time oGAP","iEDIT bDEPTH path time oQUIET","sWAIT path time oGAP",
              "sWIDTH path time oBACK","iTRIG time oBACK")
        if a:
            trace("sRATE path time oFILL","sWAIT path time oFILL")
        if b:
            trace("kLONG path time oSTOP","sWAIT path time oSTOP")
    else:
        bank(["sTRIM","sWIDTH"], [19,width-6] if play else [9,width-9], 50 if play else 35,
             ["Reply window","Pulse length"])
        put("tFREEZE", 31 if play else 10, 19 if play else 69, "Capture")
        if a:
            put("tFWD", 35 if play else 34, 89 if play else 69, "Read direction")
        if b:
            put("kSIZE", 36 if play else 34, 89 if play else 69, "Scale")
        ports(["iBAR","iIN","iCLEAR"] + (["iSTRCH"] if b else ["oSYNC"] if a else []),
              ["oREPLY","oFIRST","oFULL"], [5.2,17.6,29.2,40] if a or b else None)
        pairs = [["tFREEZE","sTRIM"]]
        trace("iBAR time oFIRST","iIN time oFULL","iIN time oREPLY","iCLEAR time oFULL",
              "tFREEZE time oREPLY","sTRIM path time oFIRST","sWIDTH path time oREPLY")
        if a:
            trace("iBAR time oSYNC","tFWD time oREPLY")
        if b:
            pairs.append(["kSIZE","sTRIM"])
            trace("kSIZE path time oREPLY","iSTRCH path time oREPLY")
    return hp, parts, dict(signal=signal, pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
