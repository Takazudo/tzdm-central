"""Independent circuit requirements by function. Never infer these from the recipes."""

from collections import Counter

R1, R10, R20, R51, R100, R1M = "C106235 C98220 C105575 C861458 C14675 C105578".split()
C1, C10, BULK, HF = "C163508 C85973 C15849 C105620".split()
LIMIT = "C4049550"


def require(predicate, reason):
    if not predicate:
        raise ValueError(reason)


def requirements(key):
    n = int(key[1:4])
    a, b = key.endswith("-A"), key.endswith("-B")
    cpu = n in (106, 110)
    prefix, count = {
        106: ("sR", 6),
        107: ("sLV", 8),
        108: ("sPAN", 5),
        109: ("sSEND", 4),
        110: ("sFADE", 6),
    }[n]
    required = {}

    def parts(code, names):
        for name in names.split():
            require(name not in required, "duplicate expectation " + name)
            required[name] = code

    def lanes(code, names):
        for i in range(1, count + 1):
            parts(code, names.replace("#", str(i)))

    def inverter(name):
        parts(R51, name + "In " + name + "Fb")
        parts(HF, name + "Cf")

    def cells(name):
        for i in range(1, 3 if name == "pair" else 4):
            k = name + str(i)
            parts(R51, k + "In")
            parts("C137714", k + "Z")
            parts("C107054", k + "C")

    lanes("C17590043", prefix + "#")
    lanes(R1 if cpu else "C114662", prefix + "#LED")
    if cpu:
        gates = ["iCLK", "iRST"]
        if a:
            gates.append("iFREEZ" if n == 106 else "iLOCK")
        for gate in gates:
            parts(R20, gate + "Top " + gate + "Low")
            parts(R10, gate + "Foot")
            parts("C47546", gate + "Clamp")
        parts(R100, "addr0 addr1 addr2")
        parts(R1, "readR")
        parts(C10, "readC")
        lanes(R100, "lampDown#")
        if n == 110 or b:
            parts(LIMIT, "SDABias SCLBias")
            parts(R1, "armLimit DAProbe DBProbe VREFIOProbe")
            parts(R10, "armLow loHead")
            parts("C114065", "loFoot")
            parts(R20, "hiHead")
            parts(R100, "hiFoot")
            parts("C2869777", "window")
            parts(C1, "DASample DBSample VREFIOSample")
            parts(BULK, "dacBulk dacRef")
    else:
        parts(R100, "rise")
        parts(BULK, "stable")
        parts("C83528", "discharge")
        parts(R10, "wrapR clockR")
        parts(C1, "wrapC clockC")
        lanes(R10, "lateR#")
        lanes(C1, "lateC#")
    if n == 106:
        lanes(R1, "isolate#")
        lanes(R100, "selDown# gDown#")
        parts(R1M, "rest")
        parts(R100, "lapDown")
        if b:
            parts(R1M, "rankLow")
            parts(R51, "accentFb accentG")
    if n == 107:
        lanes(R1M, "bleed#")
        lanes(R1, "dumpLimit# dumpR#")
        lanes(C1, "dumpC#")
        lanes(R51, "mix# match#")
        lanes(R10, "ladder#")
        parts(R1M, "posIdle")
        parts(R51, "dryIn dryFb")
        parts(HF, "dryCf dryMatch")
        if a:
            lanes(LIMIT, "limit#")
            lanes(C10, "store#a store#b")
            parts(R1, "tailDrive")
            parts(R100, "tailPull")
            parts(R10, "tailR")
            parts(BULK, "tailC")
        if b:
            lanes(R51, "wet#")
            parts(R51, "negativeWetR")
            parts(HF, "negativeWetC")
            inverter("restore")
    if n == 108:
        lanes(R1, "protect#")
        lanes(R51, "direct# mirror#")
        parts(R51, "centerU centerD negLR negRR")
        parts(HF, "negLC negRC")
        parts(R1M, "defaultW")
        for k in ("complement", "phaseL", "phaseR"):
            inverter(k)
        for k in ("stay", "swap"):
            cells(k)
            parts(R51, k + "Set")
            parts("C14665", k + "Int")
            parts("C99782", k + "Ctl")
            parts("C83528", k + "Up")
            parts("C2500", k + "Clamp")
        if a:
            inverter("difference")
            parts(R51, "diffL diffG")
            parts(HF, "diffMatch")
        if b:
            parts(R1, "floor")
            parts(BULK, "slew")
    if n == 109:
        lanes(R100, "silent#")
        lanes(R1, "mixProtect#")
        lanes(LIMIT, "norm#")
        parts(R1M, "mixIdle")
        parts("C163425", "hitR")
        parts(C10, "hitC")
        if a:
            lanes("C122538", "tailIn#")
            parts("C122538", "tailGaina tailGainb tailGainc tailGaind")
            parts(HF, "tailHF")
            inverter("tailRestore")
        if b:
            parts(R1M, "bypIdle")
            parts(R10, "dryR wetR")
            parts(C1, "dryC wetC")
    if n == 110:
        cells("pair")
        for k in "XY":
            lanes(R1, "isolate" + k + "#")
            lanes(R100, k + "#Low")
            parts(R1M, k + "Idle")
            parts(R100, "safe" + k + "Low")
            for tag, length in (("Top", 3), ("Feed", 2), ("Loop", 3), ("Foot", 2)):
                for i in range(length):
                    parts(R51, k + tag + str(i))
        parts(R51, "negXR negYR sumX sumY OUTR")
        parts(HF, "negXC negYC OUTC")
        parts(R100, "nextIdle")
        if b:
            parts(R100, "takeXLow takeYLow")
            parts(R1M, "incomingIdle")
            parts(LIMIT, "pairLimit")
            inverter("polarity")
    return required


