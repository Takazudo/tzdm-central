"""Hand positions in panel millimetres. Each study uses one upright, rising track."""
from importlib import import_module

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render

# Each grip paired with the fader is exercised over the whole throw.
GESTURES = {
    "P131": ("sTAIL", "kPUNCH"),
    "P132": ("sFALL", "kBEND"),
    "P133": ("sTONE", "kSNAP"),
    "P134": ("sSNAP", "kTONE"),
    "P135": ("sRATIO", "kEDGE"),
}
SECOND = {
    "P131-A": "kBASE kSPAN", "P132-A": "kDEC kDRIVE",
    "P133-A": "sTONE kRATIO", "P133-B": "kWIRE kHP",
    "P134-A": "kTONE kSPLIT", "P134-B": "sSNAP kGRAIN",
    "P135-B": "kATT kDEC",
}

# Branches before the final sum. In particular PAIR is always running,
# ENV precedes TONE, SKIN precedes wires, and CLICK never sees the VCO.
TAPS = {
    "P131-B": ("oENV", "iTRIG iACC kBASE sTAIL kPUNCH iDAMP"),
    "P132-A": ("oBODY", "iTRIG iACC kBASE kBEND sFALL kDEC kDRIVE"),
    "P132-B": ("oCLICK", "iTRIG iACC kATT"),
    "P133-A": ("oSKIN", "iTRIG iACC kTUNE sTONE kRATIO"),
    "P134-A": ("oWIRE", "iTRIG iACC sSNAP kTONE kSPLIT"),
    "P135-A": ("oPAIR", "kBASE sRATIO iRATIOCV"),
}


def paths(circuit):
    # Influence paths through the actual converter and clock blocks. The C27
    # analysis resolves individual functions inside those blocks.
    def route(control, output):
        if control in ("iTRIG", "iDAMP", "iCHOKE"):
            return [control, "clock", "path", output]
        return [control, "path", "clock", "path", output]

    key = circuit["key"]
    lines = [route(c["id"], "oOUT") for c in circuit["controls"] if c["id"][0] != "o"]
    if key in TAPS:
        tap, sources = TAPS[key]
        lines.extend(route(name, tap) for name in sources.split())
    return lines


# Compact. Keep the thumb on the right of the punch, bend, wire or filter
# grip. Move the less frequent adjustment above the track on the five-pot sets.
# Each row gives HP, track centre, then the separate rotary targets.
COMPACT = {
    "P131-Core": (6, (24.1, 47), "BASE 9.25 18 PUNCH 9.25 47 TONE 9.25 78"),
    "P131-A": (6, (24.15, 51), "BASE 9.25 16 SPAN 9.25 35 PUNCH 9.25 54 TONE 9.25 74"),
    "P131-B": (7, (27, 43), "BASE 10 17 PUNCH 10 43 TONE 10 71"),
    "P132-Core": (6, (24.2, 39), "ATT 9.4 17 BEND 9.4 37 DEC 9.4 59 BASE 12 83"),
    "P132-A": (7, (26, 57), "ATT 9.2 17 BEND 9.2 36 DRIVE 9.2 55 DEC 9.2 74 BASE 25.8 25"),
    "P132-B": (7, (28, 38), "ATT 10 17 BEND 10 36 DEC 10 55 BASE 10 74"),
    "P133-Core": (6, (24, 53), "TUNE 9.2 19 SNAP 9.2 53 WIRE 9.2 79"),
    "P133-A": (6, (24.15, 46), "TUNE 9.25 16 RATIO 9.25 35 SNAP 9.25 54 WIRE 9.25 73"),
    "P133-B": (6, (24.15, 37), "TUNE 9.25 17 SNAP 9.25 36 WIRE 9.25 55 HP 9.25 74"),
    "P134-Core": (6, (24.25, 63), "TUNE 9.35 17 BEND 9.35 37 TONE 9.35 61 DEC 9.35 82"),
    "P134-A": (7, (26, 56), "TUNE 9.2 16 BEND 9.2 35 TONE 9.2 54 SPLIT 9.2 74 DEC 25.8 24"),
    "P134-B": (7, (26, 58), "TUNE 9.2 18 BEND 9.2 37 TONE 9.2 56 GRAIN 9.2 75 DEC 25.8 26"),
    "P135-Core": (6, (24.15, 41), "BASE 9.25 17 EDGE 9.25 41 DEC 9.25 75"),
    "P135-A": (7, (27, 39), "BASE 10 16 EDGE 10 39 DEC 10 70"),
    "P135-B": (6, (24.15, 34), "BASE 9.25 16 EDGE 9.25 35 ATT 9.25 54 DEC 9.25 73"),
}

