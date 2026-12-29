"""Percussion control groups and signal branches, in mm from the upper left."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def intent(n, v):
    # A branch describes influence. The hidden blocks keep timing and audio distinct.
    if n == 76:
        paths = ["iGATE time path oDRUM", "tLIFT time oUP", "iGATE time oUP",
                 "iACC path oDRUM", "kBASE path oDRUM", "sTHUMP path oDRUM",
                 "sCLICK path oDRUM", "sFALL path oDRUM", "kSPAN path oDRUM"]
        pairs = ["sTHUMP sCLICK", "tLIFT kSPAN"]
        if v == "A":
            paths += ["iTOE time oUP", "iTOE time path oDRUM"]
        if v == "B":
            paths.append("sDAMP path oDRUM")
            pairs.append("sFALL sDAMP")
    elif n == 77:
        paths = ["iHIT time path oSHELL", "iACC path oSHELL", "sRING path oSHELL",
                 "kTUNE path oSHELL", "tBEND time path oSHELL", "sWIRE path time path oSNARE",
                 "kHIGH path oSNARE", "sSNAP path oSNARE", "iHIT time path time path oSNARE"]
        pairs = ["sWIRE sSNAP", "sWIRE sRING"]
        if v == "A":
            paths.append("iSKIN path time path oSNARE")
        if v == "B":
            paths.append("kRASP path oSNARE")
            pairs.append("sWIRE kRASP")
    elif n == 78:
        paths = [c + " time path " + out for c in ["iHIT", "sLOAD", "sEMPTY", "iSHAKE", "kWIDTH"]
                 + (["tCUP"] if v == "A" else []) for out in ["oRAIN", "oTICK"]]
        paths.extend(["sGRAIN time path oRAIN", "kTONE time path oRAIN"])
        if v == "B":
            paths.append("iSIZE time path oRAIN")
        pairs = ["sLOAD sEMPTY", "sLOAD sGRAIN", "sEMPTY sGRAIN"]
    elif n == 79:
        paths = [p + " " + out for p in ["iHIT time path", "iVEL path", "sTAIL path",
                 "sPLACE path time path", "kGAP path time path", "kTUNE path", "sWOOD path"]
                 + (["tSWAP time path"] if v == "A" else [])
                 + (["iRETURN path"] if v == "B" else []) for out in ["oPAIR", "oLATE"]]
        pairs = ["kGAP sPLACE", "kTUNE sWOOD"]
        if v == "A":
            pairs.append("tSWAP kGAP")
    else:
        taps = ["sONE", "sTWO", "sTHREE", "sFOUR"]
        mix = ["oL", "oR"] if v == "B" else ["oCLAP"]
        paths = [p + " " + out for p in ["iHIT time path", "iCUT time path", "kGAP path time path",
                 "kAIR path"] + [t + " path" for t in taps] + (["iFLAM path time path"] if v == "A" else [])
                 for out in mix + ["oBURST"]]
        paths.extend(p + " path " + out for p in (["kTAIL", "kPAN"] if v == "B" else ["kTAIL"])
                     for out in mix)
        pairs = ["sONE sFOUR", "sONE sTWO", "sTWO sTHREE", "sTHREE sFOUR"]
        if v == "B":
            pairs.append("sTWO kPAN")
    return [p.split() for p in paths], [p.split() for p in pairs]


def arrange(key, play):
    number, v = key.split("-")
    n = int(number[1:])
    points, offsets = [], []

    def put(control, x, y, group, inverted=False):
        points.append(dict(control=control, x=round(x, 3), y=y, group=group,
                           rotation=180 if inverted else 0))

    def sliders(names, xs, y, group):
        for i, (name, x) in enumerate(zip(names.split(), xs, strict=True)):
            put("s"+name, x, y, group, i % 2 == 1)

    def column(names):
        for i, name in enumerate(names.split()):
            put(name, 6, 19+21*i, "Excitation" if name.startswith("i") else "Monitor")
            if i:
                offsets.append(dict(control=name, dx=8.5, dy=-5))

    ports = {
        76: "iGATE iACC oDRUM oUP",
        77: "iHIT iACC oSHELL oSNARE",
        78: "iHIT iSHAKE oRAIN oTICK",
        79: "iHIT iVEL oPAIR oLATE",
        80: "iHIT iCUT oCLAP oBURST",
    }[n].split()
    extra = {(76,"A"):"iTOE", (77,"A"):"iSKIN", (78,"B"):"iSIZE",
             (79,"B"):"iRETURN", (80,"A"):"iFLAM"}.get((n,v))
    if extra:
        ports.insert(1, extra)
    if (n,v) == (80,"B"):
        ports = "iHIT iCUT oL oR oBURST".split()

    if not play:
        hp = 9 if n == 80 or (n,v) == (76,"B") else 8 if (n,v) == (77,"B") else 7
        w = widths.WIDTHS[hp]
        mid = w/2
        if n == 80:
            sliders("ONE TWO THREE FOUR", [5.75+i*(w-11.5)/3 for i in range(4)], 66.5 if v == "B" else 65, "Early taps")
            if v == "B":
                for i, name in enumerate(["kGAP", "kTAIL", "kAIR", "kPAN"]):
                    put(name, 9.14+i*(w-18.28)/3, [15.6,33.55,17.55,35.5][i], "Time and image")
            else:
                put("kGAP", 9.5, 18, "Clock")
                put("kTAIL", mid, 33, "Room")
                put("kAIR", w-9.5, 18, "Room")
        else:
            left, right = {76:("kBASE","kSPAN"), 77:("kHIGH","kTUNE"),
                           78:("kWIDTH","kTONE"), 79:("kGAP","kTUNE")}[n]
            put(left, 9.16, 15.8 if hp == 7 else 18, "Attack side")
            put(right, w-9.16, 23.2 if hp == 7 else 18, "Response side")
            centre = {76:"tLIFT", 77:"tBEND", 78:"tCUP", 79:"tSWAP"}[n]
            if n < 78 or v == "A":
                put(centre, mid, 37.2 if hp == 7 else 32, "Mode")
            if (n,v) == (77,"B"):
                put("kRASP", mid, 49, "Long wire")
            if (n,v) == (76,"B"):
                sliders("THUMP CLICK FALL DAMP", [5.7+i*(w-11.4)/3 for i in range(4)], 64, "Attack then release")
            else:
                names = {76:"THUMP CLICK FALL", 77:"WIRE SNAP RING",
                         78:"LOAD EMPTY GRAIN", 79:"PLACE TAIL WOOD"}[n]
                y = 66 if n < 78 or v == "A" else 58
                sliders(names, [5.8, mid, w-5.8], 80 if (n,v) == (77,"B") else y, "Live stroke")
        if (n,v) == (77,"B"):
            # A small vertical step keeps four full plugs apart beneath the late bank.
            for i, name in enumerate(ports):
                put(name, 5.1+i*(w-10.2)/3, 109.5 if i%2 == 0 else 111, "Shell and wires")
        else:
            # Keep the higher leads between the legends on the lower row.
            upper = [11.9 if n == 78 else 11.15, 23.9] if hp == 7 else [12.8, 32.5]
            if (n,v) == (77,"A"):
                upper = [10.7, 23.3]
            lower = [5.15, mid, w-5.15] if hp == 7 else [6, mid, w-6]
            for name, x in zip(ports[:-3], upper):
                put(name, x, 96.5, "Excitation")
            for name, x in zip(ports[-3:], lower, strict=True):
                put(name, x, 110.5, "Lower patch")
            if (n,v) == (77,"A"):
                offsets.append(dict(control="oSHELL", dx=-.55, dy=-6.55))
    elif n == 76:
        hp = 16 if v == "B" else 14
        column(" ".join(ports))
        sliders("THUMP CLICK", [26, 41], 44, "Heel")
        sliders("FALL DAMP" if v == "B" else "FALL", [57, 72] if v == "B" else [57], 60, "Reply")
        put("tLIFT", 57, 21, "Arm")
        put("kBASE", 29, 94, "Tuning")
        put("kSPAN", 54, 98, "Tuning")
    elif n == 77:
        hp = 14
        column(" ".join(ports))
        sliders("WIRE SNAP", [25, 40], 67, "Wires")
        sliders("RING", [59], 67, "Shell")
        put("kHIGH", 31, 23, "Wires")
        put("kTUNE", 59, 26, "Shell")
        put("tBEND", 59, 103, "Shell")
        if v == "B":
            put("kRASP", 30, 103, "Wires")
    elif n == 78:
        hp = 14
        column(" ".join(ports))
        sliders("LOAD EMPTY", [25, 40], 45, "Handful")
        sliders("GRAIN", [59], 75, "Click")
        put("kTONE", 59, 36, "Click")
        put("kWIDTH", 27, 89, "Scatter")
        if v == "A":
            put("tCUP", 44, 100, "Return")
    elif n == 79:
        hp = 14
        column(" ".join(ports))
        sliders("PLACE", [25], 48, "Stick")
        sliders("TAIL WOOD", [43, 59], 74, "Body")
        put("kGAP", 26, 92, "Stick")
        put("kTUNE", 57, 32, "Body")
        if v == "A":
            put("tSWAP", 40, 21, "Order")
    else:
        hp = 17 if v == "B" else 16
        column(" ".join(ports))
        sliders("ONE TWO THREE FOUR", [25, 40, 55, 70], 69, "Tap rake")
        put("kGAP", 26, 23, "Clock")
        put("kTAIL", 47, 23, "Room")
        put("kAIR", 68, 23, "Room")
        if v == "B":
            put("kPAN", 70, 105, "Stereo return")
    signal, pairs = intent(n, v)
    return hp, points, dict(signal=signal, pairs=pairs, faders=adapter.tracks(points), offsets=offsets)
