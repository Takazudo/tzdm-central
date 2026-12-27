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
    jobs = Counter(x["function"] for chip in p["channels"] for x in chip["used"])
    expected_jobs = []
    if n == 110 or key == "P106-B":
        expected_jobs.extend(["VALID / lo / VREFIO", "VALID / VREFIO / hi"])
        if n == 110:
            expected_jobs.extend(f"buffered {k} / VALID / safe{k}" for k in "XY")
        else:
            expected_jobs.append("accent / VALID / RANK driver input")
    if n == 107:
        for i in range(1, 9):
            expected_jobs.extend(
                [
                    f"/L{i} and release{i} to /DUMP{i}",
                    f"INV /DUMP{i} to DUMP{i}",
                    f"clear{i} / DUMP{i} / ground",
                ]
            )
            if key == "P107-A":
                expected_jobs.append(f"/L{i} and HOLD to SAMPLE{i}")
    if n == 109:
        expected_jobs.extend(
            [
                "INV /TICK to RAWTICK",
                "INV CLK to /CLK",
                "/CLK and /TICK to NOTLOW",
                "INV NOTLOW to LOW",
                "LOW and RUN to /SET",
                "/SET and /ARMED to ARMED",
                "RUN and ARMED to /ARMED",
                "ARMED and RAWTICK to /STEP",
                "INV /STEP to TICK",
                "A ground, B TICK, clear ARMED, Q HIT",
            ]
        )
    if key == "P108-A":
        expected_jobs.append("difference minus, plus balanced L → DIFF")
    for job in expected_jobs:
        require(jobs[job] == 1, key + " missing or repeated channel " + job)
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
