"""Signal paths of the five studies. Nets keep one name across the CSV, the tiles and the text."""

from math import log, pi


def pitch_budget(b):
    """Worst sum and root-sum-square at 5 V, ±10 K around the calibration temperature."""
    terms = {
        "DAC INL ±1 LSB": 2.5 / 65536 * 2.0861e6,
        "pedestal and code rounding": 0.5 * 2.5 / 65536 * 2.0861e6,
        "DAC reference 5 ppm/K": 5 * 5.135 * 10,
        "DAC gain 1 ppm/K typical": 5.135 * 10,
        "DAC offset 2 µV/K typical": 2 * 2.0861 * 10,
        "two amplifier offsets 2.5 µV/K": (2.5 * 2.0861 + 2.5) * 10,
        "gain resistors 50 ppm/K apart": 50 * 5.135 * (1 - 1 / 2.0861) * 10,
        "pedestal 200 ppm/K and reference 8 ppm/K": 208 * 0.135 * 10,
    }
    cent = 1e6 / 1200
    worst = sum(terms.values())
    rss = sum(t * t for t in terms.values()) ** 0.5
    b.pitch_terms = {k: v / cent for k, v in terms.items()}
    b.number("Pitch step", "2.5 V / 65536 × 2.0861 × 1200", 2.5 / 65536 * 2.0861 * 1200, "cent",
             "One DAC code at the tip. The finest correction the calibration can make")
    b.number("Pitch error, worst sum", " + ".join(f"{v / cent:.2f}" for v in terms.values()), worst / cent, "cent",
             "At 5 V, 10 K from the calibration temperature. INL, rounding, DAC reference, gain, offset, amplifiers, "
             "resistor tracking, pedestal. Every term at its limit and with the same sign")
    b.number("Pitch error, root sum square", "√Σ term²", rss / cent, "cent",
             "Same terms taken as independent. Typical values stand where the maker gives no limit")
    b.number("Pitch range", "2.5 × 2.0861 − 0.135", 2.5 * 2.0861 - 0.135, "V",
             "Top code. The highest note used is 5 V, so 80 mV remain for gain calibration")
    b.number("Settling before an event", "100 µs × ln(6000 / 1)", 0.1 * log(6000), "ms",
             "100 kΩ and 1 nF at the tip, a 5 V jump down to one cent. Events wait 1 ms")


def brain(b, names, *, sar=False, slots=None):
    if sar:
        b.precise("sar", ["Pitch input through the averaging network"])
        b.ports("CONV", "RX", "SCLK")
    b.precise("pair", slots)
    b.ports("SYNC", "TX", "DCLK")
    b.scan(names)


def stairs(b):
    names = ["STEPS", "ROUND", "OFFSET", "IN", "S-CV"]
    brain(b, names, slots=["OUT level", "Code zero, output open"])
    b.edge("brain", "path", "DA", "level 0…2.5 V")
    b.resistor("levelRF", 1, "DA", "levelPlus", 4)
    b.rc("levelRFc", "C10", "levelPlus to GND", 4)
    for tag, leg in (("G1", "GND"), ("G2", "GND"), ("Ref", "+REF"), ("Back", "LEVEL")):
        b.resistor("level" + tag, 51, leg, "levelMinus", 10)
    b.amp("LEVEL", "levelPlus", "levelMinus")
    # Until the converters have been read back the output rests at 0 V, not at the lowest step.
    b.resistor("armRest", 4, "ARM", "GND", 4, "brain")
    b.raw("edgeARM", "C138002", "ARM", "GP6", 0.5, "brain", "Output enable damping")
    b.edge("brain", "path", "ARM", "output enable")
    b.mux("LEVEL", "ARM", "STAIR")
    b.resistor("mute", "1M", "STAIR", "GND", 10)
    b.amp("OUTB", "STAIR")
    b.call("cv", "send", "frontoOUT", control="oOUT")
    b.cross("path", "send", "stairs", ["OUTB"])
    b.gate_out("EDGE", 12)
    if b.v == "A":
        b.probe("CLK", 8, 14)
    if b.v == "B":
        b.diff("RESTB", "IN", "OUTB")
        b.call("cv", "send", "frontoREST", control="oREST")
        b.cross("path", "send", "remainder", ["RESTB"])
        b.number("Remainder error", "4 × 0.1% / 2 × 5 V", 10.0, "mV",
                 "Four 51 kΩ arms at opposite limits, IN and OUT at the same end of the range. Trim is not fitted")
    b.number("Output step", "4 × 2.5 / 65536", 4 * 2.5 / 65536 * 1e6, "µV", "One code at OUT = 4 DA − 5 V")
    b.number("Smallest stair", "10 / 15", 10 / 15, "V", "N = 16. N = 2 gives one stair of 10 V")
    b.number("Decision error", "1/2 code + 0.1% arms + 20 mV band", 1.7 + 10 + 20, "mV",
             "Where a stair begins. It moves the edge of a tread and never its height")
    b.number("Top speed with full rounding", "1 / 0.25 s", 4.0, "steps/s",
             "Slower than this every corner is finished before the next. At N = 16 that is a ramp of 2.67 V/s")
    b.number("Top speed without rounding", "1 / 3 ms", 1000 / 3, "steps/s",
             "2 ms EDGE and 1 ms rest. Faster steps still reach OUT but share one EDGE")


