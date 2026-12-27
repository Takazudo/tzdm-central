"""Independent checks of the published electrical roles and decision contracts."""

import math
from itertools import product
from parts import api, catalog, check_circuit
from build import Instrument, study, analysis, render


def margins():
    # kΩ, V, mA. Include leakage in both directions and hostile resistor corners.
    hi, lo = [], []
    for supply, top, foot, pull, pad, collector in product(
        (4.75, 5.25), (19.8, 20.2), (29.7, 30.3), (4.653, 4.747), (-0.003, 0.003), (-0.01, 0.01)
    ):
        hi.append(
            (supply - pull * collector) * foot / (top + pull + foot)
            - pad * foot * (top + pull) / (top + pull + foot)
        )
        lo.append((0.55 - top * pad) * foot / (top + foot))
    assert 2.515 <= min(hi) and max(hi) <= 2.972 and max(lo) <= 0.369
    reset_leg = 1 / (1 / 29.7 + 1 / 36)
    assert round(4.75 * reset_leg / (20.2 + 4.747 + reset_leg), 3) == 1.875
    assert 20 * 30 / (20 + 30) > 8.2
    return math.floor(1000 * (min(hi) - 2)) / 1000, math.floor(1000 * (0.8 - max(lo))) / 1000


def clock(row, n, needs, codes):
    calc = {c["subject"]: c["result"] for c in row["calculations"]}
    cycles = (32 if n == 21 else 0) * 60 + 1200 + 800 + 96 + 128 + 96 + 400
    latency = 20 + (4800 + cycles) / 48
    assert calc["Allocated cycles"] == cycles <= calc["Tick capacity"] == 4800
    assert calc["Conditional input to command"] == round(latency, 5) > 150
    assert "HOLD on the 150 µs" in row["behavior"]["timing"]
    assert (
        "A3/A4" in row["behavior"]["startup"] and "clear PDE and PUE" in row["behavior"]["startup"]
    )
    assert (calc["High margin"], calc["Low margin"]) == margins()
    for control in row["controls"]:
        if control["role"] != "input":
            continue
        c = control["id"]
        s = c[1:]
        for k, code, term in [
            (c + ".pull", "C99782", "+5 V to collector"),
            (s + "top", "C105575", s + " collector to " + s + " pad"),
            (s + "mid", "C105575", s + " pad to " + s + " knee"),
            (s + "foot", "C98220", s + " knee to GND"),
            (s + "Clamp", "C47546", "1 GND 2 3V2 3 " + s + " pad"),
        ]:
            assert codes[k] == code and needs[k].split(" · ")[0] == term, (c, k)


