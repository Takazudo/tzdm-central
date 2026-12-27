"""Independent population requirements and numerical design examples. No hardware execution."""

import csv, copy, json, math
from collections import Counter
from itertools import product
from parts import HERE, api, catalog, check_circuit

if not __debug__:
    raise SystemExit("Run with assertions enabled")
# Rows in Core, A, B order. Required sections, including local functions outside recipe pools.
# Amplifiers, comparators, one-shots, Schmitt NANDs, memory, reset switches, cells, fitted items.
REQUIRED = {
    21: [(8, 3, 0, 0, 0, 0, 0, 151), (10, 3, 0, 0, 0, 0, 0, 159), (10, 3, 0, 0, 0, 0, 0, 160)],
    22: [(8, 6, 4, 27, 3, 2, 0, 132), (8, 6, 4, 32, 4, 2, 0, 140), (13, 6, 4, 27, 3, 2, 1, 156)],
    23: [(10, 3, 0, 0, 0, 0, 0, 165), (15, 3, 0, 0, 0, 0, 0, 192), (11, 3, 0, 0, 0, 0, 0, 173)],
    24: [(8, 3, 0, 0, 0, 0, 0, 164), (8, 4, 0, 0, 0, 0, 0, 179), (11, 3, 0, 0, 0, 0, 0, 179)],
    25: [(11, 8, 1, 29, 1, 2, 0, 154), (11, 9, 1, 32, 1, 2, 0, 174), (11, 9, 1, 31, 5, 2, 0, 166)],
}
CODES = [
    "C2057327",
    "C2869777",
    "C133954",
    "C132995",
    "C6761",
    "C2673384",
    "Ecomp_Chip_SSI_2164_Red",
]


def verify(r, spec):
    key = r["key"]
    check_circuit(r, spec)
    n = int(key[1:4])
    v = ["Core", "A", "B"].index(key.split("-")[1])
    p = r["population"]
    needs = {j["id"]: j for j in p["needs"]}
    devices = {j: l["order_code"] for l in p["lines"] for j in l["instances"]}
    assert len(needs) == len(devices) == p["fitted"]
    front = {c["id"]: c for c in r["controls"]}
    assert {k: c["role"] for k, c in front.items()} == {
        k: dict(i="input", o="output", t="two-state toggle", k="continuous", s="unipolar fader")[
            k[0]
        ]
        for k in spec["controls"]
    }
    used = Counter()
    bypass = []
    for c in p["channels"]:
        code = devices[c["instance"]]
        used[code] += len(c["used"])
        bypass += c["bypass"]
        if code in CODES:
            assert len(c["bypass"]) == (2 if code in (CODES[0], CODES[5], CODES[6]) else 1)
            assert c["capacity"] == [4, 2, 2, 4, 2, 4, 4][CODES.index(code)]
        assert all(needs[uid]["kind"] == "passive" for uid in c["bypass"])
    assert len(set(bypass)) == len(bypass)
    assert tuple(used[k] for k in CODES) + (p["fitted"],) == REQUIRED[n][v], key
    cpu = n in (21, 23, 24)
    assert used["C39843328"] == int(cpu)
    assert used["C194571"] == used["C87360"] == 1
    assert len(p["links"]) == (math.ceil((len(front) + 2 + int(n != 21)) / 2) if cpu else 1)
    assert len([x for x in needs.values() if x["kind"] == "mate"]) == 2 * len(p["links"])
    assert all(x["signals"][-1] == "GND" for x in p["links"])
    for cid, c in front.items():
        x = cid[1:]
        assert c["label"] == x
        if cid[0] == "i" and x != "PASS":
            assert all(cid + "." + j in needs for j in ["series", "load", "hyst", "clamp", "pull"])
            if cpu:
                assert all(x + j in needs for j in ["top", "mid", "foot", "Clamp"])
        if cid[0] == "s":
            assert cid + ".sense" in needs and cid + ".reverse" in needs
            if not cpu:
                for tag in ("Set", "Floor", "Ceiling", "Time0", "Feed", "Dump", "DoneBias"):
                    assert x + tag in needs
                assert sum(uid.startswith(x + "Time") for uid in needs) == (
                    1 if x == "EXPIRE" else 3
                )
        if cid[0] in "sk" and cpu:
            assert all(x + tag in needs for tag in ["Guard", "Scale", "Foot", "Hold"])
        if cid[0] == "o":
            assert devices[cid + ".limit"] == "C4049550"
            if cpu:
                assert x + "Idle" in needs
            if x in ("STEP", "E1", "E2"):
                assert all(x + tag in needs for tag in ["FirstR", "FirstC", "SecondR", "SecondC"])
    if n == 22 and v == 2:
        for tag in (
            "cellR",
            "cellC",
            "cellZ",
            "slewC",
            "restoreR",
            "restoreC",
            "transimpedanceR",
            "transimpedanceC",
            "invertR",
        ):
            assert tag in needs
    if n == 25:
        assert all(devices["weight" + str(k)] == "C861458" for k in range(1, 5))
        if v == 1:
            assert sum(k.startswith(("limit", "actual")) for k in needs) == 10
    if n in (22, 25):
        logic(r, n, v)
    budget = {c["subject"]: c["result"] for c in r["calculations"]}
    assert 0 < budget["Positive rail"] < 96 and 0 < budget["Negative rail magnitude"] < 96
    assert math.isclose(budget["Positive rail"] + budget["Remaining positive budget"], 96)
    assert all(
        l["assembly"] == "unresolved" and any(g["field"] == "assembly" for g in l["gaps"])
        for l in p["lines"]
    )


