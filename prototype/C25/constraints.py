"""Solve the Shoreline summer and screen Bookends from expanded terminal assignments."""

import math
from itertools import product


def ledger(row):
    population = row["population"]
    pins = {x["id"]: x["terminals"].split(" · ")[0] for x in population["needs"]}
    lines = {i: x for x in population["lines"] for i in x["instances"]}
    jobs = [s["function"] for x in population["channels"] for s in x["used"]]
    return pins, lines, jobs


def shoreline(row):
    pins, lines, jobs = ledger(row)
    assert "DEPTH / DEPTHM / DEPTHP" in jobs and "above / tie / decision" in jobs
    assert "RUN / above / SAMPLE / 5V / HIGH / /HIGH" in jobs

    # Use the actual sources of each arm, including repeat connections. All weights
    # are equal nominal. The virtual short equates the two conductance averages.
    def inputs(node):
        arms = [k for k, wire in pins.items() if wire.endswith(" to " + node)]
        assert len(arms) == 3
        for k in arms:
            assert lines[k]["mpn"] == "RT0603BRD0751KL"
        return [pins[k].split(" to ")[0] for k in arms]

    plus, minus = inputs("DEPTHP"), inputs("DEPTHM")
    pos, neg = inputs("decision"), inputs("tie")
    assert minus.count("DEPTH") == 1
    for j in range(4):
        assert pins[f"favor{j}"] == f"tie to ground, series {j+1} of 4"
        assert lines[f"favor{j}"]["mpn"] == "RC0603FR-071ML"

    def solve(cv, tide, sea, g=(1,) * 6):
        v = {"CV": cv, "TIDE": tide, "SEA": sea, "ground": 0, "+REF": 5}
        vp = sum(v[k] * w for k, w in zip(plus, g[:3])) / sum(g[:3])
        feedback = g[3 + minus.index("DEPTH")]
        v["DEPTH"] = sum((vp - v[k]) * w for k, w in zip(minus, g[3:]) if k != "DEPTH") / feedback + vp
        decision = sum(v[k] for k in pos) / 3
        tie = sum(v[k] for k in neg) / (3 + 51 / 4000)
        assert 0 <= decision <= 10.8 - 2
        return v["DEPTH"], decision >= tie

    assert all(
        math.isclose(solve(*arg)[0], want)
        for arg, want in [((1, 0, 0), 1), ((0, 1, 0), -1), ((0, 0, 1), -1), ((2, 3, 0.5), -1.5)]
    )
    seq = [1, 4, 2, 5, 3]
    assert [solve(cv, 3, 0)[1] for cv in seq] == [False, True, False, True, True]
    for cv, tide, sea in product((0, 5), (0, 5), (-2.5, 2.5)):
        for resistors in product((0.999, 1.001), repeat=6):
            value, _ = solve(cv, tide, sea, [1 / r for r in resistors])
            assert abs(value - (cv - tide - sea)) < 0.019
            assert 10.8 - abs(value) * (1 + 1515 / 100000) > 3.16
    if row["key"].endswith("A"):
        assert lines["oDEPTH.limit"]["mpn"] == "RC1206FR-7W1K5L"

    # Follow the registered sign through the populated Schmitt NAND equations.
    rest = row["key"].endswith("B")
    if rest:
        assert "RUN / /MASK / SAMPLE / 5V / ALLOW / open" in jobs
        for i in range(1, 6):
            assert pins[f"tREST{i}"] == f"2 to REST{i} anode, 1 L{i} when up, 3 ground down"
            assert pins[f"REST{i}OR"] == f"REST{i} anode to MASK cathode"
    assert "CV / CV / rawCV" in jobs
    assert all(f"CVS{i} / L{i} / rawCV" in jobs for i in range(1, 6))
    gates = {}
    for job in jobs:
        if " → " in job:
            expr, name = job.split(" → ")
            gates[name] = expr.removeprefix("INV ").split(", ")

    def hit(sign, mask, window):
        state = {"MASK": mask, "HIGH": sign, "/HIGH": not sign, "WINDOW": window}

        def read(signal):
            if signal in state:
                return state[signal]
            return not all(read(x) for x in gates[signal])

        if rest:
            state["ALLOW"] = read("/MASK")
        return read("HIGHtip"), read("LOWtip")

    for high, muted, window in product((False, True), repeat=3):
        live = window and not (muted and rest)
        assert hit(high, muted, window) == (live and high, live and not high)
    if rest:
        assert [hit(solve(cv, 3, 0)[1], i in (3, 5), True) for i, cv in enumerate(seq, 1)] == [
            (False, True),
            (True, False),
            (False, False),
            (True, False),
            (False, False),
        ]
    for t in range(501):
        for cv in seq:
            value, sign = solve(cv, t / 100, 0)
            assert math.isclose(value, cv - t / 100, abs_tol=1e-12)
            if abs(value) > 0.08:
                assert sign == (value >= 0)


