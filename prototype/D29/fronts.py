"""Hand-placed fronts of P141 to P145 in millimetres. y grows downwards."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

NATURALS = "tC tD tE tF tG tA tB".split()
SHARPS = {"tCS": .5, "tDS": 1.5, "tFS": 3.5, "tGS": 4.5, "tAS": 5.5}     # place between the naturals
ROOT = ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"]
ZONES = {
    142: {"kROOT": ROOT, "sSPARSE": ["12", "7", "5", "3", "2", "1"]},
    143: {"kROOT": ROOT},
    144: {"kROOT": ROOT},
    145: {"kDIV": [str(n) if n in (5, 7, 10, 12, 17, 19, 22, 24) else "" for n in range(5, 25)]},
}
PAIRS = {
    141: ["tC tG", "tE tAS"],
    142: ["sSPARSE kROOT"],
    143: ["sLEAN kHYST"],
    144: ["sDWELL sWIDTH"],
    145: ["kDIV sSTRETCH"],
}
EXTRA_PAIRS = {"P141-B": ["bSHIFT tC"], "P142-B": ["sSPARSE bFINE"], "P143-B": ["sLEAN kGLIDE"]}


def paths(c):
    """How each control reaches each output, block by block."""
    ids = [p["id"] for p in c["controls"]]
    signal = []
    for out in (x for x in ids if x[0] == "o"):
        for x in (x for x in ids if x[0] != "o"):
            if x == "bFINE" and out not in ("oOUT", "oERROR") or x == "kGLIDE" and out != "oOUT":
                continue
            if (x, out) == ("iIN", "oERROR"):
                signal.append([x, "pitch", out])
            route = ["pitch", "mind"] if x == "iIN" else ["mind"]
            signal.append([x, *route, *(["pitch"] if out in ("oOUT", "oERROR", "oINDEX") else []), out])
    pairs = PAIRS[int(c["key"][1:4])] + EXTRA_PAIRS.get(c["key"], [])
    return signal, [p.split() for p in pairs]


class Sheet:
    def __init__(self, hp):
        self.hp, self.w = hp, widths.WIDTHS[hp]
        self.points, self.offsets = [], []

    def put(self, ref, x, y, group, dx=None):
        """Negative x counts from the right edge. dx moves only the printed name of a jack."""
        x = x if x >= 0 else self.w + x
        self.points.append(dict(control=ref, x=round(x, 3), y=round(y, 3), rotation=0, group=group))
        if dx is not None:
            self.offsets.append(dict(control=ref, dx=float(dx), dy=-6.55))

    def column(self, refs, x, top, step, group="Jacks"):
        """Names stand beside the cables that hang down from the jacks above."""
        side = -1 if x < 0 or x > self.w / 2 else 1
        for i, ref in enumerate(refs):
            self.put(ref, x, top + i * step, group, dx=side * (3 + .85 * len(ref[1:])) if i else None)

    def row(self, refs, y, inset, group="Jacks"):
        for i, ref in enumerate(refs):
            self.put(ref, inset + i * (self.w - 2 * inset) / (len(refs) - 1), y, group)


def doors(s, v, play):
    jacks = {"Core": "iIN oOUT oMOVE", "A": "iIN iHOLD oOUT oMOVE", "B": "iIN iROOT oOUT oMOVE"}[v].split()
    if play:
        pitch = 11.1
        left = (s.w - 6 * pitch) / 2
        for i, ref in enumerate(NATURALS):
            s.put(ref, left + i * pitch, 67, "White keys")
        for ref, i in SHARPS.items():
            s.put(ref, left + i * pitch, 43, "Black keys")
        s.row(jacks, 104, 11)
        if v == "B":
            s.put("bSHIFT", s.w / 2, 20, "Transpose")
        return
    low, step = 112, 15.5
    for i, ref in enumerate(NATURALS):
        s.put(ref, 4.7, low - i * step, "White keys")
    for ref, i in SHARPS.items():
        s.put(ref, 13.85, low - i * step, "Black keys")
    # Upwards like the notes. OUT and the third input print their names in the gap between E and F.
    s.put("oMOVE", -5.1, 57.8, "Jacks")
    s.put("oOUT", -5.1, 71.8, "Jacks", dx=-5.1)
    if len(jacks) == 4:
        s.put(jacks[1], -5.1, 85.6, "Jacks", dx=-6)
    s.put("iIN", -5.1, 99.4, "Jacks", dx=-3.8)
    if v == "B":
        s.put("bSHIFT", -9.1, 15.4, "Transpose")


def sparse(s, v, play):
    jacks = "iIN iS-CV oOUT oMOVE".split() + (["oERROR"] if v == "B" else [])
    if play:
        s.put("kROOT", 13, 32, "Left hand")
        s.put("sSPARSE", s.w / 2 + 4, 46, "Middle")
        s.row(jacks, 106, 6)
        if v == "A":
            s.put("tMINOR", 13, 62, "Left hand")
        if v == "B":
            s.put("bFINE", -9.2, 46, "Right hand")
        return
    s.put("kROOT", 11.5, 26, "Top")
    s.put("sSPARSE", 6.5, 87, "Stroke")
    s.column(jacks, -5.4, 110 - 13.8 * (len(jacks) - 1), 13.8)
    if v == "A":
        s.put("tMINOR", 11, 50, "Top")
    if v == "B":
        s.put("bFINE", 9.3, 51, "Top")


def lean(s, v, play):
    jacks = "iIN iL-CV oOUT oUP oDOWN".split() if v == "A" else "iIN oOUT oUP oDOWN".split()
    if play:
        s.put("sLEAN", s.w / 2, 46, "Middle")
        s.put("kHYST", s.w / 2 + 18, 46, "Right hand")
        s.put("kROOT", 11, 28, "Left hand")
        s.put("tMINOR", 11, 58, "Left hand")
        s.row(jacks, 106, 6)
        if v == "B":
            s.put("kGLIDE", s.w / 2 + 18, 74, "Right hand")
        return
    s.put("kROOT", 11.5, 26, "Top")
    s.put("tMINOR", -5.4 if v == "B" else -5, {"Core": 42, "A": 40, "B": 27}[v], "Top")
    s.put("kHYST", 9.2, 56, "Above the stroke")
    s.put("sLEAN", 6.5, 89.5, "Stroke")
    s.column(jacks, -5.4, 110 - 13.8 * (len(jacks) - 1), 13.8)
    if v == "B":
        s.put("kGLIDE", -9.2, 46, "Above the stroke")


def patient(s, v, play):
    row = "iIN oOUT oNEW".split()
    extra = {"Core": [], "A": ["iNOW", "oWAIT"], "B": ["iD-CV"]}[v]
    if play:
        s.put("sDWELL", 8, 46, "Left hand")
        s.put("sWIDTH", -8, 46, "Right hand")
        s.put("kROOT", s.w / 2, 30, "Between the hands")
        s.put("tMINOR", s.w / 2, 60, "Between the hands")
        s.row({"Core": row, "A": "iIN iNOW oOUT oNEW oWAIT".split(), "B": "iIN iD-CV oOUT oNEW".split()}[v], 106, 6)
        return
    s.put("kROOT", 11, 25, "Top")
    s.put("tMINOR", -5, 28, "Top")
    s.put("sDWELL", 7, 58, "Strokes")
    s.put("sWIDTH", 22.5, 58, "Strokes")
    s.put("iIN", 5.2, 110, "Jacks", dx=0)
    s.put("oOUT", 15, 106.6, "Jacks")
    s.put("oNEW", -5.2, 110, "Jacks", dx=.6)
    for ref, x in zip(extra, (9.9, 20.1)):
        s.put(ref, x, 91, "Second row")


def tiles(s, v, play):
    jacks = "iIN iD-CV oOUT oMOVE".split() + (["oINDEX"] if v == "B" else [])
    if play:
        s.put("kDIV", 14, 34, "Left hand")
        s.put("sSTRETCH", s.w / 2 + 4, 46, "Right hand")
        s.put("bFINE", -9.2, 34, "Right hand")
        s.row(jacks, 106, 6)
        if v == "A":
            s.put("tSKIP", 14, 66, "Left hand")
        return
    s.put("kDIV", 11.5, 26, "Top")
    s.put("sSTRETCH", 6.5, 89.5, "Stroke")
    s.column(jacks, -5.4, 110 - 13.8 * (len(jacks) - 1), 13.8)
    s.put("bFINE", 9.2, 51, "Above the stroke")
    if v == "A":
        s.put("tSKIP", -5, 47, "Top")


STUDIES = {141: doors, 142: sparse, 143: lean, 144: patient, 145: tiles}
# Compact and Play width in HP for Core, A and B
HP = {
    141: dict(Core=(6, 15), A=(6, 15), B=(7, 15)),
    142: dict(Core=(6, 10), A=(6, 10), B=(6, 12)),
    143: dict(Core=(6, 12), A=(6, 12), B=(7, 12)),
    144: dict(Core=(6, 12), A=(6, 12), B=(6, 12)),
    145: dict(Core=(6, 12), A=(6, 12), B=(6, 12)),
}


def plan(c, play):
    n, v = int(c["key"][1:4]), c["key"][5:]
    s = Sheet(HP[n][v][play])
    STUDIES[n](s, v, play)
    signal, pairs = paths(c)
    intent = dict(signal=signal, pairs=pairs, offsets=s.offsets, faders=adapter.tracks(s.points))
    if n in ZONES:
        intent["sectors"] = dict(zones=ZONES[n], provisional=True)
    return s.hp, s.points, intent


def trials(c):
    """A hand-placed attempt at a narrower Compact. The other widths only squeeze the chosen front."""
    if c["key"] not in ("P141-Core", "P141-A"):
        return []
    s = Sheet(5)
    for i, ref in enumerate(NATURALS):
        s.put(ref, 4.6, 112 - i * 15.5, "White keys")
    for ref, i in SHARPS.items():
        s.put(ref, 12.3, 112 - i * 15.5, "Black keys")
    ports = [p["id"] for p in c["controls"] if p["id"][0] in "io"]
    for ref, y in zip(sorted(ports, key="iIN iHOLD oOUT oMOVE".split().index), (99.4, 85.6, 71.8, 57.8)):
        s.put(ref, -5.1, y, "Jacks")
    return [dict(hp=5, parts=s.points)]
