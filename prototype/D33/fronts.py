"""Hand placements in millimetres. Each study has its own way to be held."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

ZONES = {
    "P161": {"kDIV": ["1/4", "1/2", "1", "2", "3", "4"]},
    "P162": {"kDIV": ["1", "2", "4", "8"]},
    "P163": {"kBARS": ["1", "2", "3", "4"]},
    "P164": {},
    "P165": {"kMIN": ["0", "1", "2", "3", "4", "8"], "kMAX": ["1", "2", "3", "4", "8", "OFF"]},
}
# What each output listens to. The order of a path follows the block diagram of the version.
SOURCES = {
    "P161": {"oOUT": "iGATE iCLK iRESET sPULL kDIV tDROP", "oWAIT": "iGATE iCLK sPULL kDIV tDROP", "oHELD": "iPITCH iGATE"},
    "P162": {"oOUT": "iHIT iCLK sSWING kDIV kWIDTH iS-CV tLATE", "oGRID": "iCLK iRESET sSWING kDIV iS-CV", "oMISS": "iHIT iCLK tLATE"},
    "P163": {"oPLAY": "iHIT iCLK iRESET iCLEAR sTIGHT kBARS tOVER sTHIN", "oDOWN": "iCLK iRESET kBARS", "oLOST": "iHIT iCLK sTHIN"},
    "P164": {"oBEAT": "iCLK iRESET sRATE kCATCH iR-CV tTRIP", "oRAMP": "iCLK iRESET sRATE kCATCH iR-CV",
             "oTRUE": "iCLK sRATE kCATCH tTRIP", "oRATIO": "iCLK sRATE kCATCH tTRIP"},
    "P165": {"oOUT": "iGATE iCLK sROUND kMIN kMAX tTIE iR-CV", "oEXTRA": "iGATE iCLK sROUND kMIN iR-CV", "oSHORT": "iGATE iCLK kMAX"},
}
PAIRS = {"P161": [("sPULL", "kDIV"), ("sPULL", "tDROP")], "P162": [("sSWING", "kWIDTH"), ("sSWING", "kDIV"), ("sSWING", "tLATE")],
         "P163": [("sTIGHT", "kBARS"), ("sTIGHT", "sTHIN"), ("sTIGHT", "tOVER")], "P164": [("sRATE", "kCATCH"), ("sRATE", "tTRIP")],
         "P165": [("sROUND", "kMIN"), ("sROUND", "kMAX"), ("sROUND", "tTIE")]}
CV, FROM_CONVERTER = {"iS-CV", "iR-CV"}, {"oHELD", "oRATIO"}


def paths(study, ids):
    found = []
    for out, sources in SOURCES[study].items():
        for source in sources.split():
            if out not in ids or source not in ids:
                continue
            if source == "iPITCH":
                found.append([source, "pitch", out])
                continue
            way = ["path", "clock"] if source[0] in "sk" or source in CV else ["clock"]
            way += ["pitch"] if out in FROM_CONVERTER else ["path"] if out == "oRAMP" else []
            found.append([source, *way, out])
    return found


# version -> HP, {control: (x, y, group)}
def compact(study, v):
    """One cable column on the left, all hands in one lane beside it. The order of the lane is the order of the work."""
    left = 5.4
    jacks, hands = {
        # Choose the grid once at the top, then keep one thumb on PULL.
        "P161-Core": ({"iGATE": 15.8, "iCLK": 43.5, "iRESET": 58.5, "oWAIT": 92, "oOUT": 109},
                      {"kDIV": (19.4, 26.5, "Grid"), "sPULL": (20, 68, "Pull")}),
        "P161-A": ({"iGATE": 15.8, "iCLK": 43.5, "iRESET": 58.5, "oWAIT": 92, "oOUT": 109},
                   {"kDIV": (19.4, 26.5, "Grid"), "sPULL": (20, 65, "Pull"), "tDROP": (20, 98, "Pull")}),
        "P161-B": ({"iGATE": 15.8, "iPITCH": 42.4, "iCLK": 56.18, "iRESET": 69.96, "oWAIT": 83.74, "oHELD": 97.52, "oOUT": 111.3},
                   {"kDIV": (19.4, 26.5, "Grid"), "sPULL": (20, 68, "Pull")}),
        # SWING first, because it is ridden. The two set-once dials sit under the wrist.
        "P162-Core": ({"iHIT": 17, "iCLK": 32, "iRESET": 47, "oGRID": 94, "oOUT": 110},
                      {"sSWING": (20, 37, "Swing"), "kDIV": (19.6, 74, "Grid"), "kWIDTH": (20.4, 101, "Shot")}),
        "P162-A": ({"iHIT": 17, "iCLK": 31, "iS-CV": 45, "iRESET": 59, "oGRID": 94, "oOUT": 110},
                   {"sSWING": (20, 37, "Swing"), "kDIV": (19.6, 74, "Grid"), "kWIDTH": (20.4, 101, "Shot")}),
        "P162-B": ({"iHIT": 17, "iCLK": 31, "iRESET": 45, "oMISS": 59, "oGRID": 97.4, "oOUT": 111.3},
                   {"sSWING": (20, 33, "Swing"), "tLATE": (20, 65, "Window"), "kDIV": (19.6, 82.8, "Grid"), "kWIDTH": (20.4, 103.5, "Shot")}),
        # Four input cables beside TIGHT, the two sends beside BARS.
        "P163-Core": ({"iHIT": 16.5, "iCLEAR": 31, "iCLK": 45, "iRESET": 59, "oDOWN": 78, "oPLAY": 110},
                      {"sTIGHT": (20, 40, "Time"), "kBARS": (19.8, 92, "Loop")}),
        "P163-A": ({"iHIT": 16.5, "iCLEAR": 31, "iCLK": 45, "iRESET": 59, "oDOWN": 74, "oPLAY": 111.5},
                   {"tOVER": (21, 22, "Loop"), "sTIGHT": (20, 52.4, "Time"), "kBARS": (19.8, 93, "Loop")}),
        "P163-B": ({"iHIT": 16.5, "iCLEAR": 31, "iCLK": 45, "iRESET": 59, "oLOST": 78, "oDOWN": 94, "oPLAY": 110},
                   {"sTIGHT": (20.6, 38, "Time"), "sTHIN": (34.7, 38, "Weight"), "kBARS": (28, 88, "Loop")}),
        # RATE on top, CATCH below: find the speed, then close the hand.
        "P164-Core": ({"iCLK": 17, "iRESET": 32, "oTRUE": 64, "oRAMP": 95, "oBEAT": 110},
                      {"sRATE": (20, 40, "Speed"), "kCATCH": (20.4, 76, "Lock")}),
        "P164-A": ({"iCLK": 17, "iRESET": 32, "iR-CV": 47, "oTRUE": 62, "oRAMP": 95, "oBEAT": 110},
                   {"sRATE": (20, 40, "Speed"), "kCATCH": (20.4, 76, "Lock")}),
        "P164-B": ({"iCLK": 17, "iRESET": 32, "oRATIO": 47, "oTRUE": 62, "oRAMP": 95, "oBEAT": 110},
                   {"sRATE": (20, 40, "Speed"), "kCATCH": (20.4, 76, "Lock"), "tTRIP": (20, 105, "Lock")}),
        # The ceiling on top, the floor at the bottom, the end of the note between them.
        "P165-Core": ({"iGATE": 17, "iCLK": 40, "oEXTRA": 75, "oOUT": 111},
                      {"kMAX": (19.1, 24, "Limit"), "sROUND": (20, 60, "End"), "kMIN": (19.1, 97, "Limit")}),
        "P165-A": ({"iGATE": 17, "iCLK": 41, "oEXTRA": 63, "oOUT": 93},
                   {"kMAX": (19.1, 23.5, "Limit"), "sROUND": (20, 55, "End"), "tTIE": (20, 86, "End"), "kMIN": (19.1, 104.3, "Limit")}),
        "P165-B": ({"iGATE": 17, "iCLK": 40, "iR-CV": 54, "oSHORT": 68, "oEXTRA": 82, "oOUT": 111},
                   {"kMAX": (19.1, 24, "Limit"), "sROUND": (20, 60, "End"), "kMIN": (19.1, 97, "Limit")}),
    }[f"{study}-{v}"]
    return 8 if "sTHIN" in hands else 6, {**{ref: (left, y, "Cable column") for ref, y in jacks.items()}, **hands}


WIDE = {f"P{n}-{v}": hp for n, row in ((161, (8, 8, 9)), (162, (10, 10, 10)), (163, (9, 9, 10)), (164, (7, 9, 9)), (165, (11, 11, 11)))
        for v, hp in zip(("Core", "A", "B"), row)}
# Names that step away from the lead of an upper socket.
ASIDE = {"P161-B": {"iPITCH": -.7, "iRESET": .9}, "P163-Core": {"iCLEAR": -.9, "iRESET": .9}, "P163-A": {"iCLEAR": -.9, "iRESET": .9},
         "P164-A": {"iRESET": -.9}, "P164-B": {"iRESET": -.9, "oRATIO": .9}}


def play(study, v):
    """Hands above, cables below in two staggered rows."""
    hp = WIDE[f"{study}-{v}"]
    w = widths.WIDTHS[hp]

    def rail(w, low, high, edge=6.2, y=110., rise=15.):
        points, step = {}, (w - 2 * edge) / (len(low) - 1)
        for i, ref in enumerate(low):
            points[ref] = (edge + i * step, y, "Patch rail")
        for i, ref in enumerate(high):
            points[ref] = (edge + (len(low) - 1 - len(high) + i + .5) * step, y - rise, "Patch rail")
        return points

    if study == "P161":
        low, high = ["iGATE", "iCLK", "iRESET"], ["oWAIT", "oOUT"]
        if v == "B":
            low, high = ["iPITCH", "iGATE", "iCLK", "iRESET"], ["oWAIT", "oHELD", "oOUT"]
        hands = {"sPULL": (w - 10, 42, "Pull"), "kDIV": (11.5, 26, "Grid")}
        if v == "A":
            hands["tDROP"] = (13, 58, "Pull")
        return hp, {**rail(w, low, high, 5.6 if v == "B" else 6.2), **hands}
    if study == "P162":
        low, high = ["iHIT", "iCLK", "iRESET"], ["oGRID", "oOUT"]
        if v == "A":
            low = ["iHIT", "iCLK", "iS-CV", "iRESET"]
        if v == "B":
            low, high = ["iHIT", "iCLK", "iRESET", "oGRID"], ["oMISS", "oOUT"]
        hands = {"sSWING": (w / 2, 40, "Swing"), "kDIV": (10.6, 40, "Grid"), "kWIDTH": (w - 10.6, 40, "Shot")}
        if v == "B":
            hands["tLATE"] = (10.6, 68, "Window")
        return hp, {**rail(w, low, high), **hands}
    if study == "P163":
        low, high = ["iHIT", "iCLEAR", "iCLK", "iRESET"], ["oDOWN", "oPLAY"] if v != "B" else ["oLOST", "oDOWN", "oPLAY"]
        hands = {"sTIGHT": (11, 44, "Time"), "kBARS": (w - 13, 50, "Loop")}
        if v == "A":
            hands["tOVER"] = (w - 13, 24, "Loop")
        if v == "B":
            hands = {"sTIGHT": (10, 42, "Time"), "sTHIN": (w - 10, 42, "Weight"), "kBARS": (w / 2, 30, "Loop")}
        return hp, {**rail(w, low, high), **hands}
    if study == "P164":
        low, high = ["iCLK", "iRESET", "oTRUE"], ["oRAMP", "oBEAT"]
        if v == "A":
            low = ["iCLK", "iRESET", "iR-CV", "oTRUE"]
        if v == "B":
            low = ["iCLK", "iRESET", "oTRUE", "oRATIO"]
        hands = {"kCATCH": (10, 58, "Lock"), "sRATE": (w - 9.6, 41, "Speed")}
        if v == "B":
            hands["tTRIP"] = (10, 30, "Lock")
        return hp, {**rail(w, low, high, 5.1 if v == "Core" else 6.2), **hands}
    low, high = ["iGATE", "iCLK", "oEXTRA", "oOUT"], []
    if v == "B":
        low, high = ["iGATE", "iCLK", "iR-CV", "oOUT"], ["oEXTRA", "oSHORT"]
    hands = {"kMIN": (12.5, 62, "Limit"), "sROUND": (w / 2, 43, "End"), "kMAX": (w - 12.5, 27, "Limit")}
    if v == "A":
        hands["tTIE"] = (w / 2, 76, "End")
    return hp, {**rail(w, low, high), **hands}


def plan(circuit, wide):
    study, v = circuit["key"].split("-")
    ids = [c["id"] for c in circuit["controls"]]
    hp, places = (play if wide else compact)(study, v)
    if not wide:                                # names stand right of the cable that hangs over them
        moved = {ref: (2.4 + adapter.art.text_width(ref[1:], 2.4) / 2, -6.55) for ref in ids if ref[0] in "io"}
    else:
        moved = {ref: (dx, -6.55) for ref, dx in ASIDE.get(circuit["key"], {}).items()}
    points = [dict(control=ref, x=round(places[ref][0], 3), y=round(places[ref][1], 3), rotation=0, group=places[ref][2]) for ref in ids]
    intent = dict(signal=paths(study, ids), pairs=[list(p) for p in PAIRS[study] if set(p) <= set(ids)],
                  offsets=[dict(control=ref, dx=round(dx, 3), dy=dy) for ref, (dx, dy) in moved.items()], faders=adapter.tracks(points))
    zones = ZONES[study]
    if zones:
        intent["sectors"] = dict(zones=zones, provisional=True)
    return hp, points, intent
