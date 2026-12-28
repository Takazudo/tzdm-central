"""Two grip and patch arrangements per voice. Millimetres from the upper left."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play=False):
    model, variant = key.split("-")
    a, b = variant == "A", variant == "B"
    n = int(model[1:])
    hp = {26: (10 if a else 9, 16 if b else 14),
          27: (9 if b else 8, 14 if b else 13),
          28: (14, 20),
          29: (8 if a else 7, 14),
          30: (11 if b else 10, 16)}[n][play]
    w = widths.WIDTHS[hp]
    parts, offsets, paths = [], [], []

    def put(ref, x, y, group, flip=False, dx=0):
        parts.append(dict(control=ref, x=round(x, 3), y=round(y, 3),
                          rotation=180 if flip else 0, group=group))
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=-6.55))

    def row(names, left, right, y, group):
        for i, ref in enumerate(names):
            put(ref, left+i*(right-left)/max(1, len(names)-1), y, group,
                ref.startswith("s") and i % 2)

    def spine(names):
        for i, ref in enumerate(names):
            put(ref, 6.5, 19+90*i/(len(names)-1), "Patch", dx=(7.2 if ref=="iINSERT" else 6.5) if i else 0)

    def sockets(top, bottom):
        # A lead from the upper row drops between two lower names.
        pitch = (w-11)/(len(top)+len(bottom)-1)
        row(top, 5.5, 5.5+2*pitch*(len(top)-1), 92, "Upper patch")
        row(bottom, 5.5+pitch, w-5.5-(len(top)>len(bottom))*pitch, 110, "Lower patch")

    def tune(start, end):
        row(["kFREQ", "bTUNE"], start, end, 21, "Pitch")

    if n in (26, 27, 28):
        ref = {26: "oROOT", 27: "oBASE", 28: "oRAMP"}[n]
        paths += [[x, "path", ref] for x in ("iPITCH", "kFREQ", "bTUNE")]

    if n == 26:
        bank = ["sRATIOA", "sRATIOB", "sBLEND"] + (["sCROSS"] if b else [])
        ins = ["iPITCH", "iA-CV", "iB-CV"] + (["iSKIP"] if a else [])
        outs = ["oROOT", "oA", "oB", "oPAIR"]
        if play:
            spine(ins)
            tune(26, 47)
            put("tBOTH", w-8, 21, "Reset")
            row(bank, 22, w-8, 64, "Duet")
            row(outs, 21, w-7, 106, "Listen")
        else:
            tune(9.2, 27.5)
            put("tBOTH", w-4.8, 29, "Reset")
            row(bank, 5.8, w-5.8, 58, "Duet")
            row(outs[1:], 18.4, 39.7 if a else w-5.2, 92, "Listen")
            put("oROOT", 5.2, 92, "Listen")
            put("iPITCH", 11.8, 110, "Pitch")
            row(ins[1:], 23.8, 45.3 if a else 34.6, 110, "Modulate")
        pairs = [["sRATIOA", "sRATIOB"], ["sBLEND", "sCROSS" if b else "sRATIOB"]]
        for v in "AB":
            paths += [[f"i{v}-CV", f"sRATIO{v}", "path", "o"+v],
                      ["tBOTH", "time", "path", "o"+v],
                      [f"sRATIO{v}", "path", "oPAIR"]]
            if a:
                paths.append(["iSKIP", "time", "path", "o"+v])
            if b:
                paths.append(["sCROSS", "path", "o"+v])
        paths.append(["sBLEND", "path", "oPAIR"])
    elif n == 27:
        bank = ["sVOWEL", "sLENGTH", "sATTACK"]
        ins = ["iPITCH", "iV-CV", "iL-CV"]
        outs = (["iINSERT"] if a else []) + ["oBASE", "oBURST"]
        if play:
            spine(ins+outs)
            tune(26, 46)
            row(bank, 22, w-8, 72, "Packet")
        else:
            tune(9.2, 27.5)
            if a:
                put("iINSERT", 5.2, 92, "Carrier")
                row(outs[1:], 18.4, 29.5, 92, "Listen")
                put("iPITCH", 11.8, 110, "Pitch")
                row(ins[1:], 24, 35, 110, "Modulate")
            else:
                sockets(ins, outs)
            row(bank, 6.2, w-6.2, 58, "Packet")
        if b:
            put("tODD", w-4.8, 29, "Launch")
            paths.append(["tODD", "time", "path", "oBURST"])
        if a:
            paths.append(["iINSERT", "path", "oBURST"])
        pairs = [["sLENGTH", "sATTACK"], ["sVOWEL", "sLENGTH"]]
        if b:
            pairs.append(["sLENGTH", "tODD"])
        paths += [["iV-CV", "sVOWEL", "path", "oBURST"],
                  ["iL-CV", "sLENGTH", "path", "time", "path", "oBURST"],
                  ["sATTACK", "path", "oBURST"]]
    elif n == 28:
        bank = [f"sH{i}" for i in range(1, 7)]
        ports = ["iPITCH", "iRESET"] + (["iWRITE"] if b else []) + ["oRAMP", "oDRAW"]
        if play:
            spine(ports)
            tune(26, 47)
            row(bank, 22, w-8, 74, "Cycle")
        else:
            if b:
                put("kFREQ", 9.2, 21, "Pitch")
                put("bTUNE", 26.6, 27, "Pitch")
            else:
                tune(9.5, 28.5)
            row(ports, 8, w-8, 105, "Reference and draw")
            row(bank, 6, w-6, 61, "Cycle")
        put("kEDGE", w-9.2, 27 if b and not play else 21, "Bandwidth")
        if a:
            put("tMIRROR", w-26, 21, "Read")
            paths.append(["tMIRROR", "time", "path", "kEDGE", "oDRAW"])
        if b:
            put("kMARK", w-29 if play else 44.1, 21, "Replace")
            paths.append(["iWRITE", "kMARK", "path", "kEDGE", "oDRAW"])
        pairs = [["sH3", "sH4"], ["sH4", "sH5"], ["sH4", "kEDGE"]]
        if b:
            pairs.append(["sH4", "kMARK"])
        paths += [[x, "path", "kEDGE", "oDRAW"] for x in bank]
        paths.append(["iRESET", "time", "path", "oRAMP"])
    elif n == 29:
        bank = ["sGLIDE", "sBLEND"] + (["sFOLD"] if b else [])
        inputs = ["iAUDIO", "iG-CV"] + (["iHOLD"] if a else [])
        outs = ["oTRACK", "oERROR", "oMIX"]
        if play:
            spine(inputs+outs)
            row(["kCENTER", "kRANGE"], 27, 51, 21, "Capture")
            put("tX3", 23, 56, "Division")
            row(bank, 36, w-7, 76, "Chase")
        else:
            # Drop the lever below CENTER and leave room for the upper GLIDE stop.
            put("kCENTER", 15.55 if a else 10.8, 16 if a else 15.6, "Capture")
            put("kRANGE", 31 if a else 25.9, 26.6 if a else 26.7, "Capture")
            put("tX3", 5 if a else 4.8, 28.9 if a else 33.3, "Division")
            inset = 7.3 if a else 6.3
            row(bank, inset, w-inset, 58 if a else 62, "Chase")
            # The three monitor leads must miss AUDIO, G-CV and the extra HOLD name.
            monitor_y = 92 if a else 94
            put("oTRACK", 5.2, monitor_y, "Upper patch")
            put("oERROR", 18.4, monitor_y, "Upper patch")
            put("oMIX", 29.1 if a else 29.8, monitor_y, "Upper patch")
            put("iAUDIO", 11.8, 110, "Lower patch")
            put("iG-CV", 23.7 if a else 24.1, 110, "Lower patch")
            if a:
                put("iHOLD", 35.1, 110, "Lower patch")
        pairs = [["tX3", "sGLIDE"], ["sBLEND", "sFOLD" if b else "sGLIDE"]]
        paths += [["iAUDIO", "path", "time", "path", "oTRACK"],
                  ["iAUDIO", "sBLEND", "path", "oMIX"],
                  ["tX3", "time", "path", "oTRACK"],
                  ["iG-CV", "sGLIDE", "path", "oERROR"],
                  ["kCENTER", "kRANGE", "path", "time", "path", "oTRACK"]]
        if a:
            paths.append(["iHOLD", "time", "path", "time", "path", "oTRACK"])
        if b:
            paths.append(["sFOLD", "sBLEND", "path", "oMIX"])
    else:
        ins = ["iA-CV", "iTUG"] + (["iBREAK"] if a else [])
        outs = ["oONE", "oTWO", "oTHREE", "oSUM"]
        if play:
            spine(ins)
            row(["bSKEW", "kCOLOR"], 26, 47, 21, "Balance")
            row(["sA", "sB", "sC"], 21, 50, 59, "Pitch")
            put("sPULL", w-9, 75, "Coupling")
            row(outs, 23, 61, 108, "Monitor")
        else:
            row(["bSKEW", "kCOLOR"], 9.2, 27.5, 21, "Balance")
            row(["sA", "sB", "sC"], 5.8, 28.6, 56, "Pitch")
            put("sPULL", w-6, 62, "Coupling")
            if a:
                sockets(outs, ins)
            else:
                sockets(ins+["oSUM"], outs[:3])
        put("tRING", w-4.8, 21, "Return")
        if b:
            put("tSPLIT", w-18 if play else 41.3, 21, "Polarity")
            paths.append(["tSPLIT", "time", "path", "oTHREE"])
        if a:
            paths.append(["iBREAK", "path", "oONE"])
        pairs = [["sB", "sPULL"], ["sC", "sPULL"]]
        paths += [["iA-CV", "sA", "path", "oONE"], ["tRING", "time", "path", "oONE"]]
        for v, out in zip("ABC", outs):
            paths += [["s"+v, "path", "kCOLOR", "oSUM"], ["iTUG", "sPULL", "path", out]]
            if v != "A":
                paths.append(["bSKEW", "s"+v, "path", out])
    return hp, parts, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
