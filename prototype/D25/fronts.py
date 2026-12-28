"""Proposed 3U panel coordinates in mm, from the top left."""
from importlib import import_module
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "C25"
CIRCUITS = {c["key"]: c for c in json.loads((SOURCE/"records.json").read_text())}
adapter, evidence, render, widths = (import_module("prototype.panel-tools." + name)
                                      for name in ("adapter", "evidence", "render", "widths"))

SIZES = {121: (12, 16), 122: (12, 18), 123: (12, 17), 124: (12, 16), 125: (14, 17)}


def paths(n, v):
    count = 6 if n == 125 else 5 if n < 123 else 4
    steps = range(1, count+1)
    branch = []
    fingers = []

    def link(sources, via, targets):
        for start in sources:
            for end in targets.split():
                branch.append([start, *via.split(), end])

    levels = [f"sV{i}" for i in steps]
    if n == 121:
        link(levels, "route", "oCV")
        link(levels + ["kTIDE", "iSEA"], "route", "oHIGH oLOW" + (" oDEPTH" if v == "A" else ""))
        link(["iCLK", "iRST"], "time route", "oHIGH oLOW")
        link(["kRATE"], "sense time hand route", "oCV")
        fingers = [["kTIDE", "sV5"]]
        if v == "B":
            link([f"tREST{i}" for i in steps], "route", "oHIGH oLOW")
            fingers.append(["kTIDE", "tREST3"])
    elif n == 122:
        link(levels, "route", "oHEAD oTAIL")
        link(["iCLK", "iRST", "kSPAN"], "time", "oMEET")
        link(["kRATE"], "time sense time hand route", "oHEAD")
        link([f"tHIT{i}" for i in steps], "time", "oGO oBACK" if v == "A" else "oGO")
        if v == "B":
            link(["iSHIFT"], "time route", "oTAIL")
        fingers = [["kSPAN", "tHIT3"]]
    elif n in (123, 124):
        a, b = ("LO", "HI") if n == 123 else ("A", "B")
        fingers = [[f"s{a}{i}", f"s{b}{i}"] for i in steps]
        bank = [control for pair in fingers for control in pair]
        if n == 123:
            link(bank, "route", "oFLOOR oCEIL oFIT oEDGE" + (" oGAP" if v == "B" else ""))
            link(["iIN"], "route", "oFIT oEDGE")
            if v == "A":
                link(["iFLIP"], "route", "oFIT")
            link(["iCLK", "iRST"], "time hand route", "oFLOOR oCEIL")
        else:
            link(bank, "route", "oLEFT oRIGHT oJOIN" + (" oSUM" if v == "A" else ""))
            link(["iX", "iSTAY"] if v == "B" else ["iX"], "route", "oLEFT oRIGHT")
            link(["iCLK", "iRST"], "time route", "oJOIN")
    else:
        link(levels, "route", "oLINE oNOTE" + (" oPREV" if v == "A" else ""))
        gates = [f"tSET{i}" for i in steps] + (["iREAD"] if v == "B" else [])
        link(gates, "route", "oMARK oBACK oNOTE" + (" oPREV" if v == "A" else ""))
        link(["iCLK", "iRST"], "time route", "oMARK oBACK")
        fingers = [[f"sV{i}", f"tSET{i}"] for i in steps]
    return branch, fingers


