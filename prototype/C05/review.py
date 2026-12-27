"""Independent checks of the published electrical roles and decision contracts."""

import math
from itertools import product
from parts import HERE, api, catalog, check_circuit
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


def schedule(row):
    """Check the published design envelope and decision partition, without running a device."""
    n = int(row["key"][1:4])
    accent = row["key"] == "P024-A"
    signals = {c["id"] for c in row["controls"] if c["role"] == "input"}
    veto = {21: "CLEAR", 23: "KILL", 24: "RESET"}[n]
    assert signals == {"iA", "iB", "i" + veto} | ({"iACC"} if accent else set())
    contract = row["behavior"]
    processing = contract["processing"]
    assert "Sample GPIO together each 100 µs" in processing
    assert "Prepare tick T from the single committed result of T−1" in processing
    assert "Commit exactly one row, then prepare T+1" in processing
    assert "missing, stale or incomplete table commands mute" in contract["failure"]
    assert "prime the first complete decision table" in contract["startup"]
    assert "150 µs input-to-command requirement" in contract["timing"]
    assert "Design HOLD" in contract["timing"]
    address = "A rise + 2 × B rise + 4 × " + veto + " level"
    if accent:
        address += " + 8 × ACC level"
    assert f"Select by {address}." in processing
    mapping = list(map(int, processing.split("address order [")[1].split("]")[0].split()))
    rows = 9 if accent else 5
    assert len(mapping) == 2 ** len(signals) and set(mapping) == set(range(rows))
    assert f"Row {rows-1} handles {veto} before every musical decision" in processing
    # One distinct ordinary row for every choice that might affect a result.
    # Veto can only collapse addresses because the actual previous levels are retained.
    outcomes = list(product([False, True] if accent else [False], [False, True], [False, True]))
    for previous, current in product(range(len(mapping)), repeat=2):
        rises = current & ~previous & 3
        choice = mapping[rises | (current & 12)]
        if current & 4:
            assert choice == rows - 1
        else:
            assert choice < rows - 1
            assert outcomes[choice] == (bool(current & 8), bool(rises & 2), bool(rises & 1))
    # Compare the two prepared P021 expiry masks with an oldest-first reference.
    # Include all 13 legally live strikes, equal deadlines and non-monotonic windows.
    if n == 21:
        histories = [
            [(0, 20), (10, 20)],
            [(0, 30), (10, 10)],
            [(8 * j, 100 - 8 * j) for j in range(13)],
        ]
        for history, tick in zip(histories, [20, 20, 100]):
            equal = {t for t, w in history if t + w == tick}
            eligible = {t for t, w in history if t + w >= tick}
            assert max(eligible) - min(eligible) <= 100
            for opposite in (False, True):
                choice = mapping[2 * opposite]
                consumed = {min(eligible)} if choice == 2 else set()
                solos = equal - consumed
                survivors = eligible - equal - consumed
                remaining = history[int(opposite) :]
                assert solos == {t for t, w in remaining if t + w == tick}
                assert survivors == {t for t, w in remaining if t + w > tick}
                assert len(survivors) + len(solos) + len(consumed) == len(history)
                if tick == 100 and opposite:
                    assert len(solos) == 12 and not survivors
    # Sum ceilings independently of the generator, including alternatives never selected.
    calc = {c["subject"]: c["result"] for c in row["calculations"]}
    assert calc["Decision alternatives"] == rows
    assert calc["Decision storage"] == 2 * (16 + rows * (16 + 48)) + 64
    assert calc["Decision storage"] + 512 + 1024 + 4096 <= 16384
    front = 96 + 96 + 3 * 48 + 224 + 2 * 128 + 144
    overhead = 128 + 400 + 176
    assert rows * 40 + 40 <= 400
    shared = {21: 256 + 2 * 16 * (20 + 20 + 20), 23: 336, 24: 192}[n]
    each = {21: 64 + 48 + 48, 23: 3 * 48, 24: 3 * 32}[n]
    back = shared + each * rows + overhead
    assert calc["Sample through final write"] == front == 960
    assert calc["Next tick preparation"] == back
    assert calc["Allocated cycles"] == front + back <= calc["Tick capacity"] == 4800
    assert calc["Frame spare"] == 4800 - front - back
    # A receiver completing just after cycle zero misses this read. The next
    # frame's absolute write phase already includes its sample jitter.
    receiver = 2 + 6 + 5 + 5 + 2
    worst = receiver + max(4800 - phase + front for phase in range(4800)) / 48
    assert calc["Conditional input to command"] == worst == 140
    assert calc["Conditional command margin"] == 150 - worst == 10
    assert receiver + (4800 + front) / (48 * 0.9999) < 150
    assert receiver + (4800 + front + back) / 48 > 150  # serial execution is still rejected
    # Keep the cross-version review table tied to the independently calculated totals.
    table = (HERE / "engineering.md").read_text()
    column = 4 if accent else {21: 1, 23: 2, 24: 3}[n]
    for label, expected in [
        ("Through last command", str(front)),
        ("Preparation subtotal", str(back)),
        ("Whole frame / spare", f"{front+back} / {4800-front-back}"),
    ]:
        (line,) = [s for s in table.splitlines() if s.startswith("| **" + label + "**")]
        assert line.strip("|").split("|")[column].strip(" *") == expected


