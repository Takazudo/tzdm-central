"""Register keys and proposed electrical interfaces. Motion is viewed from the front."""
from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

COMMON = {
    "TRIG": ("Strike on qualified rise, release rearms", "0…5 V, high and low ≥1 ms"),
    "ACC": ("Sample dynamics on TRIG, no independent strike", "0…5 V gives 0.55…1 gain"),
    "OUT": ("Complete voice after mix and ceiling", "±3.52 V peak nominal limit"),
}

# One entry per musical role, including the independent variant additions.
ROLES_BY_STUDY = {
    131: {
        "BASE": ("Resting tank frequency", "40…65 Hz"),
        "TAIL": ("Increase regenerative feedback after and during onset", "0…0.90 return duty"),
        "TONE": ("Brighten the parallel strike", "300…4500 Hz low-pass"),
        "PUNCH": ("Shorten the initial tank time constant", "1…1.45× frequency for 4 ms at full ACC"),
        "PITCH": ("Transpose BASE at the next hit", "±5 V"),
        "SPAN": ("Increase pitch response", "0…0.1 octave/V"),
        "DAMP": ("High loads the bridge and blocks new strikes", COMMON["TRIG"][1]),
        "ENV": ("Rectified tank follower before strike mix", "0…4.81 V nominal"),
    },
    132: {
        "BASE": ("Set VCO landing frequency", "36…88 Hz"),
        "BEND": ("Increase initial pitch offset", "0…24 semitones"),
        "FALL": ("Lengthen pitch envelope", "8…90 ms time constant"),
        "ATT": ("Raise pulse and noise together", "0…1"),
        "DEC": ("Lengthen body loudness decay", "45…420 ms time constant"),
        "DRIVE": ("Increase gain into body shaper", "1…4×"),
        "BODY": ("Shaped body after loudness, before attack", COMMON["OUT"][1]),
        "BENDCV": ("Offset bend depth at strike", "±5 V, 2.4 semitones/V"),
        "CLICK": ("Pulse and noise after ATT alone", COMMON["OUT"][1]),
    },
    133: {
        "TUNE": ("Move both bridged-T poles together", "135…180 Hz lower"),
        "TONE": ("Transfer shell weight from lower to upper", "0…1 upper fraction"),
        "SNAP": ("Raise wire path without stealing skin level", "0…1"),
        "WIRE": ("Lengthen wire decay", "18…180 ms time constant"),
        "RATIO": ("Raise upper mode relative to lower", "1.32…1.70×"),
        "SKIN": ("Balanced shell bus before wires", COMMON["OUT"][1]),
        "NOISE": ("Replace the internal noise before the wire filter", "±3 V peak audio"),
        "HP": ("Remove low frequencies from the selected noise", "350…4500 Hz"),
    },
    134: {
        "TUNE": ("Set lower oscillator landing pitch", "130…240 Hz"),
        "BEND": ("Increase pitch kick on both modes", "0…9 semitones"),
        "SNAP": ("Raise summed wire contribution", "0…1"),
        "TONE": ("Shift wire weight toward the short bright branch", "0…1 bright fraction"),
        "DEC": ("Lengthen shell decay independently", "30…240 ms time constant"),
        "SPLIT": ("Lower dark cutoff and raise bright cutoff", "2400→900 Hz LP, 3000→6500 Hz HP"),
        "WIRE": ("Both wire branches after SNAP", COMMON["OUT"][1]),
        "ACC2": ("Replace ACC for both wire contours only", "0…5 V gives 0.55…1 gain"),
        "GRAIN": ("Increase local shift rate", "6…30 ksteps/s"),
    },
    135: {
        "BASE": ("Transpose the free-running pair together", "410…640 Hz lower"),
        "RATIO": ("Detune upper square against lower", "1.25…1.65×"),
        "EDGE": ("Move the mixed band-pass upward", "550…1800 Hz centre"),
        "DEC": ("Lengthen the slower fall", "50…380 ms time constant"),
        "RATIOCV": ("Offset the interval continuously", "±5 V, +0.04/V"),
        "PAIR": ("Free-running 0.35 × (lower + upper) before gates and filter",
                 "±0.70 FS, ±3.08 V peak nominal unloaded"),
        "CHOKE": ("High closes both gates and blocks hits", COMMON["TRIG"][1]),
        "ATT": ("Lengthen the first drop of each square", "2…24 ms lower, 1.5× upper"),
    },
}
GATES = {"TRIG": 6, "DAMP": 7, "CHOKE": 7}
SIGNED_CV = {"PITCH", "BENDCV", "RATIOCV"}
BIPOLAR = SIGNED_CV | {"NOISE"}
NORMALS = {"ACC2": "ACC follower via 10 kΩ", "NOISE": "local NOISEBUS via 1.5 kΩ"}


