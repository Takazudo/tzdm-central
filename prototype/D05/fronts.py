"""Event panels. Positions in mm measured from the upper left."""
from importlib import import_module

from panels import panel_art as art

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def paths(n, v):
    """Selected signal branches and the reaches to try with both hands occupied."""
    a, b = v == "A", v == "B"
    routes = []
    via = "decision" if n in (22, 25) else "engine"

    def link(sources, outputs):
        for source in sources.split():
            for output in outputs.split():
                routes.append([source, via, "o"+output])

    if n == 21:
        for side in "AB":
            wait = "sWIN"+side if b else "sWINDOW"
            link("i"+side, "SOLO"+side+" MATCH")
            link(wait, "SOLO"+side)
        link("iCLEAR sWIDTH", "MATCH")
        if a:
            link("iA iB", "LEAD LAG")
        pairs = ["sWINA sWINB", "sWINB sWIDTH"] if b else ["sWINDOW sWIDTH"]
    elif n == 22:
        link("iASK tARM", "PEND")
        link("sEXPIRE", "LATE")
        link("iBEAT iCANCEL sLENGTH", "PLAY")
        pairs = ["tARM sEXPIRE", "sEXPIRE sLENGTH"]
        if a:
            link("tTWICE", "PEND PLAY")
            pairs.append("tARM tTWICE")
        if b:
            routes.extend([["iPASS", "oSEND"], ["iBEAT", "decision", "send", "oSEND"]])
    elif n == 23:
        for index, side in zip("12", "AB"):
            link("i"+side+" sLIFE"+index, "OPEN"+index)
            if a:
                link("i"+side+" kFADE", "E"+index)
        link("sGAP tAWINS iKILL", "OPEN1 OPEN2")
        link("iA iB", "CUT")
        pairs = ["sLIFE1 sLIFE2", "tAWINS sGAP"]
        if a:
            pairs.append("kFADE sGAP")
        if b:
            link("tLOCK iA iB", "LOST")
            pairs.append("tAWINS tLOCK")
    elif n == 24:
        link("iA iB", "PASS MISS")
        link("iRESET tKEY1 tKEY2", "BUSY")
        link("tKEY3 sOPEN", "PASS")
        link("sLIMIT", "MISS")
        pairs = ["tKEY2 sLIMIT", "tKEY1 tKEY3"]
        if a:
            link("iACC tHARD", "PASS")
            pairs.append("tHARD tKEY2")
        if b:
            link("iA iB", "STEP")
            link("iRESET sLIMIT", "CLEAR")
    else:
        for index in "1234":
            link("iG"+index+" tUSE"+index, "COUNT")
        link("kNEED sDWELL", "JOIN")
        link("sHANG sDWELL kNEED", "GROUP")
        pairs = ["tUSE3 kNEED", "tUSE2 tUSE3", "sDWELL sHANG"]
        if a:
            link("tEXACT", "GROUP")
            pairs.append("tEXACT tUSE3")
        if b:
            link("iPOLL", "COUNT")
    return routes, [p.split() for p in pairs]


