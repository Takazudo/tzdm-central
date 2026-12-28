"""Panel study in millimetres, with explicit C24 signal and gesture witnesses."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
rendering = import_module("prototype.panel-tools.render")
ladder = import_module("prototype.panel-tools.evidence").ladder


def panel(key, play):
    model, version = key.split("-")
    n = int(model[1:])
    a, b = version == "A", version == "B"
    hp = {116: (14, 18), 117: (12, 17),
          118: (11, 18),
          119: (12, 18 if b else 17), 120: (12 if a else 11, 18)}[n][play]
    w = widths.WIDTHS[hp]
    parts, offsets, paths, pairs = [], [], [], []

    def place(ref, x, y, group, dx=0):
        swap = ref.startswith("s") and int(ref[-1]) % 2 == 0
        parts.append(dict(control=ref, x=round(x, 3), y=y, rotation=180 if swap else 0, group=group))
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=-6.55))

    def sockets(names, axes=None, y=109):
        for j, name in enumerate(names):
            if axes is None:
                x, ordinate = 6.8, 19 + j*(18 if len(names) == 6 else 22)
            else:
                x, ordinate = axes[j], y
            group = "Timing" if name in clocks else "Patch" if name.startswith("i") else "Listen"
            place(name, x, ordinate, group, 6.5 if j and axes is None else 0)

    clocks = ["iCLK", "iRST"]
    if n == 116:
        common = clocks + (["iPEAK"] if b else []) + ["oMIX", "oHIT"]
        sockets(common, None if play else [11.8, 23.6] + ([35.4] if b else []) + [47.2, 59])
        for j in range(1, 7):
            x = 21 + (j-1)*12.8 if play else 5.9 + (j-1)*11.8
            group = f"Tail {j}"
            dec, env = f"sDEC{j}", f"oENV{j}"
            place(dec, x, (57 if a else 46) if play else 36, group)
            place(env, x, 104 if play else 89, group)
            paths += [[dec, "path", env], [dec, "path", "oMIX"]]
            if a:
                place(f"tCUT{j}", x, 21 if play else 69, group)
                paths.append([f"tCUT{j}", "time", "path", f"oENV{(j-2)%6+1}"])
            if b:
                paths.append(["iPEAK", "path", env])
        paths += [[k, "time", "oHIT"] for k in clocks]
        pairs = [["sDEC2", "sDEC3"], ["sDEC1", "tCUT1" if a else "sDEC3"]]
    elif n == 117:
        sockets(clocks + ["oHIT", "oACC", "oEND"], None if play else [6,18,30,42,54])
        if a:
            place("kLEAN", w-10 if play else w/2, 93 if play else 18, "Burst timing")
            paths.append(["kLEAN", "path", "time", "oHIT"])
        for j in range(1, 6):
            x = 21 + (j-1)*(12 if a else 14) if play else 6.3+(j-1)*12
            group = f"Burst {j}"
            rep, on = f"sREP{j}", f"tON{j}"
            place(rep, x, 58 if play else 50 if a or b else 41, group)
            place(on, x, 21 if play else 84 if a or b else 76, group)
            paths += [[rep, "path", "time", "oEND"], [on, "time", "oHIT"]]
            if b:
                place(f"tFLIP{j}", x, 97 if play else 18, group)
                paths.append([f"tFLIP{j}", "time", "path", "oACC"])
        paths += [[k, "time", "oHIT"] for k in clocks]+[["iCLK", "time", "path", "oACC"]]
        pairs = [["sREP4", "tON4"]]
        if a or b:
            pairs.append(["tON4", "kLEAN" if a else "tFLIP4"])
    elif n == 119:
        inputs = clocks + ["iTEXT"] + (["iSWAP"] if b else [])
        out = ["oGATE", "oPASS", "oGAP"]
        if play:
            sockets(inputs + out[:1] if b else inputs + out)
            if b:
                sockets(out[1:], [24, 38])
        else:
            sockets(inputs, [6,18,36,48], 93)
            sockets(out, [12,30,42], 110)
        for j in range(1, 6):
            width = f"sWIDTH{j}"
            group = f"Window {j}"
            x = 21 + (j-1)*14 + (3 if j >= 4 else 0) if play else 6.3+(j-1)*12
            place(width, x, 60 if play else 37, group)
            paths.append([width, "path", "time", "oGATE"])
            if a:
                place(f"tBACK{j}", x, 22 if play else 70, group)
                paths.append([f"tBACK{j}", "time", "oGATE"])
        paths += [[k, "time", "oGATE"] for k in clocks]
        paths += [[k, "time", target] for k in inputs[2:] for target in out[1:]]
        pairs = [["sWIDTH3", "sWIDTH4"]]+([["sWIDTH4", "tBACK4"]] if a else [])
    else:
        bow = n == 118
        extra = ["iSNAP"] if bow and a else ["iDEFER"] if not bow and b else []
        out = ["oRAW", "oBOW", "oNEAR"] if bow else ["oDOWN", "oA", "oUP", "oB"]
        if play:
            sockets(clocks + extra + (out[:2] if not bow and b else out))
            if len(extra+out) > 4:
                sockets(out[2:], [24, 42.7])
        elif (bow and b) or (not bow and a):
            sockets(clocks + out, [5.5,16.6,27.7,38.8,49.9] if bow else [5.05,15.15,25.25,35.35,45.45,55.55], 110)
        else:
            sockets(clocks + extra, [5.1,18.0,29], 96)
            sockets(out, [11.55,23.6,34.8,46], 110)
        if bow and b:
            place("kBAND", 65 if play else w/2, 99 if play else 17, "Arrival band")
            paths.append(["kBAND", "path", "time", "oNEAR"])
        # The shared dial or mute row takes the top of Compact.
        # Alternate low dials while keeping each shaft on its fader axis.
        if play:
            level_y, dial_y, stagger = 58, 22, 0
        elif bow and b:
            level_y, dial_y, stagger = 48, 78, 14
        elif not bow and a:
            level_y, dial_y, stagger = 49, 79.5, 12
        else:
            level_y, dial_y, stagger = 35, 65.5, 14
        for j in range(1, 5):
            x = 24 + (j-1)*18.7 if play else 9.4 + (j-1)*(w-18.8)/3
            group = ("Destination " if bow else "Press and release ") + str(j)
            level, dial = f"sV{j}", ("kGL" if bow else "kREL")+str(j)
            place(level, x, level_y, group)
            place(dial, x, dial_y + (stagger if j % 2 == 0 else 0), group)
            paths += [[level, "path", "oRAW" if bow else "oA"], [dial, "path", "oBOW" if bow else "oB"]]
            if bow:
                paths.append([dial, "path", "time", "oNEAR"])
            elif a:
                place(f"tMUTE{j}", x, 98 if play else 18, group)
                paths.append([f"tMUTE{j}", "time", "oUP"])
        paths += [[k, "time", "oNEAR" if bow else "oDOWN"] for k in clocks]
        if bow and a:
            paths.append(["iSNAP", "time", "path", "oBOW"])
        if not bow:
            paths.append(["iDEFER", "path", "time", "oUP"] if b else ["iCLK", "time", "oUP"])
        pairs = [["sV2", "kGL2"]] if bow else [["sV3", "kREL3"]]
        if bow and b:
            pairs.append(["kGL2", "kBAND"])
        if not bow and a:
            pairs.append(["kREL3", "tMUTE3"])
    intent = dict(signal=paths, pairs=pairs, offsets=offsets, faders=adapter.tracks(parts))
    if n == 117:
        intent["sectors"] = dict(bank="REP", count=5, lean=a, provisional=True)
    return hp, parts, intent