def verify_contract(row, sheet):
    key = row["key"]
    n = int(key[1:4])
    a = key.endswith("-A")
    b = key.endswith("-B")
    p = row["population"]
    needs = {x["id"]: x["terminals"] for x in p["needs"]}
    codes = {uid: l["order_code"] for l in p["lines"] for uid in l["instances"]}
    front = {x["id"]: x for x in row["controls"]}
    for cid, c in front.items():
        assert c["instance"] == (
            cid if cid == "kNEED" or (cid.startswith("t") and n in (22, 25)) else cid + ".panel"
        ), cid
    # The stable control ID must reach its assigned decision block, not just an equal-count jack.
    edges = {(e["source"], e["destination"], e["signal"]) for e in row["diagram"]["edges"]}
    core = "engine" if n in (21, 23, 24) else "decision"
    for cid, c in front.items():
        if cid in ("iPASS", "oSEND"):
            continue
        s = cid[1:]
        if cid[0] == "o":
            assert (core, "drive", s) in edges and c["block"] == "drive"
        else:
            source = "receive" if cid[0] == "i" else "hand"
            assert c["block"] == source and (source, core, s) in edges

    def switch(cid, up, down):
        assert front[cid]["states"] == [up, down] and codes[front[cid]["instance"]] == "C908280"

    def slots(code):
        return [
            s["function"]
            for package in p["channels"]
            if codes[package["instance"]] == code
            for s in package["used"]
        ]

    def state(condition):
        matches = [
            line.split(" | ")[1].removesuffix(" |")
            for line in sheet.splitlines()
            if line.startswith("| " + condition + " | ")
        ]
        assert len(matches) == 1, condition
        return matches[0]

    simultaneous = row["behavior"]["simultaneous"]
    criterion = row["experiment"]["criterion"]
    procedure = row["experiment"]["procedure"]
    assert criterion in sheet and procedure in sheet and simultaneous in sheet
    if n in (21, 23, 24):
        clock(row, n, needs, codes)
        engine = next(x for x in row["diagram"]["blocks"] if x["id"] == "engine")
        assert engine["behavior"] in sheet
        for cid, c in front.items():
            if cid[0] == "i":
                gpio = {"A": 0, "B": 1, "KILL": 2, "RESET": 2, "CLEAR": 2, "ACC": 3}[cid[1:]]
                assert (
                    f"| {gpio} | {cid[1:]} | A3/A4 only · Schmitt input, output disabled, no pulls after reset |"
                    in sheet
                )
        if n == 21:
            assert "earliest eligible strike wins" in engine["behavior"]
            assert "finally expire equality" in simultaneous
            assert "Scan all 16 slots per side" in state("Deadline without partner")
            # Interpret the published arbitration rule against two outstanding hits.
            order = state("Eligible opposite").split()[1]
            choose = {"oldest": min, "newest": max}[order]
            for lane in "AB":
                hits = [0, 10]
                winner = choose(t for t in hits if 0 <= 15 - t <= 20)
                hits.remove(winner)
                assert [(lane, t + 20) for t in hits] == [(lane, 30)]
            assert "pair old eligible opposites first" in simultaneous
            assert "Expire deadlines strictly before this tick" in simultaneous
            if b:
                assert "WINA or WINB" in state("Unmatched rise")
            if a:
                assert (
                    "LEAD for positive" in state("Eligible opposite")
                    and "Ties give MATCH alone" in simultaneous
                )
        if n == 23:
            switch("tAWINS", "A", "B")
            if b:
                switch("tLOCK", "HOLD", "FREE")
            policy = state("In gap")
            assert "Overwrite pending winner on a later strike without restarting GAP" in policy
            choose = {"last": max, "first": min}[policy.split("open only the ")[1].split()[0]]
            for arrivals in [[(100, "B"), (110, "A")], [(100, "B"), (120, "A")]]:
                deadline = arrivals[0][0] + 20
                inclusive = "An arrival at gap expiry replaces before opening." in simultaneous
                eligible = [
                    event
                    for event in arrivals
                    if event[0] < deadline or (inclusive and event[0] == deadline)
                ]
                assert (deadline, choose(eligible)[1]) == (120, "A")
        if n == 24:
            for j in "123":
                switch("tKEY" + j, "A", "B")
            if a:
                switch("tHARD", "ACC", "ANY")
            assert "Snapshot keys and LIMIT" in state("Idle") and "consumes the edge" in state(
                "Partial"
            )
            assert "one absolute deadline" in engine["behavior"]
            assert "Latest valid tick is LIMIT minus 100 µs" in row["behavior"]["timing"]
            # Equality at the deadline must consume the final symbol as a timeout.
            timeout_first = "Timeout wins at equality." in simultaneous
            assert [(t >= 3000 if timeout_first else t > 3000) for t in [2999, 3000, 3001]] == [
                False,
                True,
                True,
            ]
            assert "A at 1400 starts a fresh word" in criterion
            assert "MISS at 600 and 1300" in criterion
            # Evaluate the complete evidence trace, including activity after the third attempt.
            assert "A–B–A at 0,100,250 ms, A–A at 500,600 and A–B–A at 1000,1100,1400" in procedure
            hits = [
                (0, "A"),
                (100, "B"),
                (250, "A"),
                (500, "A"),
                (600, "A"),
                (1000, "A"),
                (1100, "B"),
                (1400, "A"),
            ]
            if b:
                hits.append((1450, "RESET"))
            if a:
                hits.extend([(1800, "A"), (1900, "B"), (2050, "A")])
            deadline = None
            step = 0
            success = []
            miss = []
            clear = []
            for t, ch in hits + [(2100, None)]:
                if deadline is not None and deadline <= t:
                    miss.append(deadline)
                    if b:
                        clear.append(deadline)
                    step = 0
                    deadline = None
                if ch == "RESET":
                    clear.append(t)
                    step = 0
                    deadline = None
                elif ch:
                    if ch != "ABA"[step] or (a and step == 2 and t != 250):
                        miss.append(t)
                        step = 0
                        deadline = None
                    elif step == 2:
                        success.append(t)
                        step = 0
                        deadline = None
                    else:
                        if step == 0:
                            deadline = t + 300
                        step += 1
            assert success == [250] and clear == ([1300, 1450] if b else [])
            assert miss == [600, 1300] + ([] if b else [1700]) + ([2050] if a else [])
            if b:
                assert "RESET at 1450" in procedure and "CLEAR at 1300 and 1450 only" in criterion
            else:
                assert f"MISS at {1400+300}" in criterion
                if a:
                    assert "MISS at 2050" in criterion and "1800,1900,2050" in procedure
        return

    # Check actual pin-order tuples independently of the gate truth tables.
    regs = [tuple(f.split(", ")) for f in slots("C6761")]
    dumps = [tuple(f.split(", ")) for f in slots("C2673384")]
    assert len(dumps) == 2
    select = {source: sel for source, sel, dest in dumps if dest == "GND"}
    for s in ("LENGTH", "EXPIRE") if n == 22 else ("DWELL", "HANG"):
        assert needs[s + "Dump"].split(" · ")[0] == s + " ramp to " + s + " dump"
        assert f"{s}Done collector, minus {s} target, plus {s} ramp" in slots("C2869777")
        assert s + " wiper unity follower to " + s + " setting" in slots("C2057327")
        assert needs[s + "Set"].split(" · ")[0] == s + " setting to " + s + " target"
    for c in row["controls"]:
        if c["id"].startswith("t"):
            s = c["id"][1:]
            assert f"{s} = NAND({s} filter, {s} filter)" in slots("C132995")
            assert "1 ground on up" in needs[c["instance"]]
    if n == 22:
        switch("tARM", "ASK", "REST")
        assert select == {"LENGTH dump": "playIdle", "EXPIRE dump": "dumpExpire" if a else "empty"}
        expected = [
            ("pendingClearN", "high", "request", "high", "PEND", "empty"),
            ("sampleClearN", "eligible", "beatClock", "high", "sample", "isolated"),
            ("playClearN", "high", "take", "high", "PLAY", "playIdle"),
        ]
        if a:
            switch("tTWICE", "TWO", "ONE")
            expected.append(("PEND", "more", "take", "high", "second", "first"))
        assert regs == expected
        for trigger, signal in [
            ("ASKEdge", "ASK"),
            ("ARMEdge", "ARM"),
            ("take", "sample"),
            ("lateEdge", "EXPIREDone"),
        ]:
            assert f"{trigger} uses {signal} at B" in sheet
    else:
        assert select == {"DWELL dump": "dumpDwell", "HANG dump": "dumpHang"}
        assert regs[-1] == ("maintain", "low", "low", "setN", "GROUP", "isolated")
        if a:
            switch("tEXACT", "ONLY", "MIN")
        for j in "1234":
            switch("tUSE" + j, "IN", "OUT")
            assert needs["weight" + j].split(" · ")[0] == "vote" + j + " to mean"
        if b:
            assert "pollLow = NAND(POLL, POLL)" in slots("C132995")
            assert "clock = NAND(pollLow, pollLow)" in slots("C132995")
            assert regs[:-1] == [
                ("ready", "G" + j, "clock", "high", "held" + j, "isolated") for j in "1234"
            ]
            # Drive every allocated D from sixteen distinct raw vote sets.
            for bits in product([0, 1], repeat=4):
                raw = dict(zip(("G1", "G2", "G3", "G4"), bits))
                held = {q: raw[data] for _, data, _, _, q, _ in regs[:-1]}
                assert tuple(held["held" + j] for j in "1234") == bits
            edges = [-2, 88, 108, 240, 260, 298]
            polls = [0, 90, 110, 300]
            assert "−2, 88, 108, 240, 260 and 298 ms" in procedure
            assert "rising only at 0, 90, 110 and 300 ms" in procedure
            assert min(abs(t - e) for e in edges for t in polls) >= 2
            values = [2 + sum(e < t for e in edges) % 2 for t in polls]
            assert values == [3, 2, 3, 2] and polls[1] - polls[0] < 100
            assert polls[2] + 100 == 210 and polls[3] + 50 == 350
            assert "210 ms, off at 350 ms" in criterion


