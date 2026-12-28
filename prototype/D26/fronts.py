"""Panel coordinates, functional paths and paired hand trials for Travel."""
from importlib import import_module
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
adapter = import_module("prototype.panel-tools.adapter")
renderer = import_module("prototype.panel-tools.render")
widths = import_module("prototype.panel-tools.widths")
ladder = import_module("prototype.panel-tools.evidence").ladder
CIRCUITS = json.loads((ROOT.parent / "C26/records.json").read_text())

# Left to right across the patch rail, or down the side column.
BANKS = {
    126: (7, "TURN", "iCLK iRST iKICK oBOUNCE oCV oLEFT oRIGHT", "tTURN2 tTURN6"),
    127: (6, "HOME", "iCLK iRST iCALL iBACK iAUTO oJUMP oCV oMAIN", "tHOME4 tHOME5"),
    128: (5, None, "iCLK iRST iFOOT iBRAKE oDRIVE oTURN oGATE oCV", "kWIDTH sV5"),
    129: (5, "STEP", "iCLK iRST iFILL oLAP oCLASH oHIT oCV oCOUNT", "kSTEP3 sV3"),
    130: (8, "CUT", "iCLK iRST iSEL iONCE oLAST oHIT oCV", "tCUT3 tCUT4"),
}


def paths(n, ids):
    routes = []
    for ref in sorted(ids):
        if ref.startswith("s"):
            routes.append([ref, "route", "oCV"])
            if "oMAIN" in ids:
                routes.append([ref, "route", "oMAIN"])
        if ref.startswith(("i", "t", "k")):
            if ref != "kWIDTH":
                routes.append([ref, "time", "route", "oCV"])
            if n == 126:
                for side in ("LEFT", "RIGHT"):
                    routes.append([ref, "time", "extra-" + side])
                    if ref != "iRST":
                        routes.append([ref, "time", "o" + side])
                if "oBOUNCE" in ids and ref.startswith("t"):
                    routes.append([ref, "time", "oBOUNCE"])
            if n == 127 and ref != "iRST":
                routes.append([ref, "time", "oJUMP"])
            if n == 128:
                routes.append([ref, "time", "oGATE"])
                if ref == "iFOOT":
                    routes.append([ref, "time", "oTURN"])
                    if "oDRIVE" in ids:
                        routes.append([ref, "time", "hand", "oDRIVE"])
            if n == 129:
                routes.append([ref, "time", "oHIT"])
                if ref == "iCLK":
                    routes.append([ref, "time", "oLAP"])
                if ref.startswith("k"):
                    routes.append([ref, "time", "oCLASH"])
                    if "oCOUNT" in ids:
                        routes.append([ref, "time", "hand", "oCOUNT"])
            if n == 130:
                routes.append([ref, "time", "oLAST"])
                if ref == "iCLK":
                    routes.append([ref, "time", "oHIT"])
    return routes


def panel(c, play):
    n = int(c["key"][1:4])
    ids = {x["id"] for x in c["controls"] + c["supplemental"]}
    size, prefix, order, pair = BANKS[n]
    sockets = [x for x in order.split() if x in ids]
    hp = {126: (16, 22), 127: (14, 20), 128: (12, 18), 129: (13 if len(sockets) == 6 else 14, 24), 130: (18, 25)}[n][play]
    w = widths.WIDTHS[hp]
    points, offsets = [], []

    def put(ref, x, y, group, label=None):
        turn = ref.startswith("s") and int(ref[-1]) % 2 == 0
        points.append(dict(control=ref, group=group, x=round(x, 3), y=y, rotation=180 if turn else 0))
        if label:
            offsets.append(dict(control=ref, dx=label[0], dy=label[1]))

    if play:
        for i, ref in enumerate(sockets):
            put(ref, 7, round(19+i*90/(len(sockets)-1), 3), "Sync" if i < 2 else "Patch",
                (8.3 if ref in ("oCOUNT", "oBOUNCE") else 6.6, -6.55) if i else None)
    elif (n == 127) or n == 128:
        top = sockets[:3] if n == 128 else sockets[:2] + [r for r in ("iAUTO", "oJUMP") if r in sockets and (r == "iAUTO" or "oMAIN" in sockets)]
        bottom = [r for r in sockets if r not in top]
        for i, ref in enumerate(top):
            put(ref, w*(i+1)/4, 91, "Sync" if i < 2 else "Cue")
        for i, ref in enumerate(bottom):
            put(ref, w*(2*i+1)/8, 110, "Response")
    else:
        for i, ref in enumerate(sockets):
            put(ref, (5.1+i*(w-10.2)/(len(sockets)-1)) if n == 129 else (6.5+i*(w-13)/(len(sockets)-1)), 109, "Sync" if i < 2 else "Patch")

    left, right = (25, w-8) if play else (5.8, w-5.8)
    if n == 129:
        left, right = (29, w-11) if play else (10, w-10)
    pitch = (right-left)/(size-1)
    midpoint = {126: (37, 65), 127: (35, 74), 128: (53, 74),
                129: (72, 76), 130: (39, 70)}[n][play]
    for i in range(size):
        x = left + pitch*i
        label = f"Note {i+1}"
        put(f"sV{i+1}", x, midpoint, label)
        if n == 129:
            put(f"kSTEP{i+1}", x, 27 if play else (36 if i%2 else 21), label)
        elif n == 130 and i < 7:
            put(f"tCUT{i+1}", x+pitch/2, 28 if play else 78, f"Gap {i+1}")
        elif n in (126, 127):
            put(f"t{prefix}{i+1}", x, 25 if play else 68, label)
    if n == 126:
        for side, sign in (("LEFT", -1), ("RIGHT", 1)):
            put("extra-"+side, (left+right)/2+sign*pitch, 105 if play else 89, "Travel")
    if n == 128:
        put("kRATE", left+pitch, 28 if play else 20, "Speed")
        put("kWIDTH", right-pitch, 28 if play else 20, "Duration")
    if "tREV" in ids:
        put("tREV", right-8 if play else 6.5, 106 if play else 94, "Order")
    intent = dict(signal=paths(n, ids), pairs=[pair.split()], offsets=offsets, faders=adapter.tracks(points))
    if n == 129:
        intent["sectors"] = {"bank": "STEP", "count": 5, "provisional": True}
    return hp, points, intent