def logic(row, n, v):
    """Check the populated Schmitt functions at stable states, excluding propagation races."""
    functions = {}
    for chip in row["population"]["channels"]:
        if not chip["instance"].startswith("decision_nand"):
            continue
        for slot in chip["used"]:
            dest, expr = slot["function"].split(" = NAND(")
            assert dest not in functions
            functions[dest] = expr.removesuffix(")").split(", ")

    def truth(**levels):
        def read(k):
            if k not in levels:
                a, b = functions[k]
                levels[k] = not (read(a) and read(b))
            return levels[k]

        return read

    if n == 22:
        for cancel, expired, ack, second, twice, ask, arm, playing in product(
            [False, True], repeat=8
        ):
            g = truth(
                warm=True,
                CANCEL=cancel,
                EXPIREDone=expired,
                afterCount=ack,
                take=ack,
                first=not second,
                TWICE=twice,
                ASKEdge=ask,
                ARMEdge=arm,
                playIdle=not playing,
                PEND=True,
                empty=False,
                LENGTHDone=False,
            )
            assert g("pendingClearN") == (
                not cancel and not expired and (not ack or (v == 1 and second))
            )
            assert g("eligible") == (not playing)
            assert g("request") == (ask or arm)
            assert g("playClearN") == (not cancel)
            if v == 1:
                assert g("more") == (twice and not second)
                assert g("dumpExpire") == second
    else:
        for warm, enough, excess, exact, dwelled, hung, group in product([False, True], repeat=7):
            g = truth(
                warm=warm,
                enough=enough,
                belowNext=not excess,
                EXACT=exact,
                DWELLDone=dwelled,
                HANGDone=hung,
                GROUP=group,
            )
            qualifies = enough and not (v == 1 and exact and excess)
            assert g("dumpDwell") == (not warm or not qualifies)
            assert g("maintain") == (warm and not hung)
            assert g("setN") == (not (warm and qualifies and dwelled and not hung))
            assert g("setN") or g("maintain")
        for channel in range(1, 5):
            for mask, held, live in product([False, True], repeat=3):
                k = str(channel)
                g = truth(**{"USE" + k: mask, "G" + k: live, "held" + k: held})
                assert g("vote" + k) == (mask and (held if v == 2 else live))


