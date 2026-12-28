"""Proposed hand and cable positions. Dimensions in mm from the upper left."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder

# Each branch traces an influence to an observable result. Intermediate
# words identify the processor, timing stage or both in C15.
PATHS = {
    71: ("sWANDER path oERROR", "iMUTE time path oERROR", "sPULL path oPATH",
         "kBOUND path oERROR", "bHOME path oPATH"),
    72: ("iSOURCE path oKEPT", "iSOURCE path oSPARE", "iTRIG time oMISS",
         "sMIN path time oMISS", "sMAX path time oMISS", "kSLEW path oKEPT"),
    73: ("iTRIG time path oA", "sPACE path hands time path oB", "sSPAN path oA",
         "sSPAN path oB", "bLINK path oB", "kSMOOTH path oA", "kSMOOTH path oB"),
    74: ("sSPEED path oX", "sFLARE path oZ", "bPUSH path oX", "iNUDGE path oX",
         "iRESET time path oY", "kLIMIT path time path oX"),
    75: ("iPUSH path time oSTATE", "sNOISE path time oSTATE", "sWALL path time oSTATE",
         "bBIAS path time oSTATE", "kLOCK path time oSTATE", "sGLIDE path oSHADE"),
}
EXTRA = {
    "P071-A": ("iTARGET path oPATH",),
    "P071-B": ("sREST path time path oERROR",),
    "P072-A": ("kMERCY path time path oKEPT",),
    "P072-B": ("tUP time oMISS", "iHOME time path oSPARE", "iHOME time path oKEPT"),
    "P073-A": ("iWIND path oA", "iWIND path oB"),
    "P073-B": ("sLAG path time path oB",),
    "P074-A": ("kHEIGHT path time oPEAK", "sFLARE path time oPEAK"),
    "P074-B": ("iSTOP time path oX", "iSTOP time path oY", "iSTOP time path oZ"),
    "P075-A": ("sLOW path oSHADE", "sHIGH path oSHADE"),
    "P075-B": ("kRECOIL path time oSTATE",),
}
PAIRS = {71: "sWANDER sPULL", 72: "sMIN sMAX", 73: "sSPAN bLINK",
         74: "sFLARE bPUSH", 75: "sWALL bBIAS"}
SECOND = {"P071-B": "sPULL sREST", "P072-A": "sMAX kMERCY",
          "P073-B": "sLAG bLINK", "P074-A": "sFLARE kHEIGHT",
          "P075-A": "sLOW sHIGH", "P075-B": "sWALL kRECOIL"}


def arrange(key, play):
    n, variant = int(key[1:4]), key[5:]
    a, b = variant == "A", variant == "B"
    pts, offsets = [], []

    def put(group, control, x, y, rotation=0):
        pts.append(dict(control=control, x=x, y=y, group=group, rotation=rotation))

    def bank(group, names, xs, y):
        for j, (name, x) in enumerate(zip(names.split(), xs, strict=True)):
            put(group, name, x, y, 180*(j % 2) if name.startswith("s") else 0)

    def rail(names, ys):
        for j, (name, y) in enumerate(zip(names.split(), ys, strict=True)):
            put("Sources" if name.startswith("i") else "Destinations", name, 5.6, y)
            if j:
                offsets.append(dict(control=name, dx=7.5 if len(name)>5 and name != "iRESET" else 6.2, dy=-6.8))

    hp = 7
    if n == 71:
        if play:
            hp = 12 if b else 10
            rail("iTARGET iMUTE oPATH oERROR" if a else "iMUTE oPATH oERROR",
                 [20, 44, 81, 105] if a else [20, 81, 105])
            bank("Excursion", "sWANDER sPULL", [21, 40], 43)
            put("Knee", "kBOUND", 21, 83)
            put("Tuning", "bHOME", 40, 100)
            if b:
                put("Edge time", "sREST", 54, 72)
        else:
            bank("Excursion", "sWANDER sPULL", [17.4, 29] if a else [6, 17.5] if b else [9, 26], 34)
            if a:
                rail("iTARGET iMUTE oPATH oERROR", [19, 46, 78, 105])
                put("Knee", "kBOUND", 24, 69)
                put("Tuning", "bHOME", 24, 97)
            else:
                if b:
                    put("Edge time", "sREST", 29, 34)
                put("Knee", "kBOUND", 9.4, 68)
                put("Tuning", "bHOME", 25.7, 82)
                bank("Return", "iMUTE oPATH oERROR", [6, 17.5, 29], 108)
    if n == 72:
        if play:
            hp = 13 if b else 11
            bank("Jump", "sMIN sMAX", [11, 32], 40)
            put("Accepted glide", "kSLEW", 22, 79)
            if a:
                put("Deadline", "kMERCY", 46, 62)
            if b:
                put("Direction", "tUP", 52, 44)
            bank("Draw", "iTRIG iSOURCE"+(" iHOME" if b else ""), [5.8,16.5,27.2] if b else [6,17], 107)
            bank("Decision", "oKEPT oSPARE oMISS", [38,49,60] if b else [28,39,50], 107)
        else:
            rail("iSOURCE iTRIG"+(" iHOME" if b else "")+" oKEPT oSPARE oMISS",
                 [19,36,53,73,90,107] if b else [19,38,68,87,106])
            bank("Jump", "sMIN sMAX", [17.8,29.3], 35)
            put("Accepted glide", "kSLEW", 24, 75 if not a else 99)
            if a:
                put("Deadline", "kMERCY", 24, 69)
            if b:
                put("Direction", "tUP", 24, 100)
    if n == 73:
        if play:
            hp = 12 if b else 10
            bank("Clock and range", "sPACE sSPAN", [7,23], 42)
            put("Correlation", "bLINK", 40, 39)
            put("Both voices", "kSMOOTH", 40, 77)
            if b:
                put("Second entrance", "sLAG", 54.8, 52)
            bank("Sampling", "iTRIG iWIND" if a else "iTRIG", [7,19] if a else [7], 107)
            bank("Voices", "oA oB", [31,44] if a else [23,40], 107)
        else:
            bank("Clock and range", "sPACE sSPAN", [17.4,29] if a else [6,17.5] if b else [8,27], 34)
            if a:
                rail("iWIND iTRIG oA oB", [20,45,80,104])
                put("Correlation", "bLINK", 24, 70)
                put("Both voices", "kSMOOTH", 24, 99)
            else:
                if b:
                    put("Second entrance", "sLAG", 29, 34)
                put("Correlation", "bLINK", 25.7, 68)
                put("Both voices", "kSMOOTH", 9.4, 83)
                bank("Draw and pair", "iTRIG oA oB", [6,17.5,29], 108)
    if n == 74:
        if play:
            hp = 13 if a or b else 11
            bank("Orbit", "sSPEED sFLARE", [10,28], 41)
            put("Forcing", "bPUSH", 46, 40)
            put("Recovery", "kLIMIT", 10, 81)
            if a:
                put("Accent", "kHEIGHT", 52, 79)
            bank("Steer", "iRESET iNUDGE"+(" iSTOP" if b else ""),
                 [6,17,28] if b else [6,17], 108)
            bank("Axes", "oX oY oZ"+(" oPEAK" if a else ""),
                 [28,39,50,60.2] if a else [39,50,60.2] if b else [28,39,50], 108)
        else:
            rail("iNUDGE iRESET"+(" iSTOP" if b else "")+" oX oY oZ"+(" oPEAK" if a else ""),
                 [19,36,56,73,90,107] if a else [19,36,53,73,90,107] if b else [19,38,68,87,106])
            bank("Orbit", "sSPEED sFLARE", [17.95,29.35], 33)
            put("Forcing", "bPUSH", 24, 67)
            put("Recovery", "kLIMIT", 24, 87 if a else 100)
            if a:
                put("Accent", "kHEIGHT", 24, 107)
    if n == 75:
        if play:
            hp = 15 if a else 12 if b else 11
            rail("iPUSH oSTATE oSHADE", [19,80,106])
            bank("Switching", "sNOISE sWALL", [19,34], 37)
            put("Balance", "bBIAS", 34, 79)
            put("Dwell", "kLOCK", 25, 100)
            put("Transition", "sGLIDE", 69 if a else 49, 73 if not b else 38)
            if a:
                bank("Destinations", "sLOW sHIGH", [46,58], 35)
            if b:
                put("Opposition", "kRECOIL", 50, 98)
        else:
            if a:
                hp = 9
                bank("Destinations", "sLOW sHIGH", [6.5,19], 80.5)
                put("Dwell", "kLOCK", 35, 89)
                put("Balance", "bBIAS", 35, 65)
            else:
                put("Balance", "bBIAS", 9.4, 65 if b else 68)
                put("Dwell", "kLOCK", 25.7, 77 if b else 83)
                if b:
                    put("Opposition", "kRECOIL", 9.4, 88)
            bank("Switching", "sNOISE sWALL", [6.5,19] if a else [6,17.5], 33)
            put("Transition", "sGLIDE", 35 if a else 29, 33)
            bank("Logic and colour", "iPUSH oSTATE oSHADE", [7,20,35] if a else [6,17.5,29], 111 if a else 109)
    # First passing Play pitches for these four roomier arrangements.
    if play and key in {"P071-B", "P073-Core", "P073-A", "P075-A"}:
        ratio = widths.WIDTHS[hp-1] / widths.WIDTHS[hp]
        hp -= 1
        pts = [dict(p, x=round(p["x"]*ratio, 4)) for p in pts]
    if key == "P072-B":
        # Leave only the two state legends along the lever throw.
        offsets.append(dict(control="tUP", dx=7.25, dy=0))
    paths = PATHS[n] + EXTRA.get(key, ())
    pairs = [PAIRS[n]] + ([SECOND[key]] if key in SECOND else [])
    return hp, pts, dict(signal=[s.split() for s in paths], pairs=[s.split() for s in pairs],
                         faders=adapter.tracks(pts), offsets=offsets)
