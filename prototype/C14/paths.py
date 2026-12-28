"""Signal operations. Names correspond to the terminal and slot tables."""


def fold(b):
    b.ladder()
    b.resistor("floor1", 20, "FLOOR", "floorMid")
    b.resistor("floor2", 20, "floorMid", "floorTap")
    b.resistor("floor3", 10, "floorTap", "GND")
    b.amp("base", "floorTap")
    b.scale("trim", "FINE", 100, 1)
    b.invsum("negFloor", "base", "trim")
    b.invsum("negX", "PITCH", "negFloor")
    b.invsum("x", "negX")
    b.invsum("minusOne", "v1")
    b.scale("guardHigh", "GUARD", 100, 10)
    b.invsum("guardLow", "guardHigh")
    codes = []
    for j, t in enumerate(["minusOne", "GND", "v1", "v2", "v3"]):
        q = "q" + str(j)
        for side, src in [("p", "x"), ("m", t)]:
            b.resistor(q + side + "signal", 51, src, q + side)
            b.resistor(q + side + "level", 51, "+REF", q + side)
            b.resistor(
                q + side + "margin", "1M", q + "guard" if side == "p" else q + "balance", q + side
            )
        b.resistor(q + "match", 10, q + "balance", "GND")
        b.comparator(q, q + "p", q + "m")
        for src, enable in [("guardHigh", q), ("guardLow", b.neg(q))]:
            b.resistor(q + src, 10, src, q + src + "safe")
            b.mux(q + src + "safe", enable, q + "guard")
        codes.append(q)
    if b.v == "A":
        for j, w in [(0, "q1"), (2, "q3"), (4, "GND")]:
            codes[j] = b.either(b.both("WIDE", w), b.both(b.neg("WIDE"), codes[j]))
    terms = ["minusOne", "minusOne"]
    for i, en in enumerate(codes):
        name = "unit" + str(i)
        b.mux("v1", en, name)
        terms.append(name)
    b.invsum("SHIFT", *terms)
    b.invsum("negOut", "PITCH", "SHIFT")
    b.invsum("FOLDED", "negOut")
    if b.v == "B":
        b.run()
        event = "GND"
        for j, q in enumerate(codes):
            late = b.delay(q, "past" + str(j), "R100", "C1")
            event = b.either(event, b.either(b.both(q, b.neg(late)), b.both(b.neg(q), late)))
        b.timer("JUMP", event, "R37", "C100")
        b.number(
            "JUMP",
            "0.7 × 37.4 kΩ × 100 nF",
            2.618,
            "ms",
            "Approximate non-retriggerable interval. Edges within it coalesce",
        )
    b.number(
        "Guard half width",
        "5 × 51 / 11 / (1000 + 10)",
        22.9523,
        "mV",
        "Neglect switch on resistance and comparator bias",
    )
    b.number(
        "Unit error example",
        "1 − 100000 / (100000 + 200)",
        1.996,
        "mV",
        "Assumed 200 Ω switch. Additional ratio and reference errors apply",
    )
    b.number("Folded note", "2.2 − 2", 0.2, "V", "Floor 0.1 V, well clear of the 2 V transition")
    b.number(
        "Neighbour",
        "1.9 − " + ("0" if b.v == "A" else "1"),
        1.9 if b.v == "A" else 0.9,
        "V",
        "Same floor, WIDE on when present",
    )