def examples():
    # Remove only the oldest eligible match, in both input orders.
    for lane in ("A", "B"):
        hits = [(lane, 0), (lane, 10)]
        eligible = [h for h in hits if 0 <= 15 - h[1] <= 20]
        hits.remove(min(eligible, key=lambda h: h[1]))
        assert [(s, t + 20) for s, t in hits] == [(lane, 30)]
        a, b = (0, 15) if lane == "A" else (15, 0)
        assert ("LEAD" if b > a else "LAG") == {"A": "LEAD", "B": "LAG"}[lane]
    assert 5 < 12 <= 25 and 1 + 100 // 8 <= 16
    # Duplicate requests cannot move an existing expiry. A cancel precedes the third beat.
    for twice in (False, True):
        beats = [200, 400, 800]
        events = []
        for asks, cancel in [([0, 100], None), ([600], 650), ([900], None)]:
            start = min(asks)
            first = next((beat for beat in beats if start < beat < start + 500), None)
            if cancel and cancel < (first or start + 500):
                continue
            if first is None:
                events.append(("late", start + 500))
                continue
            events.append(("play", first))
            if twice:
                events.append(("play", beats[beats.index(first) + 1]))
        assert events == [("play", 200)] + ([("play", 400)] if twice else []) + [("late", 1400)]
    vc = 3 * math.exp(-10 / 1.2)
    assert vc / 0.033 - 20 * math.log10(100 / 101.5) < 1 and (3 - vc) / 0.033 > 55
    # The last change inside a break supersedes its predecessor. A lock rejects both.
    strikes = [(100, "B"), (110, "A")]
    assert max(h for h in strikes if h[0] < 100 + 20) == (110, "A")
    assert all(t < 500 for t, _ in strikes)
    assert abs(3.2 * round(255 * (1 - 50 / 100)) / 256 - 1.6) < 0.01
    # Enumerate all three-symbol keys and attempted words, with and without accent.
    words = list(product("AB", repeat=3))
    for key in words:
        for hard, acc in product((False, True), repeat=2):
            passed = [
                word
                for word in words
                if all(x == y for x, y in zip(key, word)) and (acc or not hard)
            ]
            assert passed == ([key] if acc or not hard else [])
    assert 250 < 300 < 400 and [round(3.2 * k / 256, 6) for k in [64, 128, 192]] == [0.8, 1.6, 2.4]
    # Vote windows for every input mask, four marked regions, latched and live decisions.
    vectors = list(product((0, 1), repeat=4))
    for bits, mask in product(vectors, repeat=2):
        votes = sum(a * b for a, b in zip(bits, mask))
        count = 5 * votes / 4
        for need, x in enumerate([0.10, 0.35, 0.65, 0.90], 1):
            q = 5 * (x + 0.1) / 1.2
            assert (count > q) == (votes >= need)
            assert (count > q and 4 * count / 5 < (4 * q + 5) / 5) == (votes == need)
            assert abs(count - q) > 0.1 and abs(4 * count / 5 - (4 * q + 5) / 5) > 0.1
    assert 90 < 100 and 90 + 20 + 100 == 210 and 300 + 50 == 350
    for rc, ms in [(1000, 500), (300, 50), (300, 100)]:
        x = 1.6 * (1 - math.exp(-ms / rc)) - 0.1
        assert 0 < x < 1 and math.isclose(-rc * math.log(1 - (x + 0.1) / 1.6), ms)
    assert math.exp(-0.008 / ((499 * 1.01 + 250) * 1.1e-6)) < 0.0001
    assert 24**2 / 1485 < 0.4
    for supply, top, foot, pull in product(
        [4.75, 5.25], [19.8, 20.2], [29.7, 30.3], [4.653, 4.747]
    ):
        assert 2.57 < supply * foot / (top + foot + pull) < 2.92


def main():
    specs = catalog()[1]
    rows = json.loads((HERE / "records.json").read_text())
    plans = json.loads((HERE / "recipes.json").read_text())
    assert len(rows) == len(plans) == 15
    with (HERE / "interfaces.csv").open() as f:
        front = list(csv.DictReader(f))
    assert Counter((x["version"], x["source"]) for x in front) == Counter(
        (k, c) for k, v in specs.items() if v["circuit_group"] == "C05" for c in v["controls"]
    )
    for r in rows:
        verify(r, specs[r["key"]])
        api["reconcile"](r, plans[r["key"]])
    for typ in ("missing", "duplicate", "wrong role", "mate", "channel", "unallocated"):
        r = copy.deepcopy(rows[0])
        p = r["population"]
        if typ == "missing":
            p["needs"].pop()
        if typ == "duplicate":
            p["needs"].append(p["needs"][0])
        if typ == "wrong role":
            r["controls"][0]["role"] = "output"
        if typ == "mate":
            p["links"].pop()
        if typ == "channel":
            p["channels"][0]["capacity"] += 1
        if typ == "unallocated":
            p["lines"].pop()
        try:
            verify(r, specs[r["key"]])
        except (AssertionError, ValueError, KeyError):
            continue
        raise AssertionError(typ + " accepted")
    examples()
    print(
        "PASS 15 populations, six corruptions rejected, event and tolerance examples,",
        len(front),
        "controls. Hardware NOT RUN.",
    )


if __name__ == "__main__":
    main()
