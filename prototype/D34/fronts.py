"""Two arrangements by hand for each of the fifteen versions. All distances in mm."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render

ZONES = {
    "sSTEPS": ["2", "", "4", "", "6", "", "8", "", "10", "", "12", "", "14", "", "16"],
    "kROOT": ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"],
    "kSTEP": [str(n) for n in range(1, 13)],
}
HP = {
    "P166": (6, 11), "P167": (6, 11), "P168": (7, 12), "P169": (6, 11), "P170": (7, 12),
    "P167-A": (6, 13),
}


class Front:
    def __init__(self, hp):
        self.hp, self.w = hp, widths.WIDTHS[hp]
        self.points, self.offsets = [], []

    def at(self, name, x, y, group, dx=0, dy=None, turned=False):
        self.points.append(dict(control=name, x=round(x, 3), y=y, rotation=180 if turned else 0, group=group))
        if dx or dy is not None:
            self.offsets.append(dict(control=name, dx=dx, dy=-6.55 if dy is None else dy))

    def row(self, names, y, inset, group="Patch"):
        for j, name in enumerate(names):
            self.at(name, inset + j*(self.w-2*inset)/(len(names)-1), y, group)

    def column(self, names, x, ys, dx=7):
        for j, (name, y) in enumerate(zip(names, ys, strict=True)):
            self.at(name, x, y, "Patch", dx=dx if j else 0)


def stairs(f, v, play):
    more = {"Core": [], "A": ["iCLK"], "B": ["oREST"]}[v]
    if play:
        f.at("sSTEPS", 9, 42, "Stairs")
        f.at("sROUND", f.w-9, 42, "Corner")
        f.at("bOFFSET", f.w/2+1, 66, "Landscape")
        names = ["iIN", "iS-CV"] + (more if v == "A" else []) + ["oOUT", "oEDGE"] + (more if v == "B" else [])
        f.row(names, 106, 5.5)
        return
    f.at("sROUND", 6, 35, "Stairs", turned=True)
    f.at("sSTEPS", 19, 35, "Stairs")
    f.at("bOFFSET", 15, 67, "Landscape")
    left, right = ["iIN", "iS-CV"], ["oOUT", "oEDGE"]
    (left if v == "A" else right).extend(more)
    for i, name in enumerate(left):
        f.at(name, 5.5, (81.5, 102.5 if v == "B" else 95.5, 109.5)[i], "Patch", dx=7 if i else 0)
    for i, name in enumerate(right):
        f.at(name, f.w-5.5, ((83.5, 97.5, 111.5) if v == "B" else (86, 101))[i], "Patch", dx=-7 if i else 0)


def fuzzy(f, v, play):
    if play:
        names = ["iIN", "iTRIG"] + (["iF-CV"] if v == "A" else []) + ["oLOWER", "oOUT", "oUPPER"]
        f.row(names, 107, 5.5)
        out = next(p["x"] for p in f.points if p["control"] == "oOUT")
        f.at("sFUZZ", out, 50, "Chance")
        f.at("kROOT", 13, 36, "Scale")
        f.at("tMINOR", 13, 67, "Scale")
        if v == "B":
            f.at("tFAIR", f.w-5.5, 50, "Chance")
        return
    names = ["iIN", "iTRIG"] + (["iF-CV"] if v == "A" else []) + ["oOUT", "oUPPER", "oLOWER"]
    f.column(names, 5.5, {"Core": [19, 41, 63], "A": [19, 34, 49, 63], "B": [19, 35, 65]}[v] + [93, 109])
    f.at("sFUZZ", 22.5 if v == "B" else 21, 36, "Chance")
    f.at("kROOT", 19, 72, "Scale")
    f.at("tMINOR", 22.5, 102, "Scale")
    if v == "B":
        f.at("tFAIR", 12.3, 49, "Chance")


def rungs(f, v, play):
    gates = [f"oG{k}" for k in range(1, 7)]
    if play:
        for k, name in enumerate(gates):
            f.at(name, 14+8*k, 109-13.8*k, "Ladder")
        f.at("sTOP", 21, 34, "Span")
        f.at("sBOTTOM", 7, 34, "Span")
        f.at("iIN", 6, 76, "Patch")
        f.at("kHYST", f.w-10, 19, "Edge")
        if v == "A":
            f.at("tDOT", 36, 24, "Ladder")
        if v == "B":
            f.at("iLATCH", 6, 92, "Patch", dx=7)
        return
    f.column(["iIN", *gates[::-1]], 5.5, [19] + [38+14*k for k in range(6)])
    f.at("sTOP", 29, 36, "Span", turned=True)
    f.at("sBOTTOM", 17.5, 36, "Span")
    f.at("kHYST", 24, 74, "Edge")
    if v == "A":
        f.at("tDOT", 24, 104, "Edge")
    if v == "B":
        f.at("iLATCH", 24, 104, "Patch")


def decibels(f, v, play):
    if play:
        names = ["iIN", "iG-CV"] + (["iCLK"] if v == "B" else []) + ["oOUT", "oMOVE"]
        f.row(names, 107, 5.5)
        f.at("sGAIN", f.w-9, 44, "Level")
        f.at("kSTEP", 14, 32, "Rungs")
        f.at("kFADE", 26, 70, "Rungs")
        if v == "A":
            f.at("tZERO", 8, 72, "Rungs")
        return
    names = ["iIN", "iG-CV"] + (["iCLK"] if v == "B" else []) + ["oOUT", "oMOVE"]
    f.column(names, 5.5, ([19, 36, 53] if v == "B" else [19, 41]) + [88, 109])
    f.at("sGAIN", 21, 36, "Level")
    f.at("kSTEP", 19, 68, "Rungs")
    f.at("kFADE", 20.5, 90, "Rungs")
    if v == "A":
        f.at("tZERO", 21, 109, "Rungs")


def sweep(f, v, play):
    names = ["iIN", "iF-CV"] + (["iHIT"] if v == "A" else []) + ["oOUT", "oPITCH"] + (["oMOVE"] if v == "B" else [])
    if play:
        f.row(names, 107, 5.5)
        f.at("sRING", 9, 46, "Ring")
        f.at("sSWEEP", f.w-9, 46, "Sweep")
        f.at("kROOT", f.w/2, 28, "Scale")
        f.at("tMINOR", f.w/2, 58, "Scale")
        if v == "B":
            f.at("kGLIDE", f.w/2, 80, "Sweep")
        return
    f.column(names, 5.5, {"Core": [19, 40], "A": [19, 34, 49], "B": [19, 38, 59]}[v] + [90, 109])
    f.at("sRING", 29.4, 36, "Ring", turned=True)
    f.at("sSWEEP", 17.8, 36, "Sweep")
    f.at("kROOT", 23, 72, "Scale")
    f.at("tMINOR", 30, 90, "Scale")
    if v == "B":
        f.at("kGLIDE", 22.8, 105, "Sweep")


STUDIES = {"P166": stairs, "P167": fuzzy, "P168": rungs, "P169": decibels, "P170": sweep}
PAIRS = {
    "P166": [["sSTEPS", "sROUND"], ["sSTEPS", "bOFFSET"]],
    "P167": [["sFUZZ", "kROOT"]],
    "P168": [["sBOTTOM", "sTOP"]],
    "P169": [["sGAIN", "kSTEP"], ["kSTEP", "kFADE"]],
    "P170": [["sSWEEP", "sRING"], ["sSWEEP", "kROOT"]],
}


def signal(model, v, refs):
    """Follow each control through the circuit blocks that carry it."""
    paths = []

    def feed(names, *steps):
        paths.extend([name, *steps] for name in names if name in refs)

    if model == "P166":
        feed(["iIN", "sSTEPS", "sROUND", "bOFFSET", "iS-CV", "iCLK"], "brain", "path", "oOUT")
        feed(["iIN", "sSTEPS", "bOFFSET", "iS-CV", "iCLK"], "brain", "oEDGE")
        feed(["iIN", "sSTEPS"], "brain", "path", "oREST") if v == "B" else None
    elif model == "P167":
        feed(["iIN"], "path", "brain", "path", "oOUT")
        feed(["iTRIG", "sFUZZ", "iF-CV", "tFAIR", "kROOT", "tMINOR"], "brain", "path", "oOUT")
        for out in ("oUPPER", "oLOWER"):
            feed(["sFUZZ", "iTRIG"], "brain", out)
    elif model == "P168":
        late = [] if v == "Core" else ["time"]
        for k in range(1, 7):
            feed(["iIN"], "path", *late, f"oG{k}")
        for name in ("sBOTTOM", "sTOP", "kHYST"):
            feed([name], "path", *late, "oG1")
            feed([name], "path", *late, "oG6")
        feed(["tDOT", "iLATCH"], "time", "oG3")
    elif model == "P169":
        feed(["iIN"], "path", "oOUT")
        feed(["iG-CV", "sGAIN", "kSTEP", "kFADE", "tZERO", "iCLK"], "brain", "path", "oOUT")
        feed(["sGAIN", "kSTEP", "iCLK"], "brain", "oMOVE")
    else:
        feed(["iIN", "sRING"], "path", "oOUT")
        feed(["iHIT", "sSWEEP", "iF-CV", "kROOT", "tMINOR", "kGLIDE"], "brain", "path", "oOUT")
        feed(["sSWEEP", "iF-CV", "kROOT", "tMINOR", "kGLIDE"], "brain", "path", "oPITCH")
        feed(["sSWEEP", "kGLIDE"], "brain", "oMOVE") if v == "B" else None
    return paths


def arrange(key, play):
    model, v = key.split("-")
    hp = HP.get(key, HP[model])[play]
    f = Front(hp)
    STUDIES[model](f, v, play)
    refs = {p["control"] for p in f.points}
    intent = dict(signal=signal(model, v, refs), pairs=PAIRS[model], offsets=f.offsets,
                  faders=adapter.tracks(f.points))
    marks = {ref: labels for ref, labels in ZONES.items() if ref in refs}
    if marks:
        intent["sectors"] = {"zones": marks, "provisional": True}
    return hp, f.points, intent