def note_input(b):
    """IN to the SAR through group 14's average: (IN + 15)/8 of a 4 V reference made from the same 5 V."""
    for j in range(5):
        b.resistor("ref" + str(j + 1), 51, "refTap" + str(j) if j else "GND", "+REF" if j == 4 else "refTap" + str(j + 1), 6)
    b.amp("REF4B", "refTap4")
    b.raw("refFeed", "C109318", "REF4B", "REF4", 0.2, "path", "Reference isolation")
    for j, src in enumerate(["IN", "+REF", "+REF", "+REF", "GND", "GND", "GND", "GND"]):
        b.resistor("average" + str(j + 1), 51, src, "MEAN", 12)
    b.amp("MEANB", "MEAN")
    b.raw("sarSeries", "C105588", "MEANB", "bucket", 2, "path", "SAR isolation")
    b.rc("sarBucket", "C1", "bucket to GND", 6)
    b.edge("path", "brain", "bucket REF4", "input and reference of the converter")
    lsb = 8 * 4 / 65536 * 1200
    b.number("Input step", "8 × 4 V / 65536 × 1200", lsb, "cent", "One converter code at IN")
    b.number("Decision line error", "2 + 0.5 codes, 0.1% arms at 5 V", 2.5 * lsb + 0.001 * 5 * 1200, "cent",
             "Before calibration. It moves the point where the choice is made. OUT itself is always a scale note")


def fuzzy(b):
    names = ["FUZZ", "ROOT"] + (["F-CV"] if b.v == "A" else [])
    brain(b, names, sar=True, slots=["OUT note", "Code zero, output open"])
    note_input(b)
    b.edge("brain", "path", "DA", "note 0…2.5 V")
    b.pitch("OUT")
    b.gate_out("UPPER", 12)
    b.gate_out("LOWER", 13)
    b.probe("TRIG", 8, 14)
    b.number("Halfway spread", "√(1000 × 0.25) / 1000 × 100", 1000**0.5 * 0.5 / 10, "%",
             "One standard deviation of the UPPER share in 1000 RANDOM draws. The stated bound is ±5%, 3.2 deviations")
    b.number("Free draw rate", "1 / 125 ms", 8.0, "draws/s", "No cable in TRIG and IN inside the random zone")
    b.number("Trigger to event", "0.05 + 0.02 + 1.0", 1.07, "ms",
             "Read IN eight times, write the DAC, wait. UPPER or LOWER rises after the pitch has settled")