def unison(b):
    if b.v != "B":
        b.run()
    if b.v == "A":
        prev = "GND"
        for j in range(9):
            tap = "f" + str(j)
            b.resistor("fifth" + str(j), 1, prev, tap, 5)
            prev = tap
        b.resistor("fifthTop", 51, prev, "+REF")
        b.amp("seven", "f6")
        b.choose_path("offset", "seven", "GND", "FIFTH")
        b.invsum("negTarget", "LEAD", "offset")
        b.invsum("anchor", "negTarget")
        b.number(
            "Fifth",
            "5 × 7 / (51 + 9)",
            583.33333,
            "mV",
            "Seven 1 kΩ legs below tap, two and 51 kΩ above",
        )
    else:
        b.amp("anchor", "LEAD")
    b.diff("error", "MATE", "anchor")
    b.negative("rect", "error")
    b.invsum("distance", "error", "rect", "rect")
    for n in ["CATCH", "EXTRA"]:
        b.invert("neg" + n, [(n, "R100")], "R10")
    b.invsum("enter", "negCATCH")
    b.invsum("escape", "negCATCH", "negEXTRA")
    b.compare("near", "enter", "distance")
    b.compare("far", "distance", "escape")
    b.gate(b.neg(b.both("near", b.both("RUN", b.neg("far")))), "released", "HELD")
    b.gate(b.both("RUN", b.neg("far")), "HELD", "released")
    b.choose_path("selected", "anchor", "MATE", "HELD")
    if b.v == "B":
        b.freeze("glide", "PAUSE", "VOICE")
    else:
        b.amp("VOICE", "glide")
    b.number("Capture", "2.0 V × 10 / 100", 0.2, "V", "CATCH at 40%")
    b.number(
        "Escape",
        "(2.0 + 1.0) V × 10 / 100",
        0.3,
        "V",
        "EXTRA at 20%. A 250 mV bend retains the previous decision",
    )
    b.number(
        "Slew pole",
        "(100 + 1.5) kΩ × 1 µF",
        101.5,
        "ms",
        "Maximum nominal. At zero the direct feed bypasses the pole",
    )
    b.number(
        "Captured pitch",
        "1 + 7/12" if b.v == "A" else "1 + 0",
        1 + 7 / 12 if b.v == "A" else 1,
        "V",
        "LEAD 1 V, MATE 150 mV above anchor. Settle before pausing",
    )


def bend(b):
    b.ladder()
    for j in range(4):
        x = "CV" if j == 0 else b.diff("x" + str(j), "CV", "v" + str(j))
        b.negative("r" + str(j), x)
    # Rj is negative. Split rising and falling clipped ramps before making the tents.
    for i in range(3):
        b.diff("ramp" + str(i), "r" + str(i + 1), "r" + str(i))
    for k, a, c in [("START", "v1", "ramp0"), ("LOW", "ramp0", "ramp1"), ("HIGH", "ramp1", "ramp2")]:
        b.diff("basis" + k, a, c)
    b.amp("basisEND", "ramp2")
    low = "LOW"
    if b.v == "A":
        b.resistor("trail", 100, "CV", "past")
        b.rc("trailC", "C1u", "past to GND", 5)
        b.amp("old", "past")
        b.scale("mid", "+REF", 51, 51)
        b.compare("descending", "old", "CV", True)
        low = b.choose_path("middle", "BACK", "LOW", "descending")
        b.number(
            "Direction reversal",
            "51 kΩ / 1 MΩ × 2.5 V / 0.1 s",
            1.275,
            "V/s",
            "Asymptotic minimum slope. Slow reversals retain the old branch",
        )
    b.invsum("negWeight", "START", low, "HIGH", "END")
    b.invert("negTrim", [("SHIFT", "R100")], "R10")
    b.invsum("shape", *(["negWeight"] * 5), "negTrim")
    if b.v == "B":
        b.freeze("smooth", "HOLD", "CURVE")
    else:
        b.amp("CURVE", "smooth")
    b.resistor("look", 100, "CURVE", "recent")
    b.rc("lookC", "C100", "recent to ground", 6)
    b.amp("delayed", "recent")
    b.diff("rise", "CURVE", "delayed")
    b.scale("trip", "+REF", 100, 1)
    # A full negative release can reach −6 V. Add equal lift to both sides.
    for side in ("p", "m"):
        b.resistor("riseLift" + side, 51, "+REF", "SLOPE" + side)
    b.compare("SLOPE", "rise", "trip")
    b.number(
        "Rise criterion",
        "(5/101) / (100 kΩ × 100 nF)",
        4.9505,
        "V/s",
        "Sustained output slope. Comparator offsets and noise excluded",
    )
    b.number(
        "Middle sample",
        "5 × (0.5 × 0.2 + 0.5 × 0.8)" if b.v != "A" else "5 × (0.5 × 0.6 + 0.5 × 0.8)",
        3.5 if b.v == "A" else 2.5,
        "V",
        "CV 1.5 V, LOW 20%, HIGH 80%, zero SHIFT. Return with BACK 60% on A. B holds this sample",
    )
    b.number(
        "Tent lamp",
        "1 V / 2.2 kΩ",
        0.45455,
        "mA",
        "Full height at its knot. Confirm visibility, especially away from a knot",
    )


