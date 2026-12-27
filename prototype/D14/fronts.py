"""Two independent hand and patch arrangements per instrument. All distances in mm."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render


def arrange(key, play):
    model, variant = key.split("-")
    a, b = variant == "A", variant == "B"
    hp = {
        "P066": (6, 9), "P067": (7, 11), "P068": (12 if a else 9, 18 if a else 15),
        "P069": (8 if a else 7, 13 if b else 11), "P070": (9, 17 if b else 15)
    }[model][play]
    w = widths.WIDTHS[hp]
    points, offsets, paths, pairs = [], [], [], []

    def add(name, x, y, group, shift=0, reverse=False):
        points.append(dict(control=name, x=round(x, 3), y=y, group=group, rotation=180 if reverse else 0))
        if shift:
            offsets.append(dict(control=name, dx=shift, dy=-6.55))

    def column(names, x, start, step):
        for i, port in enumerate(names):
            add(port, x, start + step*i, "Patch", 7 if i else 0)

    def bank(names, x, y, pitch, group):
        for j, name in enumerate(names):
            add(name, x+j*pitch, y, group, reverse=j % 2)

    def row(names, y, inset):
        for j, port in enumerate(names):
            add(port, inset+j*(w-2*inset)/(len(names)-1), y, "Patch")

    def trace(source, *steps):
        paths.append([source, *steps])

    if model == "P066":
        ports = ["iPITCH", "oFOLDED", "oSHIFT"] + (["oJUMP"] if b else [])
        if play:
            row(ports, 107, 6)
            add("sFLOOR", 32, 44, "Window")
            add("bFINE", 12, 37, "Window")
            add("kGUARD", 12, 71, "Boundary")
            if a:
                add("tWIDE", 32, 80, "Boundary")
        else:
            if a:
                for port, y in zip(ports, (36, 60, 92)):
                    add(port, 5.6, y, "Patch", 7 if y > 36 else 0)
            else:
                column(ports, 5.6, 18, 25)
            add("sFLOOR", 20.6, 36, "Window")
            add("bFINE", 20.6, 72, "Window")
            add("kGUARD", 20.6, 101, "Boundary")
            if a:
                add("tWIDE", 7, 18, "Boundary")
        pairs = [["sFLOOR", "bFINE"]]
        for src in ["iPITCH", "sFLOOR", "bFINE", "kGUARD"] + (["tWIDE"] if a else []):
            trace(src, "path", "time", "path", "oSHIFT")
        trace("iPITCH", "path", "oFOLDED")
        trace("sFLOOR", "path", "time", "path", "oFOLDED")
        if b:
            trace("iPITCH", "path", "time", "path", "oJUMP")
    elif model == "P067":
        ports = ["iLEAD", "iMATE", "oVOICE", "oHELD"]
        if play:
            row(ports, 108, 7)
            bank(["sCATCH", "sEXTRA"], 12, 42, 29, "Capture and release")
            add("kSLIDE", 32 if b else 27, 77, "Transition")
            if a:
                add("tFIFTH", 26.5, 24, "Anchor")
            if b:
                add("iPAUSE", 14, 79, "Memory")
        else:
            column(ports + (["iPAUSE"] if b else []), 5.25, 18, 23)
            bank(["sCATCH", "sEXTRA"], 18, 34, 11.2, "Capture and release")
            add("kSLIDE", 25, 79, "Transition")
            if a:
                add("tFIFTH", 24, 103, "Anchor")
        pairs = [["sCATCH", "sEXTRA"]]
        for src in ["iLEAD", "iMATE", "sCATCH", "sEXTRA"] + (["tFIFTH"] if a else []):
            trace(src, "path", "time", "path", "oHELD")
        for src in ("iLEAD", "iMATE"):
            trace(src, "path", "kSLIDE", "path", "oVOICE")
        if b:
            trace("iPAUSE", "path", "oVOICE")
    elif model == "P068":
        levels = ["sSTART", "sLOW", "sHIGH", "sEND"]
        ports = ["iCV"] + (["iHOLD"] if b else []) + ["oCURVE", "oSLOPE"]
        if play:
            column(ports, 7, 20, 28)
            bank(levels, 22, 42, 15, "Forward")
            add("kSMOOTH", 32, 90, "Response")
            add("bSHIFT", 59, 90, "Response")
            if a:
                add("sBACK", 84, 65, "Return")
        else:
            bank(levels, 6 if a else 5.8, 35, 11.6 if a else 11.22, "Forward")
            if a:
                add("sBACK", 54, 35, "Return")
            add("kSMOOTH", 11, 73, "Response")
            add("bSHIFT", w-11, 73, "Response")
            row(ports, 107, 6)
        pairs = [["sLOW", "sHIGH"]] + ([["sLOW", "sBACK"]] if a else [])
        for knot in levels + (["sBACK"] if a else []):
            trace("iCV", "path", knot, "path", "kSMOOTH", "path", "oCURVE")
        trace("bSHIFT", "path", "kSMOOTH", "path", "oCURVE")
        trace("kSMOOTH", "path", "oSLOPE")
        if a:
            trace("iCV", "path", "time", "path", "oCURVE")
        if b:
            trace("iHOLD", "path", "time", "path", "oCURVE")
    elif model == "P069":
        ports = ["iNOTE"] + (["iSNAP"] if a else []) + ["oTUNED", "oERROR"]
        pull = ["sUP", "sDOWN"] if b else ["sPULL"]
        if play:
            column(ports, 6, 18, 29)
            bank(["sROOT"] + pull, 23, 38, 17 if b else 21, "Grid and pull")
            add("bTRIM", 23, 76, "Origin")
            add("kSTICK", 44 if not b else 55, 76, "Boundary")
            add("tGRID", 37, 103, "Spacing")
        else:
            bank(["sROOT"] + pull, 6, 33, 11.6 if b else w-12, "Grid and pull")
            add("bTRIM", 9.2, 65, "Origin")
            add("kSTICK", w-9.2, 75, "Boundary")
            add("tGRID", 10, 88, "Spacing")
            row(ports, 108, 5.1)
            if a:
                for port in points[-4::2]:
                    port["y"] -= 3
        pairs = [[name, "tGRID"] for name in pull]
        if b:
            pairs.append(pull)
        for src in ["iNOTE", "sROOT", "bTRIM", "kSTICK", "tGRID"] + pull + (["iSNAP"] if a else []):
            for out in ["oTUNED", "oERROR"]:
                trace(src, "path", out)
    else:
        if play:
            column(["iA", "iB", "iC", "oFREE"] + (["iCAP"] if b else []), 6, 18, 23)
            bank(["sAWT", "sBWT", "sCWT"], 21, 41, 14, "Demands")
            for j, ch in enumerate("ABC"):
                add("oO"+ch, 21+j*14, 106, "Shares")
            add("sLIMIT", w-9, 48, "Budget")
            add("kRELAX", w-11, 95, "Budget")
            if a:
                add("tALOCK", 28, 79, "Priority")
            if b:
                add("bDEPTH", 29, 77, "Budget")
        else:
            for j, ch in enumerate("ABC"):
                x = 5.8+j*11.22
                add("s"+ch+"WT", x, 34, "Lane "+ch, reverse=j % 2)
                add("i"+ch, x, 89, "Lane "+ch)
                add("oO"+ch, x, 110, "Lane "+ch, 5)
            add("sLIMIT", 39.5, 34, "Budget", reverse=True)
            add("kRELAX", 35, 69, "Budget")
            add("oFREE", 39.5, 93 if b else 96, "Budget")
            if a:
                add("tALOCK", 9, 69, "Priority")
            if b:
                add("bDEPTH", 10, 69, "Budget")
                add("iCAP", 39.5, 107, "Budget", -5.6)
        pairs = [["sLIMIT", "sBWT"]]
        for ch in "ABC":
            trace("i"+ch, "path", "s"+ch+"WT", "path", "oO"+ch)
            trace("s"+ch+"WT", "path", "oFREE")
            trace("sLIMIT", "path", "kRELAX", "path", "oO"+ch)
        trace("sLIMIT", "path", "kRELAX", "path", "oFREE")
        if a:
            trace("tALOCK", "path", "time", "path", "oOA")
        if b:
            trace("iCAP", "path", "kRELAX", "path", "oFREE")
            trace("bDEPTH", "path", "kRELAX", "path", "oFREE")
    return hp, points, dict(offsets=offsets, signal=paths, pairs=pairs, faders=adapter.tracks(points))