def rungs(b):
    # Track and input buffers, then two equal divider loads so that all lines keep their place.
    b.resistor("inLimit", 4, "IN", "INCLAMP")
    b.clamp("inClamp", "GND", "VCC", "INCLAMP", "path")
    b.amp("INB", "INCLAMP")
    for end in ("TOP", "BOTTOM"):
        b.resistor(end + "arm", 51, end, end + "tap", 6)
        b.resistor(end + "pad", "1M", end + "tap", "GND", 6)
        b.amp(end + "B", end + "tap")
    taps = ["BOTTOMB", "LINE2", "LINE3", "LINE4", "LINE5", "TOPB"]
    for i in range(5):
        b.resistor("rung" + str(i + 1), 1, taps[i], taps[i + 1], 1.2)
    b.resistor("hystTop", 10, "HYST", "hystTap", 6)
    b.resistor("hystFoot", 100, "hystTap", "GND", 6)
    b.resistor("hystMin", 100, "+REF", "hystTap", 6)
    b.amp("BAND", "hystTap")
    b.resistor("sliceTop", 100, "+REF", "SLICE", 6)
    b.resistor("sliceFoot", 4, "SLICE", "GND", 1)
    lanes = range(1, 7)
    for k in lanes:
        b.resistor(f"lane{k}in", 51, "INB", f"P{k}")
        b.resistor(f"lane{k}back", "1M", f"H{k}", f"P{k}")
        b.job("cmp", f"H{k} open collector, + P{k} and − {taps[k - 1]}")
        b.resistor(f"lane{k}band", 10, "BAND", f"H{k}", 6)
        b.job("cmp", f"ON{k} open collector, + H{k} and − SLICE")
        b.resistor(f"lane{k}pull", 10, "5V", f"ON{k}", 6)
    out = [f"ON{k}" for k in lanes]
    if b.v == "A":
        out = dots(b)
    if b.v == "B":
        b.neg("LATCH")
        for k in lanes:
            b.job("latch", f"LIT{k} follows ON{k} while notLATCH is high", "time")
        out = [f"LIT{k}" for k in lanes]
        b.number("Latch set-up", "0.075 + 0.15", 0.225, "µs",
                 "10 kΩ into 15 pF of latch input plus the gate. A gate that changes in this window may land on either side")
    for k in lanes:
        b.call("audio", "send", f"frontoG{k}", control=f"oG{k}")
    where = "time" if b.v != "Core" else "path"
    b.cross(where, "send", "0/5 V gate", out)
    full, low = band(5), band(0)
    b.number("Smallest band", "51/1000 × (0.42 − 0.10) V", low * 1000, "mV", "HYST fully left. Out goes this far below its line")
    b.number("Largest band", "51/1000 × (4.58 − 0.10) V", full * 1000, "mV", "HYST fully right")
    b.number("Line error", "4 + 2.4 + 2.6", 9.0, "mV",
             "Comparator offset at −40…85 °C, 1 MΩ loads at ±1%, 50 nA in 51 kΩ. Two lines closer than 18 mV may swap")
    b.number("Ladder current", "5 V / 5 kΩ", 1.0, "mA", "BOTTOM and TOP at opposite ends")
    b.number("Rung error", "0.1% + 0.1% of 5 V × 0.24", 2.4, "mV",
             "Middle line, five 1 kΩ 0.1% parts at opposite limits. Order of the lines cannot change")


def band(hyst):
    """HYST wiper 0…5 V to input-referred hysteresis in volts."""
    g = 1 / 10 + 1 / 100 + 1 / 100
    v = (hyst / 10 + 5 / 100) / g
    return (v - 0.1) * 51 / 1000


def dots(b):
    """Hide a lane when both neighbours are lit. DIR stands in for the lanes beyond either end."""
    b.front("tDOT", "C908280", "2 sense, 1 ground, 3 open")
    b.resistor("dotPull", 10, "5V", "DOTC", 6, "hands")
    b.resistor("dotRC", 100, "DOTC", "DOTRC", 6, "hands")
    b.rc("dotHold", "C100", "DOTRC to GND", 6, "hands")
    b.cross("hands", "time", "lever", ["DOTRC"])
    b.gate("DOTRC", "DOTRC", "DOT")
    b.resistor("dirIn", 51, "TOPB", "DIRP", 6)
    b.resistor("dirBack", "1M", "DIR", "DIRP", 6)
    b.comparator("DIR", "DIRP", "BOTTOMB")
    b.neg("DIR")
    ring = ["DIR"] + [f"ON{k}" for k in range(1, 7)] + ["notDIR"]
    for k in range(1, 7):
        b.job("and", f"BOTH{k} = {ring[k - 1]} AND {ring[k + 1]}", "time")
    for k in range(1, 7):
        b.gate(f"BOTH{k}", "DOT", f"SHOW{k}")
        b.job("and", f"LIT{k} = ON{k} AND SHOW{k}", "time")
    b.number("Dot change-over", "3 × 25 ns", 75.0, "ns",
             "Three gates at 4.5 V and 85 °C. For this time two outputs or none may be lit")
    return [f"LIT{k}" for k in range(1, 7)]