def budget(b):
    b.part(
        "negativeGuard", "rack", "C47460", "discrete", "Missing rail clamp", "1 K (band) GND, 2 A VEE"
    )
    b.number(
        "Missing-rail clamp bias",
        "V(A2) − V(K1) = VEE − GND",
        -11.3,
        "V",
        "Normal protected rails, reverse biased. Positive VEE excursion forward biases the clamp",
    )
    for n in "ABC":
        b.negative("neg" + n, n)
        b.invsum("positive" + n, "neg" + n)
    if b.v == "B":
        # Centre pot spans ±5, multiplier supplies half of the signed product.
        b.product("halfCap", "CAP", "DEPTH")
        b.invsum("demandNeg", "LIMIT", "halfCap", "halfCap")
        b.invsum("demand", "demandNeg")
        b.diff("over", "demand", "+REF")
        b.negative("above", "over")
        b.negative("below", "demand")
        b.diff("ceiling", "above", "below")
        b.number(
            "Cap at negative half",
            "4 − 0.5 × 2",
            3,
            "V",
            "LIMIT 4 V, CAP 2 V, DEPTH −0.5. Verify multiplier error at ±11.3 V",
        )
    else:
        b.amp("ceiling", "LIMIT")
    for n in "ABC":
        vc = "voiceVC" if n == "A" and b.v == "A" else "sharedVC"
        b.cell("lane" + n, n + "WT", vc, "minus" + n + "sum")
        b.transimpedance("minus" + n)
        b.invsum("O" + n, "minus" + n)
    if b.v == "A":
        b.choose_path("voiceVC", "leadVC", "sharedVC", "ALOCK")
    b.scale("ceilingVC", "+REF", 51, 51)
    for lane in ["shared", "lead"] if b.v == "A" else ["shared"]:
        null = lane + "Null"
        for src in (
            ["limitSlow", "minusA"] if lane == "lead" else ["limitSlow", "minusA", "minusB", "minusC"]
        ):
            b.resistor(lane + src, 51, src, null)
        b.amp(lane + "drive", "GND", null)
        b.rc(lane + "loop", "C100", lane + "drive to " + null, 12)
        b.diode(lane + "clip", "GND", null, "GND")
        b.diode(lane + "steer", lane + "drive", lane + "push", "open")
        b.resistor(lane + "limit", 4, lane + "push", lane + "VC")
        b.diode(lane + "max", lane + "VC", "ceilingVC", "open")
        b.resistor(lane + "release", 100, lane + "VC", "GND")
    for src in ["limitSlow", "minusA", "minusB", "minusC"]:
        b.resistor("free" + src, 100, src, "freeNull")
    b.resistor("freeFb", 51, "negFree", "freeNull")
    b.rc("freeC", "C22p", "negFree to freeNull", 12)
    b.amp("negFree", "GND", "freeNull")
    b.invsum("remaining", "negFree")
    b.negative("negSpare", "remaining")
    b.invert("FREE", [("negSpare", "R51")])
    b.compare("overload", "negFree", "GND")
    b.resistor("statusLimit", 10, "overload", "status")
    b.part(
        "meter",
        "path",
        "C41417360",
        "other",
        "Service monitor",
        "1 status 2 GND 3 sharedVC, high impedance only",
    )
    b.number(
        "Cell input",
        "5 / 51 kΩ",
        98.0392,
        "µA",
        "At unity. Verify distortion and tracking including residual offset",
    )
    b.number(
        "Middle lane",
        "2 × (3 − 2) / (2 + 1)" if b.v == "A" else "2 × 3 / (2 + 2 + 1)",
        2 / 3 if b.v == "A" else 1.2,
        "V",
        "Requests 2, 2, 1 V and settled limit 3 V. Priority enabled on A",
    )
    b.number(
        "Full-demand headroom",
        "0.51 × (3 × 5 − 0)",
        7.65,
        "V",
        "Peak before rectifying FREE. Allow 3.65 V to the assumed positive rail",
    )
    b.number(
        "Integrator rate",
        "1 V / (51 kΩ × 100 nF)",
        196.07843,
        "V/s",
        "Per volt excess before steering. Check saturation recovery and loop stability",
    )