def schedule_negatives(records):
    from copy import deepcopy

    by_key = {r["key"]: r for r in records}
    cases = [
        ("P021-B", "processing", "0 1 2 3 4", "0 2 1 3 4"),
        ("P023-A", "processing", "4 4 4 4]", "4 4 4 3]"),
        ("P024-A", "processing", "4 5 6 7 8", "0 1 2 3 8"),
        ("P024-B", "failure", "commands mute", "replays the last row"),
        ("P021-A", "Sample through final write", 960, 1441),
        ("P021-Core", "Next tick preparation", 3680, 3841),
        ("P024-A", "Decision storage", 1248, 736),
    ]
    for key, field, old, new in cases:
        row = deepcopy(by_key[key])
        if isinstance(old, str):
            assert old in row["behavior"][field]
            row["behavior"][field] = row["behavior"][field].replace(old, new)
        else:
            (item,) = [c for c in row["calculations"] if c["subject"] == field]
            assert item["result"] == old
            item["result"] = new
        try:
            schedule(row)
        except AssertionError:
            continue
        raise AssertionError(f"Accepted altered {key} {field}")
    sizes = [
        sum(c["role"] == "input" for c in r["controls"])
        for r in records
        if r["key"][1:4] in ("021", "023", "024")
    ]
    count = sum(4**bits for bits in sizes)
    assert len(sizes) == 9 and count == 768
    print(
        f"PASS {len(sizes)} processor schedules, {count} level transitions, {len(cases)} timing and selection faults rejected"
    )


def clock(row, needs, codes):
    schedule(row)
    calc = {c["subject"]: c["result"] for c in row["calculations"]}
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


def choke_boundaries(row, state):
    """Check commanded gate intervals in 100 µs ticks on either side of LIFE."""
    fade = row["key"] == "P023-A"
    guarded = row["key"] == "P023-B"
    reset = row["behavior"]["reset"]
    ordering = row["behavior"]["simultaneous"]
    assert "KILL first. Natural expiry closes into GAP before strikes" in ordering
    assert "Preserve an existing break" in reset and "removes pending starts" in reset
    assert "including the one just closed" in state("Natural expiry")
    assert "With none, return to idle" in state("In gap")
    if fade:
        assert "Reopening interrupts only its own tail" in state("Independent releases")
    if guarded:
        assert "LOCK has no effect in a gap" in state("LOCK high")
    natural_break = "start a sampled GAP even without a strike" in state("Natural expiry")
    assert "At 99 an accepted cut reopens at 109" in row["experiment"]["criterion"]

    def trace(initial, requests, locked=False, kill=None, gap=10, priority="A"):
        active, expiry = initial, 100
        pending = end = None
        releases = {}
        cuts, lost, gates, envelopes = [], [], [], []
        for t in range(132):
            strike = requests.get(t)
            if strike == "AB":
                strike = priority
            if kill is not None and kill <= t < kill + 10:
                if active:
                    end = t + gap
                active = pending = None
                releases.clear()
            else:
                expired = active and t == expiry
                if active and locked and strike and not expired:
                    lost.append(t)
                    strike = None
                if active and (expired or strike):
                    if not expired:
                        cuts.append(t)
                    if fade:
                        releases[active] = t
                    active = None
                    if not expired or natural_break:
                        end = t + gap
                if strike:
                    pending = strike
                if end is None or t >= end:
                    end = None
                    if pending:
                        active, pending, expiry = pending, None, t + 100
                        releases.pop(active, None)
            gates.append(active)
            if fade:
                # FADE = 5 ms. Compare commands before the two analog poles.
                envelopes.append(
                    {
                        v: (
                            255
                            if active == v
                            else (
                                round(255 * max(0, 50 - (t - releases[v])) / 50)
                                if v in releases
                                else 0
                            )
                        )
                        for v in "AB"
                    }
                )
        return gates, cuts, lost, envelopes

    for first, next_voice, t, locked in product(
        "AB", "AB", (99, 100, 101), (False, True) if guarded else (False,)
    ):
        gates, cuts, lost, env = trace(first, {t: next_voice}, locked)
        rejected = locked and t < 100
        close = 99 if t == 99 and not rejected else 100
        restart = close + 10
        assert gates[:close] == [first] * close
        assert gates[close:restart] == [None] * 10
        assert gates[restart:] == [None if rejected else next_voice] * (len(gates) - restart)
        assert cuts == ([99] if close == 99 else [])
        assert lost == ([99] if rejected else [])
        if fade:
            assert env[close][first] == 255 and env[restart - 1][first] == 209
            assert env[restart][next_voice] == 255
            assert env[restart][first] == (255 if first == next_voice else 204)
        killed, _, _, tails = trace(first, {t: next_voice}, locked, kill=100)
        assert not any(killed[100:])
        if fade:
            assert all(pair == {"A": 0, "B": 0} for pair in tails[100:])
    for voice in "AB":
        assert not any(trace(voice, {})[0][100:])
        for t in (100, 101, 119, 120):
            gates = trace(voice, {t: voice}, gap=20)[0]
            assert gates[100:120] == [None] * 20 and gates[120] == voice
        assert trace(voice, {100: "A", 120: "AB"}, gap=20, priority=voice)[0][120] == voice
        assert not any(trace(voice, {100: "A"}, kill=110)[0][100:])
        # A longer break survives a KILL pulse. Only the new post-release strike may open.
        after = trace(voice, {100: "A", 115: "B"}, kill=101, gap=20)[0]
        assert not any(after[100:120]) and after[120] == "B"


