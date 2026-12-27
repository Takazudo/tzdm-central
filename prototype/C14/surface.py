"""Editable printed legends and electrical definitions for both front studies."""

from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

SWITCH = {"WIDE": ["1", "2"], "FIFTH": ["UNI", "5TH"], "GRID": ["12", "6"], "ALOCK": ["ALL", "A1ST"]}
LABEL = {"FOLDED": "FOLD", "ALOCK": "LOCK", "SMOOTH": "SMTH"}
ROLE = {
    66: {
        "PITCH": ("Incoming melody", "0…3 V"),
        "FOLDED": ("Melody plus SHIFT", "−0.10…3.10 V"),
        "SHIFT": ("Signed transposition", "−3…+2 V"),
        "FLOOR": ("Lower edge", "0…1 V"),
        "FINE": ("Trim lower edge", "±49.5 mV"),
        "GUARD": ("Widen both switching margins", "0…23.0 mV per side"),
        "WIDE": ("Select window in octaves", "1 or 2"),
        "JUMP": ("One pulse per resolved offset transition", "0/5 V"),
    },
    67: {
        "LEAD": ("Anchor pitch", "0…4 V"),
        "MATE": ("Free pitch", "0…4 V"),
        "VOICE": ("Smoothed selection", "0…4.59 V"),
        "HELD": ("High while captured, independent of pause", "0/5 V"),
        "CATCH": ("Enter inside this radius", "0…0.50 V"),
        "EXTRA": ("Add to release radius", "0…0.50 V"),
        "SLIDE": ("Smooth changes, direct at zero", "0…101.5 ms pole"),
        "FIFTH": ("Raise anchor by seven semitones", "0 or +583.3 mV"),
        "PAUSE": ("High stores the post-slide voltage", "gate"),
    },
    68: {
        "CV": ("Travel along the curve", "0…3 V"),
        "START": ("Height at 0 V", "0…5 V"),
        "LOW": ("Height at 1 V", "0…5 V"),
        "HIGH": ("Height at 2 V", "0…5 V"),
        "END": ("Height at 3 V", "0…5 V"),
        "SHIFT": ("Offset the result", "±0.5 V"),
        "SMOOTH": ("Round the corners", "0…10.15 ms pole"),
        "CURVE": ("Smoothed contour plus offset", "−0.5…5.5 V"),
        "SLOPE": ("High on positive output movement above threshold", "0/5 V"),
        "BACK": ("Descending height at 1 V", "0…5 V"),
        "HOLD": ("High freezes output after smoothing", "gate"),
    },
    69: {
        "NOTE": ("Pitch before attraction", "0…4 V"),
        "TUNED": ("Pitch plus applied correction", "−0.12…4.12 V"),
        "ERROR": ("Applied correction including pull", "±4.12 V"),
        "ROOT": ("Grid origin", "0…1 V"),
        "TRIM": ("Fine origin adjustment", "±41.67 mV"),
        "STICK": ("Boundary memory each way", "0…10 mV"),
        "GRID": ("Intervals per octave", "12 or 6"),
        "PULL": ("Fraction corrected", "0…100%"),
        "UP": ("Apply positive error", "0…100%"),
        "DOWN": ("Apply negative error", "0…100%"),
        "SNAP": ("Rising edge updates target", "gate"),
    },
    70: dict(
        LIMIT=("Common ceiling", "0…5 V"),
        RELAX=("Slow ceiling motion", "0…101.5 ms pole"),
        FREE=("Unused positive allowance", "0…5 V"),
        ALOCK=("Give A first claim", "shared or A first"),
        CAP=("Move ceiling before smoothing", "0…5 V"),
        DEPTH=("Signed CAP amount", "−1…+1"),
        **{n: ("Demand " + n + ", negatives rejected", "−5…+5 V") for n in "ABC"},
        **{n + "WT": ("Scale demand " + n, "0…100%") for n in "ABC"},
        **{"O" + n: ("Allocated share for " + n, "0…5 V settled") for n in "ABC"},
    ),
}