# Patch orders read across each Compact tier, down each Play column.
PATCH = {
    "P021-Core": ("oSOLOA oSOLOB iA iB oMATCH iCLEAR", "iCLEAR iA iB oMATCH oSOLOA oSOLOB"),
    "P021-A": ("oSOLOA oSOLOB iA iB oLEAD oLAG oMATCH iCLEAR", "iCLEAR iA iB oMATCH oSOLOA oSOLOB oLEAD oLAG"),
    "P021-B": ("oSOLOA oSOLOB iA iB oMATCH iCLEAR", "iCLEAR iA iB oMATCH oSOLOA oSOLOB"),
    "P022-Core": ("iCANCEL oPEND iASK oPLAY iBEAT oLATE", "iASK iBEAT iCANCEL oPEND oPLAY oLATE"),
    "P022-A": ("iCANCEL oPEND iASK oPLAY iBEAT oLATE", "iASK iBEAT iCANCEL oPEND oPLAY oLATE"),
    "P022-B": ("iCANCEL oPEND iASK oPLAY iBEAT oLATE iPASS oSEND", "iASK iBEAT iCANCEL iPASS oPEND oPLAY oLATE oSEND"),
    "P023-Core": ("oOPEN1 oOPEN2 iA iB iKILL oCUT", "iA iB iKILL oOPEN1 oOPEN2 oCUT"),
    "P023-A": ("oOPEN1 oOPEN2 iA iB oE1 oE2 iKILL oCUT", "iA iB iKILL oCUT oOPEN1 oOPEN2 oE1 oE2"),
    "P023-B": ("oOPEN1 oOPEN2 iA iB iKILL oCUT oLOST -", "iA iB iKILL - oOPEN1 oOPEN2 oCUT oLOST"),
    "P024-Core": ("iRESET oBUSY iA oPASS iB oMISS", "iA iB iRESET oPASS oMISS oBUSY"),
    "P024-A": ("iRESET oBUSY iA oPASS iB oMISS iACC -", "iA iB iACC iRESET oPASS oMISS oBUSY -"),
    "P024-B": ("iRESET oBUSY iA oPASS iB oMISS oSTEP oCLEAR", "iA iB iRESET oSTEP oPASS oMISS oBUSY oCLEAR"),
}