def decibels(b):
    names = ["GAIN", "STEP", "FADE", "G-CV"]
    brain(b, names, slots=["Level command", "Code zero, output open"])
    b.edge("brain", "path", "DA", "level command")
    b.reservoir()
    # Code zero is silence. The top code cannot ask for more than about 1 dB of gain.
    for tag, r, end in (("1", 51, "+REF"), ("2", 51, "biasA"), ("3", 22, "biasB")):
        b.resistor("bias" + tag, r, end, {"1": "biasA", "2": "biasB", "3": "vcPlus"}[tag], 6)
    b.resistor("biasFoot", 51, "vcPlus", "GND", 6)
    b.resistor("vcIn", 51, "DA", "vcMinus", 6)
    b.resistor("vcBack1", 51, "VC", "vcMid", 6)
    b.resistor("vcBack2", 22, "vcMid", "vcMinus", 6)
    b.rc("vcSlow", "C22p", "VC to vcMinus", 6)
    b.amp("VC", "vcPlus", "vcMinus")
    b.cell("gain", "IN", "VC", "turnsum")
    b.transimpedance("turn")
    b.invert("OUTB", [("turn", "R51")], "R51")
    b.call("audio", "send", "frontoOUT", control="oOUT")
    b.cross("path", "send", "stepped audio", ["OUTB"])
    b.gate_out("MOVE", 12)
    if b.v == "A":
        b.resistor("zeroIn", 51, "IN", "zeroPlus")
        b.resistor("zeroLift", 51, "+REF", "zeroPlus")
        b.clamp("zeroClamp", "GND", "VCC", "zeroPlus", "path")
        b.resistor("zeroMid1", 51, "+REF", "zeroMinus", 6)
        b.resistor("zeroMid2", 51, "zeroMinus", "GND", 6)
        b.comparator("CROSS", "zeroPlus", "zeroMinus")
        b.gate_to_cpu("CROSS", 9)
        b.edge("path", "brain", "CROSS", "zero crossing")
        b.number("Step after a crossing", "2.2 µs × 5 + 10.4 µs + 1 µs", 22.4, "µs",
                 "Half an update at 48 kHz, comparator, control settling to 1%")
        b.number("Residual step at 1 kHz", "sin(2π × 1000 × 22.4 µs) × 100", 14.03, "%",
                 "Share of the peak where the level changes. At 5 kHz it is 65%, so ZERO helps bass and not treble")
        b.number("Longest wait", "1/(2 × 20 Hz)", 25.0, "ms", "Then the step happens anyway. DC always takes this long")
    if b.v == "B":
        b.probe("CLK", 8, 14)
    slope = 73 / 51
    top = 5 * 51 / 175 * (1 + slope)
    b.number("Rest attenuation", "5 × 51/175 × (1 + 73/51) / 0.033", top / 0.033, "dB",
             "Code zero, 3.54 V at the control pin. The cell reaches −100 dB typically, so its floor decides")
    b.number("Most gain possible", "(2.5 × 73/51 − 3.54) / 0.033", (2.5 * slope - top) / 0.033, "dB",
             "Top code. A processor fault cannot make the output louder than this")
    b.number("Level resolution", "2.5/65536 × 73/51 / 0.033", 2.5 / 65536 * slope / 0.033, "dB", "One code")
    b.number("Law drift", "60 dB × 0.33%/K × 10 K", 1.98, "dB",
             "At the −60 dB rung, 10 K from calibration. A 3 dB step becomes 2.9 or 3.1 dB")
    b.number("Control settling", "73 kΩ × 22 pF", 73e3 * 22e-12 * 1e6, "µs", "Smooths the 48 kHz updates of a fade")