def negative_cases():
    """Rebuild faulty variants in memory and verify that accounting alone accepts them."""
    specs = catalog()[1]
    cases = [
        ("P022-Core", "mux", "LENGTH dump, playIdle", "LENGTH dump, PLAY"),
        ("P022-A", "ff", "PEND, more, take", "PEND, low, take"),
        ("P025-B", "ff", ", G#", ", G1"),
        ("P025-A", "mux", "HANG dump, dumpHang", "HANG dump, dumpDwell"),
        ("P025-Core", "mux", "DWELL dump, dumpDwell", "DWELL dump, dumpHang"),
        ("P021-B", "states", "oldest eligible", "newest eligible"),
        ("P021-A", "simultaneous", "finally expire equality", "expire equality first"),
        ("P023-Core", "states", "last winner", "first winner"),
        ("P024-A", "simultaneous", "Timeout wins at equality", "Symbol wins at equality"),
    ]
    for key, kind, old, new in cases:
        i = Instrument(specs[key])
        d = study(i.n, i.a, i.b)
        if kind == "states":
            assert any(old in clause for _, clause in d[kind])
            d[kind] = [(name, clause.replace(old, new)) for name, clause in d[kind]]
        elif kind == "simultaneous":
            assert old in d[kind]
            d[kind] = d[kind].replace(old, new)
        row = i.design(d)
        if kind in ["ff", "mux"]:
            changed = 0
            for local in i.plan["local"]:
                if "allocation" not in local or not local["id"].startswith("decision_" + kind):
                    continue
                for s in local["allocation"]["used"]:
                    before = s["function"]
                    for j in "234":
                        s["function"] = s["function"].replace(old.replace("#", j), new)
                    changed += int(before != s["function"])
            assert changed == (3 if "#" in old else 1)
            expanded = api["expand"](
                i.plan, {k: block["board"] for k, block in i.blocks.items()}, key + ".csv"
            )
            row["population"] = expanded["population"]
            row["sources"] = expanded["sources"]
        row = analysis(row, i, d)
        check_circuit(row, specs[key])
        api["reconcile"](row, i.plan)
        sheet = render(row, i, d)
        try:
            verify_contract(row, sheet)
        except AssertionError:
            continue
        raise AssertionError(f"{key} accepted {new}")
    print("PASS", len(cases), "independently regenerated role and decision corruptions rejected")