def functions(key):
    """Required active sections, independent of package packing and authoring calls."""
    n = int(key[1:4])
    a, b = key.endswith("-A"), key.endswith("-B")
    lanes = range(1, [6, 8, 5, 4, 6][n - 106] + 1)
    required = Counter()

    def add(code, *functions):
        required.update((code, f) for f in functions)

    amp, sw, nand, cell = "C2057327", "C2673384", "C132995", "Ecomp_Chip_SSI_2164_Red"
    add("C87360", "logic")
    gates = ["CLK", "RST"]
    if key in ("P106-A", "P109-B", "P110-A"):
        gates.append({106: "FREEZ", 109: "BYP", 110: "LOCK"}[n])
    for gate in gates:
        add("C2869777", f"sense/i{gate} plus conditioned tip, minus CREF, collector 5 V logic")
    if n in (106, 110):
        add("C91301", "buck")
        add("C264087", "ldo")
        add("C39843328", "processor")
        for i in lanes:
            add("C5645", f"wiper {i}")
        if n == 110 or b:
            add("C2869777", "VALID / lo / VREFIO", "VALID / VREFIO / hi")
    else:
        add("C11349", "wrap reset request")
        add(
            nand,
            "INV RST to /RST",
            "READY and /RST to INIT high during reset",
            "INV INIT to RUN",
            "INV WRAP to /WRAP",
            "RUN and /WRAP to counter reset",
            "INV DELAY to /TICK",
        )
        if n != 109:
            add(nand, "INV /TICK to TICK")
        for i in lanes:
            add("C11349", f"lane {i}")
            add(nand, f"Q{i - 1} and late {i} to /L{i}", f"INV /L{i} to L{i}")
    if n in (107, 108):
        add("C194571", "reference")
        add(amp, "hand/ref invert +REF to −REF, plus grounded")
    inputs = {
        106: [f"IN{i}" for i in lanes],
        107: ["IN"],
        108: ["A", "B"],
        109: ["IN"] + [f"R{i}" for i in lanes],
        110: [f"IN{i}" for i in lanes],
    }[n]
    outputs = {
        106: ["LAP", "BUS"] + [f"G{i}" for i in lanes] + ["RANK"] * b,
        107: ["DRY", "POS"] + [f"OUT{i}" for i in lanes] + ["WET"] * b,
        108: ["L", "R"] + ["DIFF"] * a,
        109: ["OUT", "HIT"] + [f"S{i}" for i in lanes] + ["TAIL"] * a,
        110: ["OUT", "NEXT"],
    }[n]
    for port in inputs:
        add(amp, f"sense/i{port} sense follower, local feedback")
    for port in outputs:
        mode = (
            "CV, split feedback at tip and driver"
            if port in ("BUS", "POS", "RANK")
            else "audio, unity feedback before limit"
        )
        add(amp, f"out/o{port} plus {mode}")
    if n == 106:
        for i in lanes:
            add(sw, f"isolated IN{i} / SEL{i} / BUS node")
        if b:
            add("C1880990", "captured height")
            add(amp, "DA on plus, gain two to accent")
            add(sw, "accent / VALID / RANK driver input")
    if n == 107:
        add(amp, "DRY plus and minus balanced nine-arm difference → DRY")
        for i in lanes:
            add(amp, f"raw{i} follower → tap{i}")
            add(
                sw,
                f"LV{i} / L{i} / raw{i}",
                f"clear{i} / DUMP{i} / ground",
                f"P{i - 1} / L{i} / position, P0 grounded",
            )
            add(nand, f"/L{i} and release{i} to /DUMP{i}", f"INV /DUMP{i} to DUMP{i}")
            if a:
                add(nand, f"/L{i} and HOLD to SAMPLE{i}")
                add(sw, f"acquisition {i} / SAMPLE{i} / memory {i}")
        if a:
            add(nand, "mode and RUN to TRACKALL", "INV TRACKALL to HOLD")
        if b:
            add(amp, "SUM at minus, plus ground → negativeWet", "restore minus, plus ground → WET")
    if n == 108:
        add(
            amp,
            "center follower → HALF, isolated from five inputs",
            "selected weight follower → target",
            "complement minus, plus HALF → D",
        )
        for i in lanes:
            add(amp, f"PAN{i} follower → X{i}", f"plus HALF, mirror minus {i} → M{i} = 5 − X{i}")
            add(sw, f"select {i} / L{i} / selected weight")
        for path, letter, side in [("stay", "L", "left"), ("swap", "R", "right")]:
            add(
                amp,
                f"{path} inverting servo node, plus ground → drive",
                f"{side} current at minus, plus ground → neg{letter}",
                f"phase{letter} minus, plus ground → {letter}",
            )
            add(cell, "−REF/VC/servo node", f"A/VC/{side} current", f"B/VC/{side} current")
        if a:
            add(amp, "difference minus, plus balanced L → DIFF")
        if b:
            add(amp, "glide node follower → W")
    if n == 109:
        add(
            nand,
            "INV /TICK to RAWTICK",
            "INV CLK to /CLK",
            "/CLK and /TICK to NOTLOW",
            "INV NOTLOW to LOW",
            "LOW and RUN to /SET",
            "/SET and /ARMED to ARMED",
            "RUN and ARMED to /ARMED",
            "ARMED and RAWTICK to /STEP",
            "INV /STEP to TICK",
        )
        add("C133954", "A ground, B TICK, clear ARMED, Q HIT")
        for i in lanes:
            add(sw, f"IN / L{i} / send {i}", f"protected SEND{i} wiper / L{i} / BLEND")
            if a:
                add(sw, f"tail resistor {i} / /L{i} / tail sum")
        if a:
            add(
                amp,
                "tail sum minus, plus ground → negative tail",
                "tailRestore minus, plus ground → TAIL",
            )
        if b:
            add(
                nand,
                "INV BYP to /BYP",
                "BYP and delayed dry to /dryOn",
                "INV /dryOn to dryOn",
                "/BYP and delayed wet to /wetOn",
                "INV /wetOn to wetOn",
            )
            add(sw, "IN / dryOn / FINAL", "BLEND / wetOn / FINAL")
    if n == 110:
        for k in "XY":
            add("C1880990", f"gain {k}")
            for i in lanes:
                add(sw, f"isolated IN{i} / {k}{i} / {k}")
            add(sw, f"buffered {k} / VALID / safe{k}")
            add(
                amp,
                f"{k} follower → buffered {k}",
                f"{k} bias plus and ratio minus → VC{k} (3V2 − 1.5 × DAC)",
                f"I{k} at minus, plus ground → neg{k}",
            )
            add(cell, f"safe{k}/VC{k}/I{k}")
            if b:
                add(sw, f"neg{k} / take{k} / incoming")
        add(amp, "sum minus at minus, plus ground → OUT")
        if b:
            add(amp, "polarity minus, plus ground → PAIR")
    return required