def port(b, cid, name, normal):
    gate = name in GATES
    b.part("jack"+name, "hands", "C56407603", "front", "input",
           f"S GND, T {name}Tip, TN {normal}", control=cid, normal=normal)
    b.resistor(name+"load", 100 if gate else "1M", name+"Tip", "GND", 12, "hands")
    b.resistor(name+"stop", 100 if gate else 4, name+"Tip", name+"sense", 12, "hands")
    if gate:
        b.resistor(name+"hyst", "1M", name+"Q", name+"sense", 6, "hands")
        b.resistor(name+"pull", 10, "3V2", name+"Q", 4, "hands")
        b.part(name+"guard", "hands", "C47546", "discrete", "Gate clamp",
               "1 GND 2 VCC 3 "+name+"sense")
        b.job("cmp", f"{name}Q to GPIO{GATES[name]}, + {name}sense, − TRIP", "hands")
        b.cross("hands", "clock", "3V2 logic", [name+"Q", "GND"])
        return "100 kΩ shunt, 100 kΩ series, 1 MΩ feedback"
    b.part(name+"guard", "hands", "C155248", "discrete", "Low leakage clamp",
           "1 VEE 2 VCC 3 "+name+"sense")
    b.amp(name, name+"sense", block="hands")
    if name == "ACC2":
        b.rc("normalACC", "R10", "ACC to ACC2 TN", 12, "hands")
    if name == "NOISE":
        b.cross("path", "hands", "analog normal", ["NOISEBUS", "GND"])
        b.rc("normalNoise", "R15", "NOISEBUS to NOISE TN", 24, "hands")
    return "1 MΩ shunt, 4.7 kΩ series, source ≤100 Ω"


def surface(b):
    ids = b.ident["controls"]
    b.scan, b.outs = [], []
    b.resistor("tripTop", 20, "+REF", "TRIP", 6, "hands")
    b.resistor("tripBase", 10, "TRIP", "GND", 6, "hands")
    b.rc("tripFilter", "C100", "TRIP to GND", 6, "hands")
    for cid in ids:
        p, n = cid[0], cid[1:]
        function, span = (COMMON | ROLES_BY_STUDY[b.idx])[n]
        block, priority, lamp = "hands", "patch", None
        if p == "i":
            normal = NORMALS.get(n, "0 V")
            load = port(b, cid, n, normal)
        elif p == "o":
            block = "send"
            load = "1.5 kΩ series to ≥100 kΩ, ≤1 nF"
            normal = "Continuous even without TRIG" if n == "PAIR" else "Quiet after settling"
            b.front(cid, "C56407603", f"T {n}Tip, TN open, S GND", block)
            b.amp(n+"Drive", n, block=block)
            b.rc(n+"limit", "R15", f"{n}Drive to {n}Tip", 24, block)
            b.outs.append(n)
        elif p == "s":
            normal, priority = "Up increases", "live"
            load = "10 kΩ linear, wiper 2 independently buffered"
            lamp = "Red tracks manual travel only, B positive, E negative, L free"
            b.call("slider", block, "track", control=cid)
            b.amp(n, "track.panel wiper 2", block=block)
        else:
            normal = "Clockwise increases"
            priority = "live" if n in ("PUNCH", "BEND", "WIRE", "EDGE") else "secondary"
            load = "100 kΩ linear, buffered, no detent"
            b.front(cid, "C5830005", f"1 GND 3 +REF 2 {n}Tap")
            b.amp(n, n+"Tap", block=block)
        if p != "o" and n not in GATES:
            b.scan.append(n)
        b.controls.append(dict(id=cid, label=n, role=ROLES[p], role_alias=None, reason=None,
                               function=function, priority=priority, range=span, normal=normal,
                               load=load, states=[], lamp=lamp, centre_zero=False,
                               block=block, instance="allocate"))
    for j in range(0, len(b.scan), 2):
        b.cross("hands", "path", "buffered analog", b.scan[j:j+2]+["GND"])
    b.cross("path", "send", "line drive", b.outs+["GND"])
    finish(b, ids)
    b.plan["extras"].extend([
        dict(id="housing", category="mechanical", qty=1, controls=[],
             description="External grounded 3U host enclosure, fit and rail access open"),
        dict(id="patch", category="lead", qty=sum(i[0] in "io" for i in ids),
             controls=[i for i in ids if i[0] in "io"], description="External TS leads for full patch test"),
    ])
