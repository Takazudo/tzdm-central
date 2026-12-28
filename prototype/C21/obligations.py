"""Independent circuit dimensions, physical obligations and interface checks."""

from collections import Counter
from prototype.shared.contract import require


def verify(row):
    n = int(row["key"][1:4])
    a, b = row["key"].endswith("-A"), row["key"].endswith("-B")
    pop = row["population"]
    ids = {i: l["order_code"] for l in pop["lines"] for i in l["instances"]}
    need = {i["id"]: i for i in pop["needs"]}
    used = Counter()
    for ic in pop["channels"]:
        used[ids[ic["instance"]]] += len(ic["used"])
        for cap in ic["bypass"]:
            require(need[cap]["kind"] == "passive", "missing bypass")
    lanes, signals, gates, events, products, switches, ops = {
        101: (5, 0, 8, 1 + a, 0, 6 + a, 0),
        102: (6, 7, 2, 1, 1 + a, 15 + 2 * a, 3 + a),
        103: (5, 6, 2, 1, 1 + b, 12 + a, 2 + a),
        104: (4, 0, 6 + b, 2, 0, 3 + a, 1 + a),
        105: (6, 7, 2, 0, 1, 13, 3 + b),
    }[n]
    outputs = {101: 2 + a, 102: 2 + a, 103: 2 + b, 104: 3 + a, 105: 2 + b}[n]
    wanted = {
        "C2673384": switches,
        "C650392": products,
        "C2869777": gates + 5 * (n in (101, 103)) + 2 * (n >= 104),
        "C2057327": 1 + signals + outputs + ops,
        "C1880990": int(n >= 104) + int(n == 104 and a),
        "C39843328": 1,
    }
    for code, count in wanted.items():
        require(used[code] == count, f"{code} expected {count} occupied, got {used[code]}")
    counts = Counter(ids.values())
    for code, count in {
        "C17590043": lanes,
        "C56407603": signals + gates + outputs,
        "C4049550": outputs + 2 * (n >= 104),
        "C2673384": (switches + 3) // 4,
        "C541850": len(pop["links"]),
        "C41417360": len(pop["links"]) + 1,
        "C151161": 2,
        "C7501626": 1,
        "C47546": 2 * gates + (n == 105),
    }.items():
        require(counts[code] == count, f"{code} expected {count} pieces, got {counts[code]}")
    amps = [
        slot["function"]
        for pkg in pop["channels"]
        if ids[pkg["instance"]] == "C2057327"
        for slot in pkg["used"]
    ]
    calc = {c["subject"]: c for c in row["calculations"]}
    require(len(calc) == len(row["calculations"]), "duplicate calculation")
    require("Loaded full scale" not in calc, "unbound output calculation")
    budgets = {k for k in calc if k.endswith((" split driver", " loaded tip"))}

    topology = next(block for block in row["diagram"]["blocks"] if block["id"] == "out")["topology"]
    roles = []

    def terminal(name):
        return need[name]["terminals"].split(" · screened", 1)[0]

    for c in row["controls"]:
        tag = c["id"]
        require(
            ids[c["instance"]]
            == dict(i="C56407603", o="C56407603", s="C17590043", t="C908280", k="C5830005")[tag[0]],
            tag,
        )
        if tag.startswith("s"):
            require(
                ids[tag + "LED"] == "C106235" and ids["lampDown" + tag[-1]] == "C14675",
                "lamp circuit",
            )
        if tag.startswith(("iWAIT", "iLAND")):
            require(
                ids[tag[1:] + "Pilot"] == "C105578" and ids[tag[1:] + "Pull"] == "C98220",
                "presence bias",
            )
        if tag.startswith("o"):
            require(
                ids[tag + ".limit"] == "C4049550" and terminal(tag + ".limit") == "driver to tip",
                "output protection",
            )
            name = tag[1:]
            split = name in ("CV", "WHO", "FREE", "OPEN")
            roles.append(name + (" split feedback" if split else " local unity"))
            feedback = (
                "CV, split feedback at tip and driver"
                if split
                else "audio, unity feedback before limit"
            )
            require(amps.count("out/" + tag + " plus " + feedback) == 1, "wrong output stage " + name)
            key = name + (" split driver" if split else " loaded tip")
            require(key in budgets, "missing driver budget " + name)
            budgets.remove(key)
            if split:
                require(
                    ids[tag + ".sense"] == "C122538" and terminal(tag + ".sense") == "tip to minus",
                    "remote feedback",
                )
                require(
                    ids[tag + ".fast"] == "C163508" and terminal(tag + ".fast") == "driver to minus",
                    "fast feedback",
                )
                target = 4 if name == "WHO" else 5
                expected = target + target / 100000 * 1500
                formula = f"{target} × (1 + 1.5/100)"
            else:
                require(
                    all(tag + end not in ids for end in (".sense", ".fast")),
                    "unexpected remote feedback",
                )
                if name in ("HIT", "SKIP", "FIX", "PARK", "LAP"):
                    require(
                        terminal(name + "Zero") == name + " driver input to ground", "event return"
                    )
                    expected = 5 / (1 + 210 / 100000) / (1 + 1500 / 100000)
                    formula = "5 × 100000/100210 × 100/101.5"
                else:
                    require(c["range"] == "±4 V peak", "audio range")
                    expected = 4 / (1 + 1500 / 100000)
                    formula = "4 × 100/101.5"
            units = "V peak" if name in ("OUT", "REST", "TAKE") else "V"
            require(
                abs(calc[key]["result"] - expected) < 1e-9
                and calc[key]["units"] == units
                and calc[key]["formula"] == formula,
                "load budget " + name,
            )
    require(topology == ", ".join(roles + ["1.5 kΩ per jack"]), "driver diagram")
    require(not budgets, "extra driver budget")
    if n == 101:
        require(
            "Queue whole arrivals" in row["behavior"]["timing"]
            and "four winning words" in row["behavior"]["timing"]
            and "Finish accepted notes" in row["behavior"]["failure"]
            and "Cancel pending starts" in row["behavior"]["reset"]
            and "One 2 ms pulse per played arrival"
            in next(c["function"] for c in row["controls"] if c["id"] == "oHIT")
            and calc["Distinct HIT spacing"]["result"] == 3.2
            and calc["Maximum playback delay"]["result"] == 9.6
            and calc["Sustained playback"]["result"] == 312.5
            and calc["Guaranteed four-request span"]["result"] == 12.8,
            "Relay timing",
        )
    require(all("GND" in link["signals"] for link in pop["links"]), "return per mate")

    # Check the local signal networks independently of package and line totals.
    def expect(code, *names):
        for name in names:
            require(ids.get(name) == code, "missing or wrong " + name)

    expect("C99782", "preload")
    for i in range(1, lanes + 1):
        if n != 104:
            expect("C14675", f"SEL{i}Low")
            expect("C105578", "weightZero")
        if n == 102:
            expect("C106235", f"IN{i}Feed")
            expect("C14675", f"I{i}Low")
        elif n == 103:
            expect("C14675", f"LAND{i}Load", f"USELAND{i}Low", "USEWAVELow")
        elif n == 104:
            expect("C106235", f"yes{i}", f"F{i}Iso")
            expect("C163508", f"F{i}Sample")
        elif n == 105:
            expect("C106235", f"KEY{i}Feed")
    if n == 101 and b:
        expect("C85973", "LIMITSample")
        expect("C106235", "LIMITIso")
    if n == 102:
        expect("C14675", "FADELow", "PLAYLow")
        expect("C105578", "audioZero", "wetPark")
        expect("C98220", "wetR")
        expect("C85973", "wetC")
        if a:
            expect("C105578", "restPark")
            expect("C98220", "restR")
            expect("C85973", "restC")
    if n == 103:
        expect("C106235", "bridge")
        expect("C85973", "memory")
        expect("C105578", "sourceZero")
        if a:
            expect("C106235", "glideR")
            expect("C14663", "glideC")
            expect("C14675", "SHARPLow")
            require(
                terminal("glideR") == "glideDrive to GLIDE 1"
                and terminal("glideC") == "glideC to ground",
                "glide isolation",
            )
            require(
                amps.count("glideDrive follower of weighted, local feedback before glideR") == 1,
                "glide follower",
            )
            require(
                abs(calc["Glide follower peak"]["result"] - 5250 / 990) < 1e-8
                and abs(calc["Weighted feedback peak"]["result"] - 5250 / 6013.98) < 1e-8
                and abs(calc["Sharp time constant"]["result"] - 134.2) < 1e-8,
                "glide stress",
            )
            signal = 5.25 / 0.990 + 5.25 / 6.01398 + 5.25 / 1.485
            require(
                abs(calc["Signal allowance remaining"]["result"] + signal - 10.5) < 1e-8
                and calc["Signal allowance remaining"]["result"] > 0,
                "pulse allowance",
            )
            require(
                calc["Negative magnitude"]["result"] == 40.7
                and calc["Positive rail"]["result"] == 86.7,
                "glide rail load",
            )
    if n >= 104:
        expect("C4049550", "SDABias", "SCLBias")
        expect("C106235", "armLimit", "VREFIOProbe", "DAProbe", "DBProbe")
        expect("C163508", "VREFIOSample", "DASample", "DBSample")
        expect("C15849", "dacBulk", "dacRef")
        expect("C98220", "armLow", "loHead")
        expect("C105575", "hiHead")
        expect("C114065", "loFoot")
        expect("C14675", "hiFoot")
        for k in ["gain"] if n == 105 else ["pitch"] + ["index"] * a:
            expect("C861458", k + "Feed", k + "Leg")
            expect("C14675", k + "Idle")
    if n == 105:
        expect("C98220", "halve", "foot", "ramp")
        expect("C85973", "smooth")
        expect("C105578", "keyZero")
        expect("C47546", "guard")
        expect("C106235", "ENVIso", "DEPIso")
        expect("C163508", "ENVSample", "DEPSample")
        if b:
            for k, path in zip(
                ["in", "out", "zero", "fb"],
                ["IN to sum", "audible to sub", "ground to sum", "removed to sub"],
            ):
                expect("C861458", k + "Diff")
                require(need[k + "Diff"]["terminals"].split(" · screened", 1)[0] == path, "TAKE " + k)
    for source in {
        101: [],
        102: ["blend"] + ["other"] * a,
        103: ["weighted"] + ["moving"] * b,
        104: [],
        105: ["audible"],
    }[n]:
        expect("C705772", source + "Fb", source + "Base")
        base = "BED" if n == 102 else "ground"
        for k, node in [("Fb", source), ("Base", base)]:
            require(
                need[source + k]["terminals"].split(" · screened", 1)[0]
                == node + " to " + source + " midpoint",
                "product " + source,
            )
    for c in row["controls"]:
        tag = c["id"]
        if tag.startswith("i") and tag[1:].rstrip("0123456") in {
            "CLK",
            "RST",
            "NEXT",
            "ASK",
            "WAIT",
            "ALL",
        }:
            expect("C105575", tag + "Top", tag + "Low")
            expect("C98220", tag + "Foot")
            expect("C47546", tag + "Clamp")
        if tag in ("oHIT", "oLAP", "oFIX", "oSKIP", "oPARK"):
            expect("C14675", tag[1:] + "Low", tag[1:] + "Zero")
    for pkg in pop["channels"]:
        if ids[pkg["instance"]] in ("C2673384", "C2057327", "C650392"):
            require(len(pkg["bypass"]) == 2, "rail bypass count")
            expect("C14663", *pkg["bypass"])
    # A source bank and a weight bank need their own sections.
    jobs = [
        slot["function"]
        for ic in pop["channels"]
        if ids[ic["instance"]] == "C2673384"
        for slot in ic["used"]
    ]
    require(len(set(jobs)) == switches, "duplicate switch job")
    for c in row["controls"]:
        if c["id"] in ("oHIT", "oSKIP", "oFIX", "oPARK", "oLAP"):
            name = c["id"][1:]
            require(f"+REF / {name} / {name} driver input" in jobs, "event selector")
    if n == 103 and a:
        require("after glideR / SHARP / glideC" in jobs, "SHARP must leave glideR in series")
    for i in range(1, lanes + 1):
        if n != 104:
            track = {101: "V", 102: "MIX", 103: "AMT", 105: "DEP"}[n]
            require(f"{track}{i} wiper / SEL{i} / weight" in jobs, "wrong weight switch")
        if n == 105:
            require(f"KEY{i} follower / SEL{i} / key" in jobs, "mismatched key")
        if n == 102:
            require(f"IN{i} follower / I{i} / chosen" in jobs, "mismatched insert")
        if n == 103:
            require(f"LAND{i} follower / USELAND{i} / source" in jobs, "mismatched landing")