# Play. Divide setup and accent moves into different reaches. The cable
# column has its own outside labels to keep lower ports identifiable.
PLAY = {
    "P131-Core": (9, (36, 74), "BASE 21 20 TONE 35 37 PUNCH 20 74"),
    "P131-A": (10, (41, 78), "BASE 21 19 SPAN 41 19 PUNCH 22 81 TONE 24 46"),
    "P131-B": (9, (21, 68), "BASE 34 19 TONE 36 42 PUNCH 36 75"),
    "P132-Core": (10, (40, 76), "BASE 39 18 BEND 21 77 ATT 21 31 DEC 21 105"),
    "P132-A": (10, (41, 65), "BASE 41 17 BEND 21 65 ATT 21 30 DEC 22 93 DRIVE 41 96"),
    "P132-B": (10, (23.5, 71), "BASE 41 18 BEND 41 71 ATT 21 33 DEC 40 101"),
    "P133-Core": (9, (21, 47), "TUNE 35 19 SNAP 36 52 WIRE 31 91"),
    "P133-A": (10, (21, 58), "TUNE 21 20 RATIO 41 25 SNAP 41 58 WIRE 41 98"),
    "P133-B": (10, (40, 41), "TUNE 21 18 SNAP 21 47 WIRE 21 88 HP 41 88"),
    "P134-Core": (10, (40, 84), "TUNE 21 18 BEND 41 27 TONE 21 84 DEC 21 50"),
    "P134-A": (10, (21, 80), "TUNE 21 17 BEND 41 17 TONE 41 73 DEC 21 43 SPLIT 41 99"),
    "P134-B": (10, (41, 74), "TUNE 21 20 BEND 41 20 TONE 21 66 DEC 21 43 GRAIN 21 97"),
    "P135-Core": (9, (21, 57), "BASE 26 20 EDGE 36 57 DEC 33 99"),
    "P135-A": (10, (22, 48), "BASE 41 19 EDGE 41 53 DEC 32 94"),
    "P135-B": (10, (41, 44), "BASE 21 18 EDGE 21 46 ATT 21 90 DEC 41 90"),
}


def plan(circuit, name):
    key = circuit["key"]
    compact = name == "Compact"
    hp, axis, positions = (COMPACT if compact else PLAY)[key]
    fader, grip = GESTURES[key[:4]]
    pairs = [[fader, grip]]
    if key in SECOND:
        pairs.append(SECOND[key].split())
    pts, offsets = [], []

    def put(control, x, y, group):
        pts.append(dict(control=control, x=x, y=y, rotation=0, group=group))

    put(fader, *axis, "Live stroke")
    values = iter(positions.split())
    for dial, x, y in zip(values, values, values, strict=True):
        ref = "k" + dial
        put(ref, float(x), float(y), "Live stroke" if ref == grip else
            "Tuning" if dial in ("BASE", "TUNE", "SPAN", "RATIO") else "Shape")

    ids = [c["id"] for c in circuit["controls"]]
    ports = [i for i in ids if i.startswith("i")] + [i for i in ids if i.startswith("o")]
    count = len(ports)
    if compact:
        rows = {
            3: [(5.2, 106), (15, 110), (24.8, 106)],
            4: [(13, 94), (23.5, 94), (5.35, 111), (29.6, 111)],
            5: [(11.5, 94), (23.5, 94), (5.35, 111), (17.5, 111), (29.6, 111)],
        }
        if count == 4 and hp == 6:
            rows[4] = [(5.2, 111), (24.8, 111), (9.8, 94), (20.2, 94)]
            offsets.extend([dict(control="iTRIG", dx=-1.1, dy=-6.55),
                            dict(control="iACC", dx=1.1, dy=-6.55)])
        if count == 5:
            # Long CV names stay above the lead curtain.
            ports = [ports[2], ports[4], *ports[:2], "oOUT"]
        for ref, (x, y) in zip(ports, rows[count], strict=True):
            put(ref, x, y, "Strike" if ref in ("iTRIG", "iACC") else "Patch")
    else:
        ys = {3: (24, 43, 108), 4: (24, 43, 80, 109), 5: (24, 43, 67, 89, 110)}
        # Separate ACC2 from TONE and read RATIOCV below the finger at the lower stop.
        exceptions = {"P134-B": (24, 43, 85, 109), "P135-A": (24, 43, 78, 94, 110)}
        shifts = {"iRATIOCV": 8.2, "iBENDCV": 8.2, "iCHOKE": 7}
        for ref, y in zip(ports, exceptions.get(key, ys[count]), strict=True):
            put(ref, 5.6, y, "Patch column")
            if ref != "iTRIG":
                offsets.append(dict(control=ref, dx=shifts.get(ref, 6.6), dy=-6.6))
    intent = dict(signal=paths(circuit), pairs=pairs, faders=adapter.tracks(pts), offsets=offsets)
    return hp, pts, intent