def balance(key):
    """Node pairs matter as well as nominal value for each difference path."""
    if key.startswith("P107-"):
        return {
            "dryIn": "IN to DRY plus",
            "dryMatch": "DRY plus to ground",
            "dryFb": "DRY to DRY minus",
            "dryCf": "DRY to DRY minus",
            **{f"mix{i}": f"tap{i} to DRY minus" for i in range(1, 9)},
            **{f"match{i}": "DRY plus to ground" for i in range(1, 9)},
        }
    if key == "P108-A":
        return {
            "diffL": "L to balanced L",
            "diffG": "ground to balanced L",
            "diffMatch": "balanced L to ground parallel to diffG",
            "differenceIn": "R to difference minus",
            "differenceFb": "DIFF to difference minus",
            "differenceCf": "DIFF to difference minus",
        }
    return {}


def verify(row):
    key = row["key"]
    n = int(key[1:4])
    p = row["population"]
    codes = {ref: l["order_code"] for l in p["lines"] for ref in l["instances"]}
    needs = {x["id"]: x for x in p["needs"]}
    signals = [e["signal"] for e in row["diagram"]["edges"]]
    controls = {x["id"]: x for x in row["controls"]}
    required = requirements(key)
    for ref, code in required.items():
        require(ref in needs and codes.get(ref) == code, key + " requires " + ref + " " + code)
    for ref, code in required.items():
        if code == "C17590043":
            i = ref[-1]
            require(
                controls[ref]["lamp"] == f"Lit while lane {i} owns the beat, independent of level"
                and f"L isolated, B via lamp resistor to step {i}, E ground" in needs[ref]["terminals"]
                and f"step {i} logic to B" in needs[ref + "LED"]["terminals"]
                and "L" + i in signals,
                key + " wrong lamp " + ref,
            )
    if n == 110 or key == "P106-B":
        bus = [e["link"] for e in row["diagram"]["edges"] if e["signal"] == "SDA"]
        require(
            len(bus) == 2
            and len(set(bus)) == 1
            and bus[0]
            and set("SCL ARM VALID DACheck DBCheck VREFIOCheck".split()) <= set(signals),
            key + " incomplete permission/readback",
        )
    for ref, terminals in balance(key).items():
        require(
            needs[ref]["block"] == "route"
            and needs[ref]["terminals"].partition(" · screened at ")[0] == terminals,
            key + " misconnected " + ref,
        )
    jobs = Counter((codes[c["instance"]], x["function"]) for c in p["channels"] for x in c["used"])
    expected_jobs = functions(key)
    if jobs != expected_jobs:
        raise ValueError(
            f"{key} channel mismatch, missing {expected_jobs - jobs}, unexpected {jobs - expected_jobs}"
        )
    quantities = Counter()
    for line in p["lines"]:
        quantities[line["mpn"]] += len(line["instances"])
    negative = (
        6 * quantities["OPA4197IPWR"]
        + 8 * quantities["SSI2164S-TU"]
        + 0.025 * quantities["TMUX6112PWR"]
        + [3, 8, 5, 8, 4][n - 106]
    )
    positive = negative + [44, 18, 21, 16, 44][n - 106] + quantities["LM393BIPWR"]
    short = 12 / 1.485
    expected = {
        "Positive rail screen": positive,
        "Negative rail magnitude": negative,
        "Hot positive margin": 96 - positive,
        "Grounded output current": short,
        "Hot positive margin with one short": 96 - positive - short,
        "Hot negative margin with one short": 96 - negative - short,
    }
    measured = {c["subject"]: c["result"] for c in row["calculations"] if c["units"] == "mA"}
    for label, v in expected.items():
        require(measured.get(label) == round(v, 3) and v > 0, key + " invalid " + label)