def panel(key, play=False, hp=None):
    n, v = int(key[1:4]), key[5:]
    hp = hp or (13 if not play and n == 123 and v != "Core" else SIZES[n][play])
    w = widths.WIDTHS[hp]
    pts, offsets = [], []

    def put(ref, x, y, group, turn=False):
        pts.append(dict(control=ref, x=round(x, 3), y=round(y, 3),
                        rotation=180 if turn else 0, group=group))

    def socket(ref, x, y, dx=0):
        put(ref, x, y, "Clock and reset" if ref in ("iCLK", "iRST")
            else "Modulation" if ref.startswith("i") else "Destinations")
        if dx:
            offsets.append(dict(control=ref, dx=dx, dy=-6.55))

    if n in (123, 124):
        bounds = n == 123
        inputs = ["iCLK", "iRST", "iIN" if bounds else "iX"]
        outputs = ["oFLOOR", "oCEIL", "oFIT", "oEDGE"] if bounds else ["oLEFT", "oRIGHT", "oJOIN"]
        if bounds and v == "A":
            inputs.append("iFLIP")
        if bounds and v == "B":
            outputs.insert(2, "oGAP")
        if not bounds and v == "A":
            outputs.insert(2, "oSUM")
        if not bounds and v == "B":
            inputs.append("iSTAY")
        if play:
            for j, ref in enumerate(inputs):
                socket(ref, 6.5, [20, 39, 78, 103][j], 6 if j else 0)
            for j, ref in enumerate(outputs):
                socket(ref, w-6.5, 21 + 87*j/(len(outputs)-1), -6.7 if j else 0)
            left, right = 21, w-21
        elif len(inputs + outputs) <= 7:
            for j, ref in enumerate(inputs + outputs):
                socket(ref, 5.25, 18+92*j/(len(inputs+outputs)-1), 6.65 if j else 0)
            left, right = 20, w-6
        else:
            # Keep the long FLOOR legend ahead of all drops in the second column.
            for j, ref in enumerate(inputs):
                socket(ref, 5.1, 19+21.9*j, 4.85 if j else 0)
            for j, ref in enumerate(outputs):
                socket(ref, 15.3, 19+21.9*j, 5.65 if j else 0)
            left, right = 26.45, w-5.65
        for i in range(4):
            x = left+(right-left)*i/3
            for row, name in enumerate(("HI","LO") if bounds else ("A","B")):
                put(f"s{name}{i+1}", x, (35, 93)[row] if play else (38, 89)[row],
                    f"Column {i+1}", (i+row)%2)
    else:
        count = 6 if n == 125 else 5
        switches = n != 121 or v == "B"
        left, right = 6.2, w-6.2
        if n == 121:
            jacks = ["iCLK","iRST","oCV","oLOW","oHIGH","iSEA"]
            if v == "A":
                jacks.insert(3, "oDEPTH")
            if play:
                right = w-25
                put("kRATE", w-10.5, 22, "Tempo")
                put("kTIDE", w-10.5, 72, "Drum split")
            else:
                put("kRATE", 10, 81.5 if switches else 74, "Tempo")
                put("kTIDE", w-10, 81.5 if switches else 74, "Drum split")
        elif n == 122:
            jacks = ["iCLK","iRST","oHEAD","oTAIL","oGO","oMEET"]
            if v == "A":
                jacks.insert(5,"oBACK")
            if v == "B":
                jacks.insert(2,"iSHIFT")
            if play:
                left, right = 23.8, w-22.9
                put("kRATE", 9.1, 25, "Tempo")
                put("kSPAN", w-11, 67, "Next lap")
            else:
                put("kRATE", 21.1 if v != "Core" else 10, 82.5, "Tempo")
                put("kSPAN", w-(21.1 if v != "Core" else 11), 82.5, "Next lap")
        else:
            jacks = ["iCLK","iRST","oLINE","oNOTE","oMARK","oBACK"]
            if v == "A":
                jacks.insert(4,"oPREV")
            if v == "B":
                jacks.insert(2,"iREAD")
        for i in range(count):
            x = left+(right-left)*i/(count-1)
            y = (61 if n == 125 else 41) if play else (39 if n == 125 else 33.5)
            put(f"sV{i+1}", x, y, f"Step {i+1}", i%2)
            if switches:
                stem = {121:"REST",122:"HIT",125:"SET"}[n]
                y = (23 if n == 125 else 79) if play else (79 if n == 125 else 65)
                put(f"t{stem}{i+1}", x, y, f"Step {i+1}")
        stagger = not play and len(jacks) == 7
        for j, ref in enumerate(jacks):
            x = 5.05+(w-10.1)*j/(len(jacks)-1)
            socket(ref, x, 97 if stagger and j%2 else 111)
    signal, pairs = paths(n, v)
    intent = dict(faders=adapter.tracks(pts), signal=signal, pairs=pairs, offsets=offsets)
    if n == 122:
        intent["sectors"] = {"control": "kSPAN", "count": 3, "provisional": True}
    return hp, pts, intent
