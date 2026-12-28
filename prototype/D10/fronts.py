"""Front-only studies. Distances from the top left in millimetres."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder

# Paths through the actual circuit blocks. Keep a tap's immediate destination
# even when the same input can be heard further round a feedback path.
OUTPUTS = {
    46: {"oBODY": "iSTRIKE iEXC iP-CV sPOS sRING kFREQ bTUNE iDAMP sPICK",
         "oTOP": "sHARD sSPREAD iSTRIKE sPOS sPICK"},
    47: {"oRAW": "iPLUCK iEXC sPICK kBURST sLENGTH iL-CV",
         "oSTRING": "sBRIGHT sLOSS tINVERT iTOUCH iPLUCK"},
    48: {"oA": "iHIT iA-IN sTAILA kFREQ", "oB": "iB-IN sTAILB bDETUNE iHIT",
         "oMIX": "sBRIDGE iLINK kWEIGHT iLIFT iA-IN iB-IN"},
    49: {"oBODY": "iEXC sPRESS iP-CV sLOSS kFREQ bTUNE sSPEED",
         "oSLIP": "sSPEED iS-CV tREV sROSIN"},
    50: {"oWIND": "sAIR iBREATH sHISS iTONGUE",
         "oPIPE": "sAIR sVENT iV-CV kFREQ bTUNE tBORE iTONGUE"},
}
PAIRS = {
    46: "sPOS:sHARD sPOS:sSPREAD sPOS:bTUNE sRING:sSPREAD sPOS:iDAMP sPOS:sPICK",
    47: "sPICK:kBURST sPICK:sBRIGHT sLENGTH:sLOSS sBRIGHT:tINVERT sPICK:iTOUCH",
    48: "sTAILA:sBRIDGE sBRIDGE:sTAILB sBRIDGE:bDETUNE sBRIDGE:kWEIGHT sBRIDGE:iLIFT",
    49: "sPRESS:sSPEED sSPEED:bTUNE sPRESS:tREV sSPEED:sROSIN",
    50: "sAIR:sVENT sAIR:sHISS sAIR:tBORE sVENT:iTONGUE",
}


def front(c, play):
    model, version = c["key"].split("-")
    n = int(model[1:])
    a, b = version == "A", version == "B"
    hp = {46: (12 if b else 9, 17 if b else 14),
          47: (9, 15), 48: (10 if a else 9, 15 if a else 13),
          49: (9 if b else 8 if a else 7, 15 if b else 13),
          50: (8 if a else 7, 13)}[n][play]
    w = widths.WIDTHS[hp]
    parts, offsets = [], []

    def put(ref, x, y, group, reverse=False, shift=0):
        parts.append(dict(control=ref, x=round(x, 3), y=y, rotation=180 if reverse else 0, group=group))
        if shift:
            offsets.append(dict(control=ref, dx=shift, dy=-6.55))

    def patch(inputs, outputs, top, bottom):
        if play:
            for j, name in enumerate(inputs):
                put(name, 6.5, 20+j*(88/(len(inputs)-1)), "Sources", shift=8.2 if j else 0)
            for j, name in enumerate(outputs):
                put(name, 27+j*(w-35)/(len(outputs)-1), 108, "Listen")
        else:
            order = top + bottom
            edge = 5.6 if hp == 7 else 5.5
            pitch = (w-2*edge)/(len(order)-1)
            for j, name in enumerate(top):
                rise = 2.5 if name=="iTONGUE" else 3 if len(order)==8 and j%2 else 0
                put(name, edge+2*j*pitch, 92-rise, "Patch")
            for j, name in enumerate(bottom):
                put(name, edge+(2*j+1)*pitch, 110-(3 if len(order)==8 and j%2==0 else 0), "Patch")

    def bank(names, groups, heights):
        start, end = (23, w-7) if play else (5.75, w-5.75)
        if hp == 7:
            start, end = 5.9, w-5.9
            heights = [33]*3
        for j, (name, zone, y) in enumerate(zip(names, groups, heights, strict=True)):
            x = start + j*(end-start)/(len(names)-1)
            put("s"+name, x, y, zone, j%2 == 1)

    def pitch(signed="TUNE", middle=None):
        left, right = (24, w-10) if play else (9.4, w-9.4)
        y = 78 if play else 64 if hp==7 else 65 if middle else 68
        if hp==7:
            left, right = 9.25, w-9.25
        put("kFREQ", left, y, "Pitch")
        put("b"+signed, right, 72 if hp==7 else y, "Pitch")
        if middle:
            put(middle, (left+right)/2, y if play else 75 if middle=="kWEIGHT" else 77, "Balance" if middle=="kWEIGHT" else "Mode")

    if n == 46:
        # PICK is a listening control. Put it after the body on Compact,
        # between the strike and decay pairs on Play.
        names = ["POS","HARD","RING","SPREAD"]
        zones = ["Mallet"]*2 + ["Body"]*2
        if b:
            names.insert(2 if play else 4, "PICK")
            zones.insert(2 if play else 4, "Pickup")
        bank(names, zones, [34 if g=="Mallet" else 44 if play else 35 for g in zones])
        pitch()
        brake = ["iDAMP"] if a else []
        patch(["iSTRIKE","iEXC","iP-CV"]+brake, ["oBODY","oTOP"],
              ["iSTRIKE","iEXC","iP-CV"], brake+["oBODY","oTOP"])
    elif n == 47:
        # Move the pitch setter to the far end. Keep burst time under gain.
        bank(["PICK","BRIGHT","LOSS","LENGTH"], ["Attack"]+["Return"]*3,
             [34,44,44,44] if play else [33,36,36,36])
        put("kBURST", 24 if play else 9.4, 74 if play else 68, "Attack")
        if a:
            put("tINVERT", w-20 if play else w-11, 78 if play else 68, "Return")
        touch = ["iTOUCH"] if b else []
        patch(["iPLUCK","iEXC","iL-CV"]+touch, ["oSTRING","oRAW"],
              ["iPLUCK","iL-CV","oSTRING"], ["iEXC"]+touch+["oRAW"])
    elif n == 48:
        bank(["TAILA","BRIDGE","TAILB"], ["Body A","Transfer","Body B"],
             [34,44,34] if play else [33,37,33])
        pitch("DETUNE", "kWEIGHT" if a else None)
        lift = ["iLIFT"] if b else []
        patch(["iHIT","iA-IN","iB-IN","iLINK"]+lift, ["oA","oMIX","oB"],
              ["iHIT","iA-IN","iLINK","iB-IN"], ["oA","oMIX","oB"]+lift)
    elif n == 49:
        names = ["PRESS","SPEED","LOSS"] + (["ROSIN"] if b else [])
        if b and play:
            names[-2:] = ["ROSIN","LOSS"]
        bank(names, ["Bow" if x in ("PRESS","SPEED") else "Surface" if x=="ROSIN" else "Body"
                     for x in names], [34,34,34] if a and not play else [35,35]+[44 if play else 37]*(len(names)-2))
        pitch(middle="tREV" if a else None)
        patch(["iP-CV","iS-CV","iEXC"], ["oBODY","oSLIP"],
              ["iP-CV","iS-CV","iEXC"], ["oBODY","oSLIP"])
    else:
        bank(["AIR","VENT","HISS"], ["Breath","Register","Wind"], [35,35,44 if play else 33])
        pitch(middle="tBORE" if a else None)
        tongue = ["iTONGUE"] if b else []
        patch(["iBREATH","iV-CV"]+tongue, ["oPIPE","oWIND"],
              ["iBREATH"]+tongue+["iV-CV"], ["oPIPE","oWIND"])

    keys = {p["id"] for p in c["controls"]}
    pairs = [pair.split(":") for pair in PAIRS[n].split() if set(pair.split(":")) <= keys]
    entry = {e["signal"]: e["destination"] for e in c["diagram"]["edges"]
             if e["source"]=="hands" and e["destination"] in ("excite","body")}
    signal = []
    for end, sources in OUTPUTS[n].items():
        for source in sources.split():
            if source in keys:
                path = ["excite","body"] if entry[source[1:]]=="excite" else ["body"]
                signal.append([source]+path+[end])
    return hp, parts, dict(signal=signal, pairs=pairs, faders=adapter.tracks(parts), offsets=offsets)