def bookends(row):
    pins, lines, _ = ledger(row)
    assert lines["logicLoad"]["mpn"] == "RC0603FR-074K7L"
    assert lines["logicLoad"]["board_role"] == "Rear" and pins["logicLoad"] == "+5 V to ground"
    assert pins["trip.top"] == "+5 V to CREF" and pins["trip.foot"] == "CREF to ground"
    assert lines["trip.top"]["mpn"] == "RC0603FR-0720KL"
    assert lines["trip.foot"]["mpn"] == "RC0603FR-0710KL"
    assert lines["supply.filter"]["mpn"] == "RC0603FR-07100RL"
    assert lines["supply.ic"]["mpn"] == "UA78L05ACDR"
    supply = next(x for x in row["population"]["channels"] if x["instance"] == "supply.ic")
    assert supply["bypass"] == ["supply.ic.input", "supply.ic.output"]
    for pin, mpn in [("input", "CL10A105KB8NNNC"), ("output", "CL31A106KBHNNNE")]:
        assert lines["supply.ic." + pin]["mpn"] == mpn
        assert pins["supply.ic." + pin] == f"supply.ic {pin} to return"
    pulls = [k for k in pins if pins[k] == "+5 V to collector"]
    count = len(pulls)
    assert count == 2 + row["key"].endswith("B")
    assert all(lines[k]["mpn"] == "RC0603FR-074K7L" for k in pulls)
    old_high = 5 / 30 + count * 5 / 54.7
    assert old_high < 1
    envelope = 13.8 if count == 3 else 12.7
    floor = 4.75 / 1.02 * (1 / 4.7 + 1 / 30) - 0.005
    ceiling = 5.25 / 0.98 * ((1 + count) / 4.7 + 1 / 30)
    assert 1 < floor < ceiling < 40 and ceiling + 9 < envelope
    # With each open collector either sinking or feeding its 50k input divider.
    for state in product((0, 1), repeat=count):
        for rail, ratio in product((4.75, 5.25), (0.98, 1.02)):
            current = rail / ratio * (1 / 4.7 + 1 / 30 + sum(1 / (4.7 + 50 * i) for i in state))
            assert floor < current <= ceiling + 1e-10
    values = {x["subject"]: x["result"] for x in row["calculations"]}
    assert values["Output load floor"] == round(floor, 3)
    assert values["Output load ceiling"] == round(ceiling, 4)
    assert values["Minimum regulator input"] == round(10.8 - 0.102 * envelope, 4) > 8
    assert values["Regulator rise ceiling"] == round(0.115 * 12 * envelope, 3) < 20
    assert 102 * (envelope / 1000) ** 2 < 0.08 and 5.25**2 / 4606 < 0.08
    plus = 30 + 0.2 + (1 if count == 2 else 2) + envelope + 4.688 + 4 + 33
    assert values["Positive rail"] == round(plus, 3)
    assert values["Hot margin"] == round(96 - plus - 12 / 1.485, 3) > 0