def panel(key, play):
    n, v = int(key[1:4]), key[5:]
    a, b = v == "A", v == "B"
    points, offsets = [], []

    def put(name, x, y, group, inverted=False, shift=0, rise=5.95):
        if name == "-":
            return
        points.append(dict(control=name, x=round(x, 3), y=y, group=group,
                           rotation=180 if inverted else 0))
        if shift:
            # Keep short names close to their own jack. Long names need the
            # full gap between two hanging leads. POLL has no lead above it.
            if name != "iPOLL" and shift > 0:
                left = art.text(0, 0, name[1:], 2.4).bounds[0]
                shift = min(shift, round(2.4-left, 2))
            offsets.append(dict(control=name, dx=shift, dy=-rise))

    def bank(names, x, y, step, group):
        for i, name in enumerate(names.split()):
            put(name, x+i*step, y, group, name.startswith("s") and i % 2)

    if n == 21 and not play and not b:
        # Let the two drummer cables fall outside the shared decision.
        # Point the lane names inward, then stagger the two longer names.
        hp = 6
        put("oSOLOA", 5.6, 63 if a else 78, "Player A")
        put("oSOLOB", 24.4, 63 if a else 78, "Player B")
        put("iA", 5.6, 78 if a else 93, "Player A", shift=3.28)
        put("iB", 24.4, 78 if a else 93, "Player B", shift=-3.2)
        if a:
            put("oLEAD", 5.6, 93, "A first", shift=5.7)
            put("oLAG", 24.4, 93, "B first", shift=-5.1)
        put("oMATCH", 8.4, 108, "Decision", shift=4.55, rise=6.45)
        put("iCLEAR", 21.6, 111, "Reset", shift=-4.1, rise=6.45)
    elif n != 25:
        ports = PATCH[key][play].split()
        rows = len(ports)//2
        if play:
            hp = {21: 14 if b else 12, 22: 12, 23: 15, 24: 14}[n]
            for i, name in enumerate(ports):
                column, row = divmod(i, rows)
                put(name, 6+16*column, 23+row*(28 if rows == 4 else 40),
                    "Source and control" if column == 0 else "Results", shift=7.8 if row else 0)
        else:
            hp = {21: 7, 22: 7 if b else 6, 23: 11 if a else 9 if b else 7,
                  24: 6 if v == "Core" else 9 if a else 7}[n]
            for i, name in enumerate(ports):
                row, column = divmod(i, 2)
                x = (5.2, 18.9)[column] if hp == 6 else 5.7+15.6*column+(hp-7)*2.5
                shift = 6.7 if hp == 6 else 7.6
                put(name, x, 111-(rows-row-1)*16,
                    "Pair "+str(row+1), shift=shift if row else 0)
    if n == 21:
        if play:
            if b:
                bank("sWINA sWINB", 41, 34, 19, "Strike waits")
            else:
                put("sWINDOW", 42, 34, "Meet")
            put("sWIDTH", 53, 91, "Pulse")
        elif b:
            bank("sWINA sWINB sWIDTH", 6, 40, 11.55, "A and B waits then pulse")
        else:
            bank("sWINDOW sWIDTH", 8, 32.5 if a else 40, 14, "Meet then sustain")
    elif n == 22:
        if play:
            bank("sEXPIRE sLENGTH", 39, 44, 15.5, "Deadline and duration")
            put("tARM", 39, 87, "Cue")
            if a:
                put("tTWICE", 54.5, 87, "Count")
        elif b:
            put("tARM", 5.3, 34, "Cue")
            bank("sEXPIRE sLENGTH", 16.3, 33, 12.6, "Expiry and opening")
        else:
            bank("sEXPIRE sLENGTH", 7.5, 33, 15, "Expiry and opening")
            put("tARM", 7.5 if a else 15, 64, "Cue")
            if a:
                put("tTWICE", 22.5, 64, "Count")
    elif n == 23:
        if play:
            bank("sLIFE1 sLIFE2", 41, 35, 24, "Voices")
            put("sGAP", 51.65, 91, "Break")
            put("tAWINS", 40, 82, "Tie")
            if a:
                put("kFADE", 66.45, 85, "Release")
            if b:
                put("tLOCK", 66, 82, "Guard")
        else:
            bank("sLIFE1 sLIFE2 sGAP", 6, 33, 11.55, "Voice limits and break")
            if v == "Core":
                put("tAWINS", 28, 64, "Tie")
            else:
                put("tAWINS", 44 if a else 39.5, 19, "Tie")
            if a:
                put("kFADE", 44, 44, "Release")
            if b:
                put("tLOCK", 39.5, 46, "Guard")
    elif n == 24:
        if play:
            bank("tKEY1 tKEY2 tKEY3", 37, 32, 13.5, "Word")
            bank("sLIMIT sOPEN", 39, 83, 23, "Timing")
            if a:
                put("tHARD", 51, 52, "Accent")
        elif v == "Core":
            bank("sLIMIT sOPEN", 7.5, 33, 15, "Timing")
            bank("tKEY1 tKEY2 tKEY3", 5, 64, 10, "Word")
        else:
            bank("sLIMIT sOPEN", 7, 33, 12, "Timing")
            for i in range(3):
                put("tKEY"+str(i+1), 30, 16+16*i, "Word")
            if a:
                put("tHARD", 40, 34, "Accent")
    else:
        if play:
            hp = 16
            for i in range(4):
                group = "Vote "+str(i+1)
                put("iG"+str(i+1), 6, 20+i*26, group, shift=5 if i else 0)
                put("tUSE"+str(i+1), 21, 20+i*26, group)
            bank("sDWELL sHANG", 38, 36, 16, "Qualification and exit")
            put("kNEED", 70, 34, "Quorum")
            if a:
                put("tEXACT", 70, 67, "Comparison")
            if b:
                put("iPOLL", 74, 72, "Capture")
            bank("oCOUNT oGROUP oJOIN", 37, 106, 16, "Results")
        else:
            hp = 11 if b else 10
            bank("sDWELL sHANG", 7, 33, 14, "Qualification and exit")
            put("kNEED", 38, 23, "Quorum")
            if a:
                put("tEXACT", 38, 47, "Comparison")
            for i in range(4):
                x = (5.2, 18.9, 31.6, 45.3)[i]
                group = "Vote "+str(i+1)
                put("tUSE"+str(i+1), x, 65, group)
                put("iG"+str(i+1), x, 86, group)
            bank("oCOUNT oJOIN oGROUP", 12, 109, 13.25, "Results")
            if b:
                put("iPOLL", 50.2, 109, "Capture", shift=1.2)
    signal, pairs = paths(n, v)
    return hp, points, dict(signal=signal, pairs=pairs, offsets=offsets, faders=adapter.tracks(points))
