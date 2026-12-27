"""Coordinates and directed musical paths for the rhythm fronts, in mm."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
renderer = import_module("prototype.panel-tools.render")
evidence = import_module("prototype.panel-tools.evidence")


def front(key, play):
    number, version = key.split("-")
    a, b = version == "A", version == "B"
    parts, offsets, paths, pairs = [], [], [], []

    def put(ref, x, y, group, flip=False, dx=0):
        parts.append(dict(control=ref, x=round(x, 3), y=y, rotation=180 if flip else 0, group=group))
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=-6.65))

    def column(refs, y=19, step=18, x=6, shift=7):
        for j, ref in enumerate(refs.split()):
            put(ref, x, y + j*step, "Timing" if ref.startswith("i") else "Readout",
                dx={"oCHANGE": 8.6, "oLEN": 5.4, "oCUT": 5.4, "iKILL": 5.6, "oEND": 5.6}.get(ref, shift if j else 0))

    def row(refs, width):
        ports = refs.split()
        for j, ref in enumerate(ports):
            inset = 5.4 if number == "P015" else 5.8
            y = 111-14*(j%2) if number == "P015" else 108
            put(ref, inset+j*(width-2*inset)/(len(ports)-1), y,
                "Sources" if ref.startswith("i") else "Sends")

    def signal(sources, tail):
        for src in sources.split():
            paths.append([src, *tail.split()])

    if number == "P011":
        hp = (16 if b else 14) if play else (9 if a else 7)
        ports = "iRESET " + ("iSYNC " if b else "") + "iMOVE oDOWN oUP oPAIR oRAMP"
        if play:
            row(ports, widths.WIDTHS[hp])
            put("sRATE", 10, 39, "Tempo")
            put("sLATE", 30, 58, "Odd" if a else "Displacement")
            if a:
                put("sEVEN", 45, 58, "Even")
            put("bDEPTH", widths.WIDTHS[hp]-11, 57, "Modulation")
        else:
            column(ports.replace("oDOWN oUP oPAIR", "oPAIR oDOWN oUP") if a else ports, step=15 if b else 18, x=5.25, shift=6.4)
            put("sRATE", 17.4 if a else 18.3, 41 if b else 35, "Tempo")
            put("sLATE", 28.55 if a else 29.5, 62, "Odd" if a else "Displacement", True)
            if a:
                put("sEVEN", 39.7, 62, "Even")
            put("bDEPTH", 32 if a else 26, 100, "Modulation")
        pairs.append(["sLATE", "bDEPTH"])
        if a:
            pairs += [["sLATE", "sEVEN"], ["sEVEN", "bDEPTH"]]
            signal("sEVEN", "path time oUP")
        if b:
            signal("iSYNC", "time oDOWN")
            signal("iSYNC", "time path oRAMP")
        signal("iRESET", "time oDOWN")
        signal("sRATE", "path time oDOWN")
        signal("sRATE", "path oRAMP")
        signal("sLATE", "path time oUP")
        signal("iMOVE", "path bDEPTH path time oUP")
        signal("sLATE sRATE", "path time oPAIR")
    elif number == "P012":
        hp = (14 if b else 12) if play else (8 if b else 7)
        ports = "iREF iRESET oLOCAL oHALF oERROR" + (" oLOCK" if b else "")
        if play:
            row(ports, widths.WIDTHS[hp])
            put("sRATE", 10, 42, "Precharge")
            put("sINERT", 33, 53, "Correction")
            put("tCOAST", 50, 56, "Correction")
            if a:
                put("tDOUBLE", 10, 83, "Feedback")
            if b:
                put("kTOL", 59, 26, "Qualification")
        else:
            column(ports, step=18 if b else 22, x=5.25, shift=6.55)
            put("sRATE", 18.3, 33.5, "Precharge")
            put("sINERT", 34 if b else 29.5, 63, "Correction", True)
            put("tCOAST", 35 if b else 29, 99, "Correction")
            if a:
                put("tDOUBLE", 17, 92, "Feedback")
            if b:
                put("kTOL", 20, 93, "Qualification")
        pairs.append(["sINERT", "tCOAST"])
        if a:
            signal("tDOUBLE", "time oLOCAL")
        if b:
            signal("kTOL", "path time oLOCK")
            signal("iREF tCOAST", "time oLOCK")
            pairs.append(["kTOL", "tCOAST"])
        signal("iREF", "time sINERT path time oLOCAL")
        signal("iRESET tCOAST", "time path oERROR")
        signal("sRATE", "path oERROR")
        signal("sRATE", "path time oHALF")
    elif number == "P013":
        hp = (21 if a else 17) if play else (12 if a else 11)
        ports = ("iMIRROR " if b else "") + "iSTRIKE iKILL " + "oEND" + (" oVALUE" if a else "")
        if play:
            # The right end owns the global rate. The left stays entirely patchable.
            column(ports, step=20)
            put("kRANGE", widths.WIDTHS[hp]-10, 47, "Timebase")
            axes = [21+j*(19 if a else 13) for j in range(4)]
        elif a:
            put("kRANGE", 10, 20, "Timebase")
            column(ports, y=49, step=19)
            axes = [17+j*11.33 for j in range(4)]
        else:
            column(ports, step=26, x=5.25, shift=6.95)
            put("kRANGE", 37, 21, "Timebase")
            axes = [16.45+j*11.13 for j in range(4)]
        for j, (x, port) in enumerate(zip(axes, ("oONE", "oTWO", "oTHREE", "oFOUR"))):
            lane = f"Voice {j+1}"
            delay, cv = f"sDLY{j+1}", f"kCV{j+1}"
            put(delay, x, (42 if play else 68) if a else (57 if play else 59), lane, j%2 == 1)
            put(port, x, 108, lane)
            if a:
                put(cv, x, 81 if play else (37, 19, 35, 19)[j], lane)
                signal(cv, "path oVALUE")
                signal(delay, "path time path oVALUE")
                pairs.append([delay, cv])
            signal(delay, "path time "+port)
            signal("iSTRIKE", "time path time "+port)
            if b:
                signal("iMIRROR", "time path time "+port)
        signal("iKILL", "time oEND")
        signal("kRANGE", "path time oEND")
        pairs += [["sDLY2", "sDLY3"], ["sDLY1", "sDLY4"]]
    elif number == "P014":
        hp = (14 if b else 12) if play else 7
        ports = "iGATE iRESET oCOPY oLEN oCUT" + (" oCHANGE" if b else "")
        if play:
            row(ports, widths.WIDTHS[hp])
            put("sFIRST", 9, 38, "Opening")
            put("sSCALE", 31, 55, "Playback")
            put("kCEIL", 50, 56, "Capture")
            if a:
                put("tREST", 50, 26, "Playback")
        else:
            column(ports, step=18 if b else 22, x=5.25, shift=6.3)
            put("sFIRST", 17.75, 77, "Opening")
            put("sSCALE", 29, 58, "Playback", True)
            put("kCEIL", 25.5, 22, "Capture")
            if a:
                put("tREST", 29, 102, "Playback")
        signal("iGATE", "time path oLEN")
        signal("iGATE", "time oCUT")
        signal("iRESET", "time path oLEN")
        signal("kCEIL", "path oLEN")
        signal("kCEIL sFIRST", "path sSCALE path time oCOPY")
        pairs.append(["sSCALE", "kCEIL"])
        if a:
            signal("tREST", "time oCOPY")
            pairs.append(["sSCALE", "tREST"])
        if b:
            signal("iGATE", "time path oCHANGE")
    else:
        assert number == "P015"
        hp = 16 if play else 9
        ports = "iCLK iRESET " + ("iSHIFT " if a else "") + "oBASE oACC oHIT" + (" oSOFT" if b else "")
        if play:
            column(ports, step=18 if a or b else 22)
            put("kTHRESH", 70, 54, "Hard")
            if b:
                put("kLOW", 70, 87, "Soft")
        else:
            row(ports, widths.WIDTHS[hp])
            put("kTHRESH", 35, 77, "Hard")
            if b:
                put("kLOW", 11, 77, "Soft")
        for j, div in enumerate(("sDIV2", "sDIV3", "sDIV5", "sDIV7")):
            x = 20+j*11.5 if play else 5.7+j*11.25
            put(div, x, 54 if play else 37, "Weights", j%2 == 1)
            signal(div, "path oACC")
            signal(div, "path time oHIT")
        pairs += [["sDIV7", "kTHRESH"], ["sDIV5", "sDIV7"]]
        signal("iCLK iRESET", "time oBASE")
        signal("iCLK", "time path oACC")
        signal("kTHRESH", "path time oHIT")
        if a:
            signal("iSHIFT", "time path oACC")
        if b:
            signal("kLOW kTHRESH", "path time oSOFT")
            pairs.append(["kLOW", "kTHRESH"])
    return hp, parts, dict(pairs=pairs, signal=paths, faders=adapter.tracks(parts), offsets=offsets)
