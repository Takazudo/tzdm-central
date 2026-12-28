"""Panel studies in mm. Each path follows the detector, program or control branch."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def paths(n, variant):
    a, b = variant == "A", variant == "B"
    signals = []

    def trace(*paths):
        signals.extend(p.split() for p in paths)

    if n == 86:
        trace("iIN path oPASS", "sSOFT path oPASS")
        for bound in ("sFLOOR", "sROOF"):
            decision = "path time tOUTER time" if a else "path time"
            trace(f"iKEY path kHOLD path {bound} {decision} oMASK",
                  f"{bound} {decision} path sSOFT path oPASS")
            if b:
                trace(f"iFOLLOW path {bound} path time oMASK")
        pair = "sFLOOR sROOF"
    elif n == 87:
        for gain, out in (("sEDGE", "oTIP"), ("sBODY", "oREST")):
            trace(f"iIN path {gain} {out}", f"{gain} oSUM")
        for time in ("kFAST", "kSLOW"):
            difference = "path tRELS path" if a else "path"
            trace(f"iSENSE path {time} {difference} hands bBIAS path sEDGE oTIP",
                  f"{time} {difference} hands bBIAS path sBODY oREST")
            if b:
                trace(f"{time} path hands bBIAS path oHIT")
        if b:
            trace("kTHR path oHIT")
        pair = "kFAST kSLOW"
    elif n == 88:
        trace("iIN path kMAKE oOUT", "sSQUASH path kMAKE oOUT", "sSQUASH oLOSS")
        key = "iKEY kLOWCUT" if b else "iKEY"
        trace(f"{key} path kFAST sSQUASH oLOSS", f"{key} path kSLOW sMEMORY sSQUASH oLOSS",
              "kTHRESH path kFAST sSQUASH oLOSS", "kTHRESH path kSLOW sMEMORY sSQUASH oLOSS")
        if a:
            trace("iCLEAR kSLOW sMEMORY sSQUASH oLOSS")
        pair = "kFAST kSLOW"
    elif n == 89:
        for out in ("oHIGH", "oLOW"):
            trace(f"iIN kSPLIT path {out}", f"sSMOOTH path {out}")
            if b:
                trace(f"iLATCH time path {out}")
        trace("kSPLIT path bTILT path time oWIN", "sSENSE path time oWIN",
              "sSMOOTH path bTILT path time oWIN")
        if a:
            trace("iIN kCENTRE path oMID", "sSMOOTH path oMID")
        if b:
            trace("iLATCH time path bTILT path time oWIN")
        pair = "kSPLIT bTILT"
    else:
        trace("iIN kLOWCUT path time oACTIVE", "kFLOOR path time oACTIVE")
        for out in ("oCLEAN", "oEXTRA"):
            direction = "time tFALL time" if b else "time"
            trace(f"iIN kLOWCUT path sHYST path {direction} {out}", f"sBLANK path time {out}",
                  f"kFLOOR path time {out}")
            if a:
                trace(f"iLOCK path time {out}")
        pair = "sBLANK sHYST"
    return signals, [pair.split()]


def panel(key, play=False):
    model, variant = key.split("-")
    n = int(model[1:])
    a, b = variant == "A", variant == "B"
    points, offsets = [], []

    def group(label, *controls):
        for name, x, y in controls:
            points.append(dict(control=name, group=label, x=x, y=y, rotation=0))

    if n == 86:
        ports = ["iIN", "iKEY"] + (["iFOLLOW"] if b else []) + ["oMASK", "oPASS"]
        if play:
            hp = 14
            group("Interval", ("sFLOOR", 29, 45), ("sROOF", 47, 45))
            group("Response", ("sSOFT", 63, 79), ("kHOLD", 30, 93))
            if a:
                group("Region", ("tOUTER", 47, 93))
        else:
            hp = 10 if b else 8
            group("Interval", ("sFLOOR", 6.1, 34), ("sROOF", 21 if b else 20.2, 34))
            group("Response", ("sSOFT", 43 if b else 34.4, 61), ("kHOLD", 10 if a else 14, 76))
            if a:
                group("Region", ("tOUTER", 23.5, 82))
    elif n == 87:
        ports = ["iIN", "iSENSE", "oTIP", "oREST", "oSUM"] + (["oHIT"] if b else [])
        if play:
            hp = 15
            group("Detector", ("kFAST", 32, 23), ("kSLOW", 32, 47), ("bBIAS", 32, 73))
            group("Returns", ("sEDGE", 51, 51), ("sBODY", 68, 51))
            if a:
                group("Polarity", ("tRELS", 32, 100))
            if b:
                group("Clock", ("kTHR", 32, 100))
        else:
            hp = 10
            group("Detector", ("kFAST", 11, 18), ("kSLOW", 31, 18), ("bBIAS", 11, 42))
            group("Returns", ("sEDGE", 21, 73), ("sBODY", 38, 73))
            if a:
                group("Polarity", ("tRELS", 9, 76))
            if b:
                group("Clock", ("kTHR", 31, 42))
    elif n == 88:
        ports = ["iIN", "iKEY"] + (["iCLEAR"] if a else []) + ["oLOSS", "oOUT"]
        if play:
            hp = 16 if b else 15
            group("Release", ("kFAST", 32, 21), ("kSLOW", 32, 45), ("sMEMORY", 51, 36))
            group("Amount", ("sSQUASH", 68, 36), ("kTHRESH", 32, 75))
            group("Return", ("kMAKE", 65, 100))
            if b:
                group("Bass rejection", ("kLOWCUT", 32, 100))
        else:
            hp = 10 if a else 8
            left, right = (9.4, 30.9) if b else (17, 37) if a else (10.5, 29.8)
            group("Release", ("kFAST", left, 45 if b else 41), ("kSLOW", right, 45 if b else 41), ("sMEMORY", right, 76 if b else 72))
            group("Amount", ("sSQUASH", left, 76 if b else 72), ("kTHRESH", 9.4 if b else left, 15.5 if b else 18))
            group("Return", ("kMAKE", 30.9 if b else right, 15.5 if b else 18))
            if b:
                group("Bass rejection", ("kLOWCUT", 20.15, 30.25))
    elif n == 89:
        ports = ["iIN"] + (["iLATCH"] if b else []) + ["oHIGH"] + (["oMID"] if a else []) + ["oLOW", "oWIN"]
        if play:
            hp = 15 if a else 13
            group("Vote", ("kSPLIT", 32, 24), ("bTILT", 55, 24))
            group("Response", ("sSMOOTH", 32, 77), ("sSENSE", 55, 77))
            if a:
                group("Middle", ("kCENTRE", 66, 45))
        else:
            hp = 10 if a or b else 8
            left, right = (11, 39) if a or b else (10, 30)
            group("Vote", ("kSPLIT", left, 21), ("bTILT", right, 21))
            group("Response", ("sSMOOTH", left, 65), ("sSENSE", right, 65))
            if a:
                group("Middle", ("kCENTRE", 25, 37))
    else:
        ports = ["iIN"] + (["iLOCK"] if a else []) + ["oCLEAN", "oEXTRA", "oACTIVE"]
        if play:
            hp = 15
            group("Qualification", ("kLOWCUT", 33, 26), ("kFLOOR", 33, 50))
            group("Timing", ("sBLANK", 68, 70), ("sHYST", 51, 70))
            if b:
                group("Direction", ("tFALL", 33, 92))
        else:
            hp = 10 if a else 8
            left, right = (13, 37) if a else (10, 30)
            group("Qualification", ("kLOWCUT", left, 21), ("kFLOOR", right, 21))
            group("Timing", ("sBLANK", 6 if b else left, 66), ("sHYST", 34 if b else right, 66))
            if b:
                group("Direction", ("tFALL", 20, 47))
    w = widths.WIDTHS[hp]
    if not play and n == 87 and b:
        # Peel the clock off the audio row. Keep the IN name clear of its lead.
        group("Clock", (ports.pop(), 8.9, 81))
    for i, port in enumerate(ports):
        if play:
            x, y = 7, round(20 + 86*i/(len(ports)-1), 2)
            offsets.append(dict(control=port, dx=10.8, dy=0))
        else:
            x = round(5.45 + (w-10.9)*i/(len(ports)-1), 2)
            y = 107 + (3 if n == 90 else 4)*(i % 2)
        group("Feed" if port.startswith("i") else "Send", (port, x, y))
    signal, pairs = paths(n, variant)
    return hp, points, dict(signal=signal, pairs=pairs, offsets=offsets, faders=adapter.tracks(points))
