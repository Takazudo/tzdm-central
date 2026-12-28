"""Front coordinates in millimetres and functional contour witnesses."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play):
    model, change = key.split("-")
    a, b = change == "A", change == "B"
    n = int(model[1:])
    hp = {106: (14, 20), 107: (18, 23), 108: (12, 19 if b else 16),
          109: (11, 16), 110: (14, 20)}[n][play]
    w = widths.WIDTHS[hp]
    parts, offsets, paths = [], [], []
    pairs = []

    def put(ref, x, y, group, dx=0, dy=-6.55):
        angle = 180 if ref.startswith("s") and int(ref[-1]) % 2 == 0 else 0
        parts.append(dict(control=ref, x=round(x, 3), y=y, rotation=angle, group=group))
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=dy))

    def spine(names, x=7):
        for j, ref in enumerate(names):
            put(ref, x, 19 + j * (18 if len(names) > 5 or n == 109 else 22), "Clock" if j < 2 else "Shared",
                0 if not j else 6.2 if n != 109 else 5.1)

    def lane(j, count, start=5.9, end=None):
        return start + (j-1) * ((end or w-5.9)-start)/(count-1)

    def bottom(names, axes):
        for j, (ref, x) in enumerate(zip(names, axes, strict=True)):
            put(ref, x, 109, "Clock" if j < 2 else "Shared", -4 if n == 109 and ref in ("oTAIL", "iBYP") else 0)

    clocks = ["iCLK", "iRST"]
    if n in (106, 110):
        rank = n == 106
        extra = (["iFREEZ"] if rank else ["iLOCK"]) if a else (
            (["oRANK"] if rank else ["oPAIR"]) if b else [])
        common = ["oLAP", "oBUS"] if rank else ["oNEXT", "oOUT"]
        # Leave a vacant centre in Core. The change occupies its own socket.
        if play:
            spine(clocks + extra + common)
        else:
            bottom(clocks + extra + common, [11.8, 23.6] + ([35.1] if extra else []) + [47.2, 59])
        pairs = [["sR1", "sR6"]] if rank else [["sFADE6", "iIN6"]]
        for j in range(1, 7):
            x = lane(j, 6, 21, w-8) if play else (5.7, 17.2, 28.7, 41.7, 53.0, 64.3)[j-1] if rank else lane(j, 6)
            group = ("Voice " if rank else "Leaving ") + str(j)
            f = ("sR" if rank else "sFADE")+str(j)
            source = f"iIN{j}"
            drop = 15 if play and not rank and j == 6 else 0
            put(f, x, (43 if play else 37)+drop, group)
            if rank:
                gate = f"oG{j}"
                put(source, x, 104 if play else 71, group, 4.7 if play else 0)
                put(gate, x, 80 if play else 89, group, 0 if play else 4.0)
                paths += [[f, "time", gate], [source, "route", "oBUS"]]
                if b:
                    paths.append([f, "time", "route", "oRANK"])
            else:
                put(source, x, (87 if play else 79)+drop, group)
                paths += [[f, "time", "oNEXT"], [source, "route", "oOUT"]]
                if b:
                    paths.append([source, "route", "oPAIR"])
        paths += [[k, "time", common[0]] for k in clocks + (extra if a else [])]
    elif n == 107:
        names = clocks + ["iIN", "oDRY"] + (["oWET"] if b else []) + ["oPOS"]
        if play:
            spine(names)
        else:
            bottom(names, [11.6, 22.9, 34.3, 57] + ([68.4] if b else []) + [79.7])
        pairs = [["sLV1", "sLV8"]]
        for j in range(1, 9):
            x = 21 + 11.65*(j-1) + (6 if j > 4 else 0) if play else lane(j, 8)
            group = f"Destination {j}"
            f = f"sLV{j}"
            put(f, x, 50 if a else 43, group)
            put(f"oOUT{j}", x, 96 if play else 85, group)
            paths.append(["iIN", f, "route", f"oOUT{j}"])
            if b:
                paths.append([f, "route", "oWET"])
        if a:
            put("tTAIL", 64.75 if play else w/2, 18, "Memory")
            paths.append(["tTAIL", "time", "route", "oOUT1"])
        paths += [[k, "time", "hand", "route", "oPOS"] for k in clocks]
        paths.append(["iIN", "route", "oDRY"])
    elif n == 108:
        pairs = [["sPAN3", "tSWP3"]]
        if play:
            spine(clocks + ["iA", "iB", "oL", "oR"])
            if a:
                put("oDIFF", 23, 109, "Difference")
        else:
            for ref, x in zip(clocks + ["iA", "iB"], (6, 18, 36, 48)):
                put(ref, x, 95, "Clock" if ref in clocks else "Sources")
            for ref, x in zip(["oL", "oR", "oDIFF"], [30, 42] + ([54] if a else [])):
                put(ref, x, 110, "Stereo")
        if b:
            put("kSLEW", w-9.25 if play else w/2, 59 if play else 17, "Glide")
            pairs.append(["sPAN3", "kSLEW"])
        for j in range(1, 6):
            group = f"Beat {j}"
            x = 20 + (j-1)*12.8 if play else lane(j, 5)
            f, switch = f"sPAN{j}", f"tSWP{j}"
            put(f, x, 62 if play else (48 if b else 38), group)
            put(switch, x, 23 if play else (79 if b else 71), group)
            paths.append([f, switch, "route"] + (["kSLEW", "route"] if b else []) + ["oL"])
        paths += [[k, "time", "hand", "route", "oR"] for k in clocks]
        paths += [[src, "route", out] for src in ("iA", "iB")
                  for out in ["oL", "oR"] + (["oDIFF"] if a else [])]
    else:
        names = clocks + ["oHIT", "iIN", "oOUT"] + (["oTAIL"] if a else ["iBYP"] if b else [])
        if play:
            bottom(clocks + ["iIN", "oOUT"] + names[5:] + ["oHIT"],
                   [6, 18, 36, 54] + ([64.5] if a or b else []) + [75])
        else:
            spine(names, 5.2)
        pairs = [["sSEND3", "iR3"]]
        for j in range(1, 5):
            x = 13 + 18*(j-1) if play else 15.85 + 11.14*(j-1)
            group = f"Loop {j}"
            f, send, ret = f"sSEND{j}", f"oS{j}", f"iR{j}"
            put(f, x, 37 if play else 41, group)
            put(send, x, 89 if play else 75, group, 4.2 if play else 0)
            put(ret, x, 71 if play else 96, group, 0 if play else 3.8)
            paths += [["iIN", "route", send], [ret, f, "route", "oOUT"]]
            if a:
                paths.append([ret, "route", "oTAIL"])
        paths += [[k, "time", "oHIT"] for k in clocks]
        if b:
            paths.append(["iBYP", "time", "route", "oOUT"])
    return hp, parts, dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