def key_trace(hits, with_clear, accented, until):
    """Sparse reference trace for A–B–A, LIMIT 300 ms and OPEN 50 ms. Times are ticks."""
    step, deadline, pass_end = 0, None, 0
    success, miss, clear = [], [], []
    previous_reset = False
    for tick, symbol in hits + [(until, "")]:
        # A timeout strictly between observations already happened. The new edge survives.
        if deadline is not None and deadline < tick:
            miss.append(deadline)
            if with_clear:
                clear.append(deadline)
            step, deadline = 0, None
        reset = "RESET" in symbol
        if reset:
            if with_clear and not previous_reset:
                clear.append(tick)
            step, deadline, pass_end = 0, None, 0
            previous_reset = True
            continue
        previous_reset = False
        if deadline == tick:
            miss.append(tick)
            if with_clear:
                clear.append(tick)
            step, deadline = 0, None
            continue
        if not symbol or tick < pass_end:
            continue
        if symbol != "ABA"[step] or (step == 2 and accented is not None and tick not in accented):
            miss.append(tick)
            step, deadline = 0, None
        elif step == 2:
            success.append(tick)
            step, deadline, pass_end = 0, None, tick + 500
        else:
            if step == 0:
                deadline = tick + 3000
            step += 1
    return success, miss, clear


def key_boundaries(row, state):
    ordering = row["behavior"]["simultaneous"]
    assert "RESET suppresses a coincident timeout and all symbols" in ordering
    assert "Consume the entire deadline tick once" in ordering
    assert "discard all symbols at equality" in state("Deadline")
    assert "times out at 600.1 ms" in row["experiment"]["criterion"]
    clear = row["key"] == "P024-B"
    accents = {2999, 3000, 3001, 5001} if row["key"] == "P024-A" else None

    def trial(*events):
        return key_trace([(0, "A"), (1000, "B"), *events], clear, accents, 6100)

    once = [3000] if clear else []
    for symbol in ("A", "B", "AB", ""):
        assert trial((3000, symbol)) == ([], [3000], once)
        assert trial((3000, "RESET" + symbol), (3001, "RESET")) == ([], [], once)
    assert trial((2999, "A")) == ([2999], [], [])
    assert trial((3001, "A")) == ([], [3000, 6001], [3000, 6001] if clear else [])
    # Count requests here, including two overlapping CLEAR requests on distinct ticks.
    assert trial((3001, "RESET")) == ([], [3000], [3000, 3001] if clear else [])
    assert trial((3000, "B"), (3001, "A"), (4001, "B"), (5001, "A")) == ([5001], [3000], once)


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
        clock(row, needs, codes)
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
            choke_boundaries(row, state)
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
            key_boundaries(row, state)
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
            success, miss, clear = key_trace(
                [(10 * t, ch) for t, ch in hits], b, {2500} if a else None, 21000
            )
            assert success == [2500] and clear == ([13000, 14500] if b else [])
            assert miss == [6000, 13000] + ([] if b else [17000]) + ([20500] if a else [])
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
        (
            "P023-B",
            "states",
            "start a sampled GAP even without a strike",
            "return immediately to idle",
        ),
        ("P023-A", "states", "including the one just closed", "except the one just closed"),
        ("P024-Core", "states", "discard all symbols at equality", "replay the symbol in idle"),
        (
            "P024-B",
            "simultaneous",
            "RESET suppresses a coincident timeout",
            "Timeout precedes RESET",
        ),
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