def sweep(b):
    names = ["SWEEP", "ROOT", "F-CV"] + (["GLIDE"] if b.v == "B" else [])
    brain(b, names, slots=["PITCH note", "Filter frequency"])
    b.edge("brain", "path", "DA DB", "note and frequency")
    b.reservoir()
    b.pitch("PITCH")
    # DB → −0.22 DB in the PTC stage → ×−2.96 → VCF. The PTC follows the temperature law of the gain cells.
    b.raw("tuneA", "C705772", "DB", "tuneTap", 1.4, "path", "Law input")
    b.raw("tuneB", "C705772", "tuneTap", "tuneMinus", 1.4, "path", "Law input")
    b.part("tunePTC", "path", "ptc", "passive", "Law compensation beside the gain cells", "LAW to tuneMid", stress=0.6)
    b.part("tunePad", "path", "pad", "passive", "Law compensation", "tuneMid to tuneMinus", stress=0.2)
    b.rc("tunePole", "C1", "LAW to tuneMinus", 4)
    b.amp("LAW", "GND", "tuneMinus")
    b.resistor("scaleIn", 51, "LAW", "scaleMinus", 6)
    b.resistor("scaleA", 100, "VCF", "scaleTap", 6)
    b.resistor("scaleB", 51, "scaleTap", "scaleMinus", 6)
    b.rc("scalePole", "C22p", "VCF to scaleMinus", 6)
    b.amp("VCF", "GND", "scaleMinus")
    # RING acts on IN and on the damping together, so the peak stays as loud as IN.
    b.resistor("ringTop", 22, "RING", "ringTap", 6)
    b.resistor("ringFoot", 10, "ringTap", "GND", 6)
    b.amp("VCR", "ringTap")
    b.diff("LOSS", "IN", "BP")
    b.cell("damp", "LOSS", "VCR", "HPsum")
    b.resistor("floor1", "1M", "LOSS", "floorA")
    b.resistor("floor2", "1M", "floorA", "floorB")
    b.resistor("floor3", "1M", "floorB", "HPsum")
    b.resistor("loop", 51, "LP", "HPsum")
    b.transimpedance("HP")
    for src, out in (("HP", "BP"), ("BP", "LP")):
        b.cell("tune" + out, src, "VCF", out + "sum")
        b.rc(out + "cap", "C1", out + "sum to " + out + "lead", 12)
        b.resistor(out + "advance", 1, out + "lead", out, 1)
        b.rc(out + "fast", "C22p", out + "sum to " + out, 12)
        b.amp(out, "GND", out + "sum")
    b.call("audio", "send", "frontoOUT", control="oOUT")
    b.cross("path", "send", "filtered audio", ["BP"])
    if b.v == "A":
        b.gate_to_cpu("HIT", 8)
        b.resistor("pingRest", 10, "PING", "GND", 4, "brain")
        b.raw("edgePING", "C138002", "PING", "GP15", 0.5, "brain", "Ping gate damping")
        b.edge("brain", "path", "PING", "strike length")
        b.resistor("strike", 100, "+REF", "strikeTap", 6)
        b.mux("strikeTap", "PING", "HPsum")
        b.number("Strike level", "2 × 5 V × 51/100", 5.1, "V",
                 "Peak of the ring right after a strike of half a period, before losses. Same at every note")
        b.number("Strike length", "1000 / (2 × 65.41 Hz)", 1000 / (2 * 65.41), "ms",
                 "At the lowest note. The highest needs 0.24 ms. A fixed 0.26 ms would be 24 dB quieter at the bottom")
    if b.v == "B":
        b.gate_out("MOVE", 12)
    unity = 1 / (2 * pi * 51e3 * 1e-9)
    octave = 33 * 6.0206
    b.number("Frequency at 0 V control", "1/(2π × 51 kΩ × 1 nF)", unity, "Hz", "Both cells at unity gain. The range ends below it")
    b.number("Control per octave", "33 mV/dB × 6.02 dB", octave, "mV", "At VCF. 0.166 mV is one cent")
    b.number("Control at the lowest note", "33 mV × 20 log10(3121/65.41)", 33 * 20 * log(unity / 65.41) / log(10) / 1000, "V",
             "0 V at PITCH is C2, 65.41 Hz. 5 V is C7, 2093 Hz")
    b.number("Filter step", "2.5/65536 × 1300/6020 × 151/51 / 0.1987 × 1200", 2.5 / 65536 * 1300 / 6020 * 151 / 51 / 0.19868 * 1200, "cent", "One code of DB")
    worst = 1200 * 5.577
    b.number("Filter drift, compensated", "6692 cent × (3300 − 3161 ± 308) ppm/K", worst * 447e-6, "cent/K",
             "Worst case at C2. At C7 it is 0.31")
    b.number("Resistor share of the drift", "6692 cent × 100 ppm/K", worst * 1e-4, "cent/K",
             "Four 25 ppm/K parts in the control path, all against each other, at C2")
    b.number("PTC self-heating", "(0.33 mA)² × 1 kΩ × 250 K/W × 0.41%/K × 6692 cent", 0.33e-3**2 * 1000 * 250 * 0.0041 * worst, "cent",
             "At C2. It comes and goes within seconds after a jump between far notes")
    b.number("Filter drift without the PTC", "6692 cent × 3300 ppm/K", worst * 3300e-6, "cent/K", "At C2, for comparison")
    b.number("Smallest loss", "51/3000 + 0.004", 0.0213, "1/Q",
             "RING fully up: 0.0170 from three 1 MΩ and 0.0043 from the cell at 47 dB. Nominal Q 47")
    b.number("Phase margin of the loss", "0.0213 − 2π × 2093 × 0.5 µs", 0.0213 - 2 * pi * 2093 * 0.5e-6, "1/Q",
             "At C7 with 0.5 µs of delay that the two 1 kΩ leads do not cancel. Above zero the ring dies away")


ENGINES = {166: stairs, 167: fuzzy, 168: rungs, 169: decibels, 170: sweep}
