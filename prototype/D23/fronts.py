"""Proposed front centres in mm. Paths follow C23 signal and control flow."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play):
    model, change = key.split("-")
    a, b = change == "A", change == "B"
    n = int(model[1:])
    hp = {111: (9, 15), 112: (12, 17), 113: (9, 16),
          114: (12, 17), 115: (9, 17 if a else 15)}[n][play]
    w = widths.WIDTHS[hp]
    parts, offsets, paths = [], [], []
    timing = ["iCLK", "iRST"]
    count = 5 if n in (112, 114) else 4
    start = (24 if n in (112, 113) else 22) if play else (5.75 if hp == 9 else 6)
    end = w-8 if play else w-start
    if play and n == 115 and a:
        end = w-25
    axes = [start + (end-start)*j/(count-1) for j in range(count)]

    # Open the gap above longer legends without displacing the slider grips.
    taps = axes if play else {113: [5.15, 16.05, 27.85, 40.1], 115: [5.15, 17.1, 28.9, 40.1]}.get(n, axes)

    def put(ref, x, y, group, dx=0, dy=-6.55):
        angle = 180 if ref[0] == "s" and int(ref[-1]) % 2 == 0 else 0
        parts.append(dict(control=ref, x=round(x, 3), y=y, rotation=angle, group=group))
        if dx:
            offsets.append(dict(control=ref, dx=round(dx, 3), dy=dy))

    def sockets(rows):
        if play:
            names = sum(rows, [])
            for j, ref in enumerate(names):
                put(ref, 6.5, 19 + j*(15 if len(names) == 7 else 18),
                    "Timing" if j < 2 else "Shared", 8 if ref == "oWROTE" else 6.5 if j else 0)
        else:
            for i, row in enumerate(rows):
                for j, ref in enumerate(row):
                    if count == 5:
                        # Place the lower legends between leads from the first row.
                        x = (7, 19, 37, 49)[j] if not i else (13, 31, 45 if n == 112 else 43, 55)[j]
                        if n == 114 and a and ref in timing:
                            x = 6 if ref == "iCLK" else 20
                        if i and ref in ("oOLD", "oLOOP"):
                            x = 31 if ref == "oOLD" else 43
                        dx = 0
                    else:
                        pitch = taps[j+1]-taps[j]
                        # The lower sockets occupy the gaps between the tap cords.
                        # Offset timing names towards their own jack within the gap.
                        if i:
                            x = taps[j] + pitch/2
                            dx = 0
                        else:
                            x = taps[j]
                            dx = {"iCLK": 4.9, "iRST": 4.8, "iIN": 4.2,
                                  "iDRY": 5.1, "oMEAN": 6.15}[ref]
                    put(ref, x, 109-(len(rows)-1-i)*(15 if a and n in (111, 115) else 17),
                        "Timing" if ref in timing else "Shared", dx)

    if n == 111:
        pairs = [["sGAIN2", "sGAIN3"]] + ([["sGAIN2", "tKEEP2"]] if a else [])
        replies = ["oNOW", "oLAST"] + (["oDIFF"] if b else [])
        sockets([timing, replies])
        for j, x in enumerate(axes, 1):
            gain, src, keep = f"sGAIN{j}", f"iIN{j}", f"tKEEP{j}"
            lane = f"Sample {j}"
            put(gain, x, 38 if play and a else 43 if play else 48 if a else 37, lane)
            if a:
                put(keep, x, 74 if play else 17, lane)
                paths.append([keep, "time", "route", "oLAST"])
            put(src, x, 101 if play else 79 if a else 72, lane)
            for out in replies:
                paths.append([src, gain, "route", "time", "route", out])
        paths += [[ref, "time", "route", "oNOW"] for ref in timing]
    elif n == 112:
        pairs = [["sV4", "tINK4"], ["tINK4", "tINK5"]]
        sockets([timing + ["iPEN"] + (["iWIPE"] if a else []),
                 ["oLIVE", "oCOPY"] + (["oWROTE"] if b else [])])
        for j, x in enumerate(axes, 1):
            val, arm = f"sV{j}", f"tINK{j}"
            lane = f"Mark {j}"
            put(val, x, 63 if play else 37, lane)
            put(arm, x, 23 if play else 71, lane)
            paths += [[val, "route", "oLIVE"], [val, "route", "time", "route", "oCOPY"],
                      [arm, "time", "route", "oCOPY"]]
            if b:
                paths.append([arm, "time", "oWROTE"])
        paths += [["iPEN", "route", "time", "route", "oCOPY"]]
        paths += [[ref, "time", "route", "oCOPY"] for ref in timing + (["iWIPE"] if a else [])]
    elif n == 113:
        pairs = [["iLOAD", "sLOSS4"], ["sLOSS3", "sLOSS4"]]
        sockets([timing + (["iDRY"] if a else ["oMEAN"] if b else []),
                 ["iIN", "iLOAD", "oREAD"]])
        for j, x in enumerate(axes, 1):
            loss, tap = f"sLOSS{j}", f"oCELL{j}"
            lane = f"Tail {j}"
            put(loss, x, 45 if play else 38, lane)
            put(tap, taps[j-1], 93 if play else 73, lane)
            paths += [["iIN", "route", tap], [loss, "route", tap], [loss, "route", "oREAD"]]
            if b:
                paths.append([loss, "route", "oMEAN"])
        paths += [[ref, "route", "oREAD"] for ref in ["iLOAD"] + (["iDRY"] if a else [])]
        paths += [[ref, "time", "route", "oREAD"] for ref in timing]
    elif n == 114:
        pairs = [["sDUB2", "sDUB3"], ["sDUB3", "sDUB4"], ["sDUB2", "sDUB4"]]
        sockets([timing + ["iIN", "iHOLD"], (["iUNDO"] if a else []) + ["oOLD", "oLOOP"]])
        for j, x in enumerate(axes, 1):
            weight = f"sDUB{j}"
            put(weight, x, 60 if play and b else 51 if play else 37 if b else 45, f"Overdub {j}")
            paths.append([weight, "time", "route", "oLOOP"])
        if b:
            put("tODD", axes[0] if play else axes[2], 22 if play else 71, "Lap policy")
            pairs.append(["sDUB2", "tODD"])
        paths += [["iIN", "route", "time", "route", "oLOOP"]]
        paths += [[ref, "time", "route", "oLOOP"] for ref in timing + ["iHOLD"] + (["tODD"] if b else [])]
        paths += [[ref, "time", "route", "oOLD"] for ref in timing + (["iUNDO"] if a else [])]
    else:
        pairs = [["sOPEN2", "sOPEN3"]]
        sockets([timing + ["iIN"], ["oSCAN", "oSHUT"] + (["oAIR"] if b else [])])
        if a:
            put("kLAG", w-10 if play else w/2, 43 if play else 18, "Delay")
            pairs.append(["kLAG", "sOPEN3"])
            paths.append(["kLAG", "route", "oSHUT"])
        for j, x in enumerate(axes, 1):
            length, hold = f"sOPEN{j}", f"oH{j}"
            lane = f"Window {j}"
            put(length, x, 44 if play else 49 if a else 37, lane)
            put(hold, taps[j-1], 94 if play else 80 if a else 71, lane)
            paths += [["iIN", "route", hold], [length, "route", hold], [length, "route", "oSHUT"]]
            if b:
                paths.append([length, "route", "oAIR"])
        paths += [["iIN", "route", "oSCAN"]]
        paths += [[ref, "time", "route", "oSCAN"] for ref in timing]
    return hp, parts, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
