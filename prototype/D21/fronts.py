"""Panel millimetres, independent functional routes and hand targets."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder


def paths(model, a, b):
    lines = []

    def join(starts, via, ends):
        for start in starts.split():
            for end in ends.split():
                lines.append([start, *via.split(), end])

    clocks = "iCLK iRST"
    if model == 101:
        events = clocks + " iNEXT" + (" kLIMIT" if b else "")
        join(events, "time route", "oHIT")
        for i in range(1, 6):
            join(f"iWAIT{i}", "time route", "oHIT" + (" oPARK" if a else ""))
            join(f"sV{i}", "route", "oCV")
    if model == 102:
        outputs = "oOUT oREST" if a else "oOUT"
        join(clocks, "time route", "oLAP")
        join("iBED", "route", outputs)
        for i in range(1, 7):
            join(f"iIN{i} sMIX{i}", "route", outputs)
        if b:
            join("tDARK", "sense route", outputs)
    if model == 103:
        join(clocks, "time route", "oFIX")
        join("iWAVE", "route", "oCV" + (" oFREE" if b else ""))
        for i in range(1, 6):
            join(f"iLAND{i}", "time route", "oFIX")
            join(f"iLAND{i}", "route", "oCV")
            join(f"sAMT{i}", "route", "oCV" + (" oFREE" if b else ""))
        if a:
            join("iWAVE", "route kGLIDE route", "oCV")
    if model == 104:
        winners = "oHIT oSKIP" + (" oWHO" if a else "")
        join(clocks, "time route", winners)
        for i in range(1, 5):
            join(f"tYES{i}", "sense time route", winners)
            join(f"iASK{i}", "time route", winners)
            join(f"sV{i}", "time route", "oCV")
        if b:
            join("iALL", "time route", "oHIT")
    if model == 105:
        join("iIN", "route", "oOUT" + (" oTAKE" if b else ""))
        join(clocks, "time route", "oOPEN")
        for i in range(1, 7):
            join(f"iKEY{i} sDEP{i}", "route time route", "oOPEN oOUT" + (" oTAKE" if b else ""))
        if a:
            join("tLIFT", "time route", "oOPEN oOUT")
    return lines


def panel(key, play):
    number, version = key.split("-")
    n = int(number[1:])
    a, b = version == "A", version == "B"
    hp = {101: (12, 18), 102: (14, 20),
                   103: (12, 18), 104: (11 if not (a or b) else 12, 16),
                   105: (14, 20)}[n][play]
    w = widths.WIDTHS[hp]
    parts, offsets = [], []

    def put(ref, x, y, group, dx=0, dy=-6.55):
        reverse = ref.startswith("s") and int(ref[-1]) % 2 == 0
        parts.append(dict(control=ref, x=round(x, 3), y=y,
                          rotation=180 if reverse else 0, group=group))
        if dx:
            offsets.append(dict(control=ref, dx=round(dx, 3), dy=dy))

    extra = None
    if n == 101:
        strip, source, count = "sV", "iWAIT", 5
        bus = ["iNEXT", "oHIT", "oCV"] + (["oPARK"] if a else [])
        pairs = [["sV3", "iWAIT3"], ["sV3", "iNEXT"]]
        if b:
            extra = "kLIMIT"
    elif n == 102:
        strip, source, count = "sMIX", "iIN", 6
        bus = ["iBED", "oLAP", "oOUT"] + (["oREST"] if a else [])
        pairs = [["sMIX5", "iIN5"]]
        if b:
            extra = "tDARK"
    elif n == 103:
        strip, source, count = "sAMT", "iLAND", 5
        bus = ["iWAVE", "oFIX", "oCV"] + (["oFREE"] if b else [])
        pairs = [["iLAND1", "sAMT2"]]
        if a:
            extra = "kGLIDE"
    elif n == 104:
        strip, source, count = "sV", "iASK", 4
        bus = (["iALL"] if b else []) + ["oSKIP", "oHIT", "oCV"] + (["oWHO"] if a else [])
        pairs = [["tYES2", "sV2"], ["tYES2", "iASK3"]]
    else:
        strip, source, count = "sDEP", "iKEY", 6
        bus = ["iIN", "oOPEN", "oOUT"] + (["oTAKE"] if b else [])
        pairs = [["sDEP3", "iKEY3"]]
        if a:
            extra = "tLIFT"

    common = ["iCLK", "iRST"] + bus
    # Let a hanging lead run through the gap between two common names.
    if n == 104:
        jack_x = [10, 20.5, 40, 50.5] if len(common) == 6 else [10, 21.6, 33.8, 45.4]
    elif count == 5 and len(common) == 6:
        jack_x = ([9.4, 19.05, 30.45, 40.1, 49.75] if n == 101 else
                  [9.6, 19.25, 31.65, 41.3, 50.95])
    elif count == 5:
        jack_x = [5.6, 16.5, 27, 39.6, 50.2]
    else:
        jack_x = [5.65, 16.35, 26.7, 38.95, 50.75, 60.6]
    gaps = [(x+y)/2 for x, y in zip(jack_x, jack_x[1:])]
    if len(common) > count:
        labels = [4.3, *gaps, w-3.95]
        if n == 104 and len(common) == 6:
            labels[2:3] = [25.8, 34.8]
    else:
        labels = gaps + [w-4.4]
        if len(common) < count:
            del labels[3]
            if n == 105:
                labels[3] = gaps[3]

    for i, ref in enumerate(common):
        group = "Transport" if i < 2 else "Common input" if ref.startswith("i") else "Returns"
        if play:
            put(ref, 7, 19 + i * (18 if len(common) == 6 else 21), group, 6.5 if i else 0)
        else:
            x = 5.25+i*(w-10.5)/(len(common)-1) if len(common) > count else 11+i*(w-16.3)/(len(common)-1)
            if len(common) < count:
                x = labels[i] if i < 4 else w-5.15
            put(ref, x, 108+3*(i%2), group, labels[i]-x)

    if extra:
        put(extra, w-13 if play else w/2, 19, "Deadline" if n == 101 else
            "Release" if n == 103 else "Empty steps" if n == 102 else "Response")
        pairs.append([extra, pairs[0][0] if n != 103 else "sAMT1"])

    for j in range(count):
        i = j+1
        f, jack = strip+str(i), source+str(i)
        group = {101: "Cue", 102: "Insert", 103: "Landing", 104: "Vote", 105: "Key"}[n]+f" {i}"
        x = 23 + (w-31)*j/(count-1) if play else (8 if count == 5 and len(common) == 6 else 5.7) + j*11.15
        y = 52 if extra else 39
        lower = 85 if extra else 76
        if play:
            y, lower = (54 if extra else 44), 96
            if n == 102:
                y += 4 if i == 5 else 0
                lower += 9 if i == 5 else 0
            if n == 103 and i == 1:
                lower = 106
            if n == 105:
                x += 1.8 if i >= 4 else 0
        if n == 104:
            x = x if play else 10 + (w-20)*j/3
            y, lower = (57, 101) if play else (35, 87)
            put(f"tYES{i}", x, 20 if play else 68, group)
        put(f, x, y, group)
        bounce = 0
        if not play:
            if count == 5 and len(common) == 6 and i % 2 == 0:
                bounce = 4
            elif count == 6 and i == 6:
                bounce = 3
        put(jack, x if play else jack_x[j], lower + bounce, group)

    intent = dict(signal=paths(n, a, b), offsets=offsets, pairs=pairs,
                  faders=adapter.tracks(parts))
    if key == "P101-B":
        intent["sectors"] = {"control": "kLIMIT", "count": 8, "provisional": True}
    return hp, parts, intent