def surface(b):
    signals, returns, outputs, bits = [], [], [], []
    for c in b.ident["controls"]:
        p, n = c[0], c[1:]
        function, span = ROLE[b.idx][n]
        priority = (
            "secondary"
            if n in ("FINE", "TRIM", "STICK", "GUARD", "RELAX", "SMOOTH", "SLIDE")
            else "live"
        )
        normal = "Live position, clockwise increases"
        load = "Buffered track"
        lamp = None
        states = []
        block = "hands"
        op = {"i": "input", "s": "slider", "b": "signed", "k": "knob", "t": None, "o": "cv"}[p]
        if p == "i":
            normal, priority, load = "0 V", "patch", "1 MΩ, series 4.7 kΩ"
            if c in b.trigger:
                op, load, span = (
                    "gate",
                    "100 kΩ shunt and 100 kΩ sense",
                    "0…5 V, ~1.83 V rise and 1.33 V fall",
                )
                bits.append(n)
            else:
                signals.append(n)
        elif p == "o":
            block, priority, normal, load = (
                "send",
                "patch",
                "TN isolated, live result",
                "≥100 kΩ, 0…10 nF",
            )
            outputs.append(n)
        elif p == "t":
            states = SWITCH[n]
            normal, load, priority = "Maintained, open then grounded", "10 kΩ pull-up", "setup"
            bits.append(n)
            if n == "GRID":
                op = "toggle"
            else:
                b.front(c, "C908280", "2 sense, 1 ground, 3 open")
                b.resistor(n + "pull", 10, "5V", n + "contact", 6, "hands")
                b.resistor(n + "filter", 100, n + "contact", n + "RC", 6, "hands")
                b.rc(n + "debounce", "C100", n + "RC to ground", 6, "hands")
                b.job("nand", n + " active high, both inputs " + n + "RC", "hands")
        elif n in ("RELAX", "SMOOTH", "SLIDE"):
            op = None
            load = "100 kΩ rheostat, local follower"
            b.slew(
                n,
                *{
                    "SLIDE": ("selected", "glide", "C1u"),
                    "SMOOTH": ("shape", "smooth", "C100"),
                    "RELAX": ("ceiling", "limitSlow", "C1u"),
                }[n],
            )
        else:
            signals.append(n)
            if p == "b":
                normal = "Centre detent zero. Check actual offset"
            if p == "s":
                normal = "Up increases, continuous"
                lamp = "Red shows setting"
                if b.idx == 68 or n.endswith("WT"):
                    op = None
                    src = "basis" + ("LOW" if n == "BACK" else n) if b.idx == 68 else "positive" + n[0]
                    if src not in returns:
                        returns.append(src)
                    b.front(
                        c, "C17590043", f"1 ground, 3 {src}, 2 {n} wiper, B anode, E cathode, L open"
                    )
                    b.amp(n + " B", n, n + " E", "hands")
                    b.resistor(n + "lamp", 2, n + " E", "GND", 6, "hands")
                    b.part(
                        n + "return",
                        "hands",
                        "C2500",
                        "discrete",
                        "Lamp return",
                        "1 " + n + " E, 3 " + n + " B, 2 open",
                    )
                    lamp = (
                        "Red follows weighted contribution before selection. Dark with zero excitation"
                    )
                b.amp(n, n + " wiper independent of lamp", block="hands")
        if op:
            b.call(op, block, "front" + c, control=c)
        b.controls.append(
            {
                "id": c,
                "label": LABEL.get(n, n),
                "role": ROLES[p],
                "role_alias": None,
                "reason": "Short legend keeps the hand path clear" if n in LABEL else None,
                "function": function,
                "priority": priority,
                "range": span,
                "normal": normal,
                "load": load,
                "states": states,
                "lamp": lamp,
                "centre_zero": p == "b",
                "block": block,
                "instance": "pending",
            }
        )
    b.cross("hands", "path", "buffered CV", signals)
    b.cross("hands", "path", "3V2 contact" if b.idx == 69 and not b.trigger else "discrete state", bits)
    b.cross("path", "hands", "track drive", returns)
    b.cross("path", "send", "buffered output", outputs)
    finish(b, b.ident["controls"])
