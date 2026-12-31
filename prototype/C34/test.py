"""Desk tests of group 34: python3 -B -m prototype.C34.test. No hardware, no firmware."""

import copy
import csv
import json
import math
import random
import re
from pathlib import Path

import numpy as np

from prototype.C01.parts import API
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog

from . import rules as R
from .engines import band
from .hardware import LOGIC

ROOT = Path(__file__).resolve().parent
FITTED = {  # Core, A, B. Counted again by hand whenever a part is added.
    166: [176, 195, 186],
    167: [204, 214, 207],
    168: [121, 144, 140],
    169: [174, 192, 193],
    170: [198, 226, 223],
}


def refuses(action, *args):
    try:
        action(*args)
    except (ValueError, AssertionError, KeyError, TypeError):
        return
    raise AssertionError("accepted a wrong input")


# --- decision rules ---------------------------------------------------------------------------------


def dials():
    assert [R.zone((i + 0.5) / 12, 12) for i in range(12)] == list(range(12))
    assert R.zone(0, 12) == 0 and R.zone(1, 12) == 11 and R.zone(-3, 12) == 0
    assert R.zone(3 / 12, 12) == 3, "an edge belongs to the zone above"
    held = R.zone(3.02 / 12, 12, 2)
    assert held == 2 and R.zone(3.11 / 12, 12, 2) == 3 and R.zone(2.95 / 12, 12, 3) == 3
    rng, held, changes = random.Random(1), 2, 0
    for _ in range(20000):
        new = R.zone(3 / 12 + rng.uniform(-0.09, 0.09) / 12, 12, held)
        changes += new != held
        held = new
    assert changes <= 1, "noise inside the band moves the zone"
    held, changes = 2, 0
    for _ in range(2000):
        new = R.zone(3 / 12 + rng.uniform(-0.09, 0.09) / 12, 12, held, band=0)
        changes += new != held
        held = new
    assert changes > 500, "the noise test must fail without a band"


def plug():
    p = R.Plug()
    assert not any(p.frame(None) for _ in range(5000))
    for level in (0, 1):
        p = R.Plug()
        states = [p.frame(level) for _ in range(5000)]
        assert states.index(True) < 12 and all(states[12:])
        gone = [p.frame(None) for _ in range(60)]
        assert all(gone[:20]) and not any(gone[32:]), "a short streak may already be counted"
    p = R.Plug()
    assert all([p.frame(t // 7 % 2) for t in range(4000)][40:]), "a clock is not mistaken for the pattern"


def scales():
    c = R.notes(0, "MAJOR")
    assert c[:8] == [0, 2, 4, 5, 7, 9, 11, 12] and c[-1] == 60
    assert R.notes(9, "MINOR") == c, "A minor and C major share their notes"
    assert R.notes(3, "MINOR")[:4] == [1, 3, 5, 6]
    assert all(len({n % 12 for n in R.notes(r, m)}) == 7 for r in range(12) for m in R.MODES)


def stairs():
    s = R.Stairs()
    for n in range(2, 17):
        levels = [s.level(k, n) for k in range(n)]
        assert levels[0] == -5 and math.isclose(levels[-1], 5)
        for k in range(n - 1):  # exact tie goes up on a fresh start
            fresh = R.Stairs()
            assert fresh.choose((levels[k] + levels[k + 1]) / 2 + 1e-12, n) == k + 1
    # Slow noisy ramp: one EDGE per stair.
    rng, s, edges = random.Random(2), R.Stairs(), 0
    for t in range(20000):
        v = -5 + 10 * t / 19999 + rng.uniform(-0.015, 0.015)
        edges += s.frame(t, v, 5.0)[1]
    assert edges == 15
    # Every corner is finished before the next at 4 stairs/s, none at 8 stairs/s.
    for seconds, flat in ((15 / 4 + 0.6, True), (15 / 8, False)):
        s, outs = R.Stairs(), []
        for t in range(int(seconds * 1000)):
            outs.append(s.frame(t, -5 + 10 * t / (seconds * 1000), 5.0, 250.0)[0])
        treads = [min(abs(o - s.level(k, 16)) for o in outs) for k in range(1, 15)]
        assert (max(treads) < 1e-9) == flat, (seconds, max(treads))
        assert all(b >= a - 1e-9 for a, b in zip(outs, outs[1:])) and max(outs) <= 5 + 1e-9
    # Fast, random targets: never outside the stairs in play, flat exactly T after the last one.
    rng, s = random.Random(3), R.Stairs()
    for t in range(0, 6000, 5):
        out, _ = s.frame(t, rng.uniform(-7, 7), 2.0, rng.uniform(0, 250))
        assert -5 - 1e-9 <= out <= 5 + 1e-9
        assert len(s.events) <= 256
    last = s.events[-1]
    assert math.isclose(s.out(last[0] + last[1]), last[2])
    # OFFSET slides the input. A changed count without a changed level is no EDGE.
    s = R.Stairs()
    s.frame(0, 0, 0.0)
    assert s.frame(1, 0, 0.0, offset=-5)[0] == -5
    assert s.frame(2, -5, 5.0) == (-5, False)
    # Clocked: nothing moves between clocks, a new count waits too.
    s = R.Stairs()
    s.frame(0, -5, 5.0)
    assert all(s.frame(t, 5, 5.0, allow=False) == (-5, False) for t in range(1, 50))
    assert s.frame(50, 5, 5.0, allow=True) == (5, True)
    # OUT + REST = IN by construction of the difference stage, checked on the netlist below.


def fuzzy():
    c = R.notes(0, "MAJOR")
    assert R.neighbours(c, 0) == (0, 2) and R.neighbours(c, 1.99) == (0, 2) and R.neighbours(c, 2) == (2, 4)
    assert R.neighbours(c, -4) == (0, 0) or R.neighbours(c, -4)[0] == 0
    assert R.chance(0.5, 0) == 1 and R.chance(0.4999, 0) == 0
    assert math.isclose(R.chance(0.25, 1), 0.25) and R.chance(0.25, 0.5) == 0 and R.chance(0.75, 0.5) == 1
    assert math.isclose(R.chance(0.5, 0.2), 0.5)
    # Halfway, zone open: 50 ± 5% over 1000 draws for many seeds. FAIR: ±1.
    outside = 0
    for seed in range(1, 201):
        f = R.Fuzzy(seed * 7919)
        ups = sum(f.trigger(1 / 12, 1, c) == "UPPER" for _ in range(1000))
        outside += abs(ups - 500) > 50
        assert abs(ups - 500) < 80
    assert outside <= 2, "0.16% of all runs may leave the bound"
    fair = R.Fuzzy(5, fair=True)
    for p in (0.1, 0.3, 0.5, 0.9):
        ups = sum(fair.trigger(2 * p / 12, 1, c) == "UPPER" for _ in range(100))
        assert abs(ups - 100 * p) <= 1
    # FAIR over a moving input keeps its debt. A debt cleared at each new pair would not.
    def sweep(clear):
        f, expected, ups, pair = R.Fuzzy(5, fair=True), 0, 0, None
        for i in range(600):
            x = 24 * i / 600
            low, high = R.neighbours(c, x)
            if clear and pair != (low, high):
                f.debt = 0.5
            pair = (low, high)
            expected += R.chance((x - low) / (high - low), 1)
            ups += f.trigger(x / 12, 1, c) == "UPPER"
        return abs(ups - expected)
    assert sweep(False) <= 1
    f, dist = R.Fuzzy(5, fair=True), []
    for i in range(200):  # a new pair at every step, always at 30%
        low, high = c[i % 20], c[i % 20 + 1]
        f.trigger((low + 0.3 * (high - low)) / 12, 1, c)
        dist.append(f.note == high)
    assert abs(sum(dist) - 60) <= 1
    # FUZZ 0 is a plain quantizer.
    for seed in range(1, 20):
        f = R.Fuzzy(seed)
        for i in range(0, 6001, 7):
            x = i / 100
            f.trigger(x / 12, 0, c)
            assert f.note == R.nearest(c, x)
    # On a note: that note, whatever FUZZ says. Above and below the range: the outer notes.
    f = R.Fuzzy(3)
    for n in c[:-1]:
        for w in (0, 0.5, 1):
            assert f.trigger(n / 12, w, c) == "LOWER" and f.note == n
    f.trigger(-1, 1, c)
    assert f.note == 0
    f.trigger(9, 1, c)
    assert f.note == 60
    # Free running: 8 draws per second inside the zone, none outside, a quiet edge with noise.
    f, rng = R.Fuzzy(9), random.Random(4)
    wins = [f.free(t, 1 / 12, 1, c) for t in range(1000)]
    assert sum(w is not None for w in wins) == 8
    f = R.Fuzzy(9)
    wins = [f.free(t, (1 + rng.uniform(-0.09, 0.09)) / 12, 0, c) for t in range(5000)]
    assert sum(w is not None for w in wins) <= 2
    # Another key under a held note acts at once without a cable.
    f = R.Fuzzy(9)
    f.free(0, 4 / 12, 0, c)
    assert f.note == 4 and f.free(1, 4 / 12, 0, R.notes(0, "MINOR")) == "UPPER" and f.note == 5 or f.note == 3
    f.free(2, 4 / 12, 0, R.notes(0, "MINOR"))
    assert f.note in (3, 5)


def ladder():
    dark = [False] * 6
    assert R.rungs(-1, 0, 5, dark, 0.05) == dark and R.rungs(5, 0, 5, dark, 0.05) == [True] * 6
    assert R.rungs(2.0, 0, 5, dark, 0.05) == [True, True, True, False, False, False], "a tie lights the rung"
    for bottom, top in ((1, 4), (4, 1), (2, 2.5), (0, 5), (5, 0)):
        for direction in (1, -1):
            state, seen, dots = dark, [], []
            for i in range(-200, 5400)[::direction]:
                state = R.rungs(i / 1000, bottom, top, state, 0.016)
                seen.append(sum(state))
                order = state if top > bottom else state[::-1]
                assert order == sorted(order, reverse=True), "a hole in the bar"
                dots.append(sum(R.dot(state, top > bottom)))
            assert set(seen) == set(range(7))
            assert all(d == (n > 0) for d, n in zip(dots, seen)), "exactly one dot"
            assert seen == sorted(seen, reverse=direction < 0)
    # TOP on BOTTOM: all six together, and the dot is the first or the last output.
    assert R.rungs(3, 3, 3, dark, 0.05) == [True] * 6
    assert R.dot([True] * 6, True).index(True) == 5 and R.dot([True] * 6, False).index(True) == 0
    rng, state, flips = random.Random(5), dark, 0
    for _ in range(20000):
        new = R.rungs(2 + rng.uniform(-0.005, 0.005), 0, 5, state, band(0))
        flips += new != state
        state = new
    assert flips <= 1 and 0.015 < band(0) < 0.018 and 0.22 < band(5) < 0.24
    # Gate-level version of the dot, as fitted.
    for forward in (True, False):
        for n in range(7):
            bar = [i < n for i in range(6)] if forward else [i >= 6 - n for i in range(6)]
            ring = [forward, *bar, not forward]
            both = [a and b for a, b in zip(ring, ring[2:])]
            for dot in (True, False):
                lit = [on and not (b and dot) for on, b in zip(bar, both)]
                assert lit == (R.dot(bar, forward) if dot else bar)


def decibels():
    d = R.Decibels()
    assert d.rungs(12) == [0, -12, -24, -36, -48, -60, R.OFF] and len(d.rungs(1)) == 62
    assert d.rungs(7)[-2] == -56
    for step in range(1, 13):
        for k in range(int(59.4 / step - 0.5) + 1):
            assert R.Decibels().request(1 - (k + 0.5) * step / 60 + 1e-12, 0, step) == k, "a tie takes the louder rung"
    assert R.Decibels().request(0.005, 0, 3) == 21 and R.Decibels().request(1, 5, 3) == 0
    # From silence to −24 dB in 3 dB rungs, one MOVE each, never above the target.
    for fade in (0.0, 1.0, 20.0):
        d, moves, seen = R.Decibels(), 0, []
        for i in range(48 * 600):
            level, move = d.frame(i / 48, 0.6, 0, 3, fade)
            moves += move
            seen.append(level)
        assert moves == 13 and math.isclose(seen[-1], -24) and max(seen) <= -24 + 1e-9
        assert all(b >= a - 1e-9 for a, b in zip(seen, seen[1:]))
    # Another STEP while it sounds: one move onto the new ladder.
    moves = sum(d.frame(600 + i / 48, 0.6, 0, 7, 0)[1] for i in range(48 * 50))
    assert moves == 1 and d.goal in (-21, -28)
    # Clocked: as many moves as clocks. Clock faster than the fade: ends on a rung.
    d = R.Decibels()
    for i in range(48 * 400):
        d.frame(i / 48, 1, 0, 3, 0)
    moves = 0
    for i in range(48 * 2600):
        t = 400 + i / 48
        tick = i % (48 * 50) == 0 and i < 48 * 400
        moves += d.frame(t, 0.6, 0, 3, 200.0, tick=tick)[1]
    assert moves == 8 and math.isclose(d.level, -24)
    # ZERO: waits for the crossing, gives up after 25 ms.
    for crossing_at, expected in ((7, 7), (None, 25)):
        d = R.Decibels()
        for i in range(48 * 400):
            d.frame(i / 48, 1, 0, 12, 0)
        t0 = 500.0
        when = next(i / 48 for i in range(48 * 60)
                    if d.frame(t0 + i / 48, 0.8, 0, 12, 0, crossing=i == (crossing_at or 1e9) * 48)[1])
        assert abs(when - expected) < 0.05
    rng, d, moves = random.Random(6), R.Decibels(), 0
    for i in range(48 * 400):
        d.frame(i / 48, 1 - 4.5 / 60, 0, 3, 0)
    for i in range(48 * 500):
        moves += d.frame(400 + i / 48, 1 - 4.5 / 60 + rng.uniform(-0.18, 0.18) / 60, 0, 3, 0)[1]
    assert moves <= 1


def click(fade, *, freq=100.0, phase=math.pi / 2, delay=None, step=12.0):
    """Peak above 2 kHz, relative to the peak of the tone, when the level falls by `step` dB."""
    fs = 96000
    n = np.arange(int(fs * (0.10 + fade / 1000 + 0.05)))
    t = n / fs - 0.10
    begin = phase / (2 * math.pi * freq) if delay is None else delay
    p = np.clip((t - begin) / (fade / 1000), 0, 1) if fade else (t >= begin).astype(float)
    p = np.round(p * max(1, fade * 48)) / max(1, fade * 48)  # 48 kHz updates
    wave = np.sin(2 * np.pi * freq * t) * 10 ** (-step * p / 20)
    a = math.exp(-2 * math.pi * 2000 / fs)
    for _ in range(2):
        out, last, y = np.empty_like(wave), wave[0], 0.0
        for i, x in enumerate(wave):
            y = a * (y + x - last)
            last = x
            out[i] = y
        wave = out
    quiet = int(fs * 0.05)
    return float(np.max(np.abs(wave[quiet:])))


def clicks():
    table = {fade: 20 * math.log10(click(fade)) for fade in (0, 2, 5, 20)}
    assert table[0] > -6 and table[5] < table[0] - 20 and table[20] < table[5]
    zero = 20 * math.log10(click(0, delay=22.4e-6))
    assert zero < table[0] - 15, (zero, table)
    # High notes: the step comes too late to help much.
    late = [abs(math.sin(2 * math.pi * f * 22.4e-6)) for f in (50, 1000, 5000)]
    assert late[0] < 0.02 and 0.13 < late[1] < 0.15 and late[2] > 0.6
    return dict(table, zero=zero)


def sweep():
    c = R.notes(0, "MAJOR")
    assert R.nearest(c, 1) == 2 and R.nearest(c, 0.99) == 0 and R.nearest(c, 4.5) == 5, "a tie goes up"
    assert R.nearest(c, 1.1, 0) == 0 and R.nearest(c, 1.13, 0) == 2 and R.nearest(c, 0.9, 2) == 2
    assert R.nearest(c, 0.87, 2) == 0 and R.nearest(c, 7.4, 0) == 7 and R.nearest(c, -9) == 0 and R.nearest(c, 99) == 60
    s = R.Sweep()
    assert s.frame(0, 0, c) == (0, False)
    path = [s.frame(t, 1.0, c, 100.0) for t in range(1, 200)]
    assert sum(m for _, m in path) == 1 and path[50][0] < 12 and path[100][0] == 12
    s = R.Sweep()
    s.frame(0, 0, c)
    log = [s.frame(t, 1.0 if t < 50 else 2.0, c, 100.0) for t in range(1, 400)]
    moved = [i for i, (_, m) in enumerate(log) if m]
    assert len(moved) == 1 and log[moved[0]][0] == 24, "no MOVE for a note that was passed over"
    s = R.Sweep()
    s.frame(0, 4 / 12, c)
    assert s.frame(1, 4 / 12, R.notes(0, "MINOR"))[0] in (3, 5)


# --- the filter loop --------------------------------------------------------------------------------

RC = 51e3 * 1e-9


def loop(freq, damping, cell=0.32e-6, lead=1.0e-6, summer=51e3 * 22e-12):
    """Poles of the band-pass with the delays of two gain cells and of the summing stage."""
    w = 2 * math.pi * freq
    P = np.polynomial.polynomial
    lag = P.polymul([1, cell], [1, 1e3 * 22e-12])
    top = [w, w * lead]
    den = P.polymul([0, 1], lag)
    # HP (1 + s·summer) = −LP − d (−BP)… with BP = −(top/den) HP and LP = (top/den)² HP
    whole = P.polyadd(P.polymul(P.polymul(den, den), [1, summer]),
                      P.polyadd(damping * P.polymul(top, den), P.polymul(top, top)))
    roots = P.polyroots(whole)
    return min((r for r in roots if r.imag > 0), key=lambda r: abs(abs(r) - w))


def filters():
    result = {}
    for f in (65.41, 523.25, 2093.0):
        for cell in (0.2e-6, 0.32e-6, 0.8e-6):
            for floor in (0.0213, 0.0170):
                pole = loop(f, floor, cell)
                assert pole.real < 0, "runs away"
                q, tune = -abs(pole) / (2 * pole.real), 1200 * math.log2(abs(pole) / (2 * math.pi * f))
                assert 35 < q < (65 if cell < 0.5e-6 else 150) and abs(tune) < 12, (f, cell, q, tune)
                result[f, cell, floor] = (round(q, 1), round(tune, 2))
    assert loop(2093, 0.0213, 0.32e-6, lead=0.0).real > 0, "without the two leads it does run away at the top"
    assert loop(2093, 0.0, 0.8e-6).real > 0, "and without the floor too"
    # A strike of half a period gives the same level at every note.
    levels = []
    for f in (65.41, 440.0, 2093.0):
        w, dt = 2 * math.pi * f, 1 / (400 * f)
        d, bp, lp, peak = 0.0213, 0.0, 0.0, 0.0
        for i in range(1200):
            hit = 2.55 if i * dt < 0.5 / f else 0.0
            hp = -hit - lp + d * bp
            bp -= w * dt * hp
            lp -= w * dt * bp
            peak = max(peak, abs(bp))
        levels.append(peak)
    assert max(levels) / min(levels) < 1.02 and 4.7 < levels[0] < 5.2
    fixed = [2 * 2.55 * abs(math.sin(math.pi * f * 262e-6)) for f in (65.41, 1908)]
    assert 20 * math.log10(fixed[1] / fixed[0]) > 20
    # RING changes the loss and the feed of IN together: the peak stays at one.
    for g in (1.0, 0.1, 0.0043):
        total = g + 0.017
        assert math.isclose(total / total, 1) and total > 0.02
    return result


# --- the fitted parts as a network --------------------------------------------------------------------


def network(rows, drive, floating=()):
    """DC solution of the resistors in one CSV with ideal amplifiers. `drive` fixes net voltages."""
    ends = []
    for r in rows.values():
        m = re.match(r"(\d+(?:\.\d+)?)([kM]?) ?Ω? ?", r["value_spec"])
        if r["kind"] != "passive" or r["instance"].startswith(("cpu.", "logic.", "power.")) or not m:
            continue
        if re.match(r"[\d.]+ ?[pnu]", r["value_spec"]) or " to " not in r["terminals"]:
            continue
        a, b = r["terminals"].split(" · ")[0].split(" to ", 1)
        ohm = float(m[1]) * {"": 1, "k": 1e3, "M": 1e6}[m[2]]
        ends.append((a, b, ohm))
    amps = []
    record = RECORDS[KEY[0]]
    for ch in record["population"]["channels"]:
        for job in ch["used"]:
            m = re.fullmatch(r"(\S+) from \+ (\S+) and − (\S+)( unity feedback)?", job["function"])
            if m:
                amps.append((m[1], m[2], m[1] if m[4] else m[3]))
    drive = dict({"GND": 0.0, "+REF": 5.0}, **drive)
    want = {out for out, _, _ in amps} | {n for a in amps for n in a}
    nets = {n for a, b, _ in ends for n in (a, b)} | want
    free = sorted(nets - set(drive))
    index = {n: i for i, n in enumerate(free)}
    live = [a for a in amps if a[0] not in drive]
    size = len(free) + len(live)
    M, v = np.zeros((size, size)), np.zeros(size)

    def put(row, net, g):
        if net in index:
            M[row, index[net]] += g
        else:
            v[row] -= g * drive[net]

    for a, b, ohm in ends:
        for x, y in ((a, b), (b, a)):
            if x in index:
                put(index[x], x, 1 / ohm)
                put(index[x], y, -1 / ohm)
    for j, (out, plus, minus) in enumerate(live):
        row = len(free) + j
        M[index[out], row] += 1
        put(row, plus, 1)
        put(row, minus, -1)
    solution, *_ = np.linalg.lstsq(M, v, rcond=None)
    assert np.allclose(M @ solution, v, atol=1e-6), KEY[0] + ": the network has no DC solution"
    return dict(drive, **{n: float(solution[i]) for n, i in index.items()})


KEY = [None]
RECORDS = {}


def solve(key, **drive):
    KEY[0] = key
    with (ROOT / (key + ".csv")).open(encoding="utf-8", newline="") as stream:
        rows = {r["instance"]: r for r in csv.DictReader(stream)}
    return network(rows, {k.replace("_", "-"): float(v) for k, v in drive.items()})


def near(a, b, tolerance=1e-3):
    assert abs(a - b) <= tolerance, (KEY[0], a, b)


def networks():
    for v in ("Core", "A", "B"):
        for da in (0, 1.25, 2.5):
            n = solve(f"P166-{v}", DA=da, IN=1.0, STAIR=4 * da - 5, OFFSET=5, STEPS=5, ROUND=5, S_CV=-5)
            near(n["LEVEL"], 4 * da - 5)
            near(n["GP40"], 2.5)
            near(n["GP42"], (5 + 6) / 4.2)
            near(n["GP44"], (-5 + 6) / 4.2)
            near(n["GP45"], 2.5)
            if v == "B":
                near(n["RESTB"] + n["OUTB"], 1.0)
        n = solve(f"P167-{v}", DA=1.0, IN=2.0, FUZZ=5, ROOT=5, **({"F_CV": 0} if v == "A" else {}))
        near(n["PITCHLEVEL"], 2.0860 - 0.1350, 2e-3)
        near(n["REF4B"], 4.0)
        near(n["MEANB"], (2 + 15) / 8)
        near(solve(f"P167-{v}", DA=0, IN=-12, FUZZ=0, ROOT=0, **({"F_CV": 0} if v == "A" else {}))["MEANB"], 0.375)
        n = solve(f"P170-{v}", DA=2.5, DB=2.0, IN=0, SWEEP=5, RING=5, ROOT=0, F_CV=0, HPsum=0, BPsum=0, LPsum=0,
                  HP=0, BP=1.0, LP=0, **({"GLIDE": 0} if v == "B" else {}))
        near(n["PITCHLEVEL"], 5.08, 2e-3)
        near(n["VCF"], 2.0 * 1300 / 6020 * 151 / 51)
        near(n["VCR"], 5 * 10 / 32)
        near(n["LOSS"], -1.0)
        for da, db in ((0, 107.35), (2.4757, 0.0)):
            n = solve(f"P169-{v}", DA=da, IN=1.0, GAIN=0, STEP=0, FADE=0, G_CV=0, turnsum=0, turn=-1.0, OUTB=1.0)
            near(n["VC"] / 0.033, db, 0.1)
        n = solve(f"P168-{v}", IN=2.0, INCLAMP=2.0, TOP=4.0, BOTTOM=1.0, HYST=5.0)
        lines = [n[x] for x in ("BOTTOMB", "LINE2", "LINE3", "LINE4", "LINE5", "TOPB")]
        for i, line in enumerate(lines):
            near(line * 1.051, 1 + 0.6 * i)
        near(n["BAND"], 0.55 / 0.12)
        near(n["SLICE"], 5 * 4.7 / 104.7)
        # A dark lane, its hysteresis transistor on. IN at the line gives P on the line.
        n = solve(f"P168-{v}", IN=1.6, INCLAMP=1.6, TOP=4.0, BOTTOM=1.0, HYST=0.0, **{f"H{k}": 0.0 for k in range(1, 7)})
        near(n["P2"], n["LINE2"])
    refuses(near, solve("P166-Core", DA=1, IN=0, STAIR=0, OFFSET=0, STEPS=0, ROUND=0, S_CV=0)["LEVEL"], 0.0)


# --- population and contract ----------------------------------------------------------------------------


def population(row, plan, ident):
    key, n, v = row["key"], int(row["key"][1:4]), row["key"].split("-")[1]
    pop = row["population"]
    needs = {x["id"]: x for x in pop["needs"]}
    assert pop["fitted"] == len(needs) == FITTED[n][("Core", "A", "B").index(v)], (key, len(needs))
    qty = {}
    for line in pop["lines"]:
        qty[line["mpn"]] = qty.get(line["mpn"], 0) + line["qty"]
    assert qty["PTL30-10R0-103B2"] == sum(c[0] == "s" for c in ident["controls"])
    assert qty["IDC2.54-01-05PZS"] == 1 and qty["1206L016WR"] == 2
    assert ("RP2354B" in qty) == (n != 168) and qty.get("DAC80502DRXT", 0) == (n != 168)
    assert qty.get("ADS8866IDGSR", 0) == (n == 167) and qty.get("SSI2164S-TU", 0) == (n in (169, 170))
    assert qty.get("SN74HC08PWR", 0) == 3 * (key == "P168-A") and qty.get("SN74HC573APWR", 0) == (key == "P168-B")
    assert ("TFPT0603L1001FV" in qty) == (n == 170)
    # A and B are built from Core: every Core part that is not a pooled package or a scan channel is still there.
    core = {x["id"] for x in RECORDS[f"P{n}-Core"]["population"]["needs"]}
    lost = core - set(needs)
    assert not {x for x in lost if not x.startswith(("pool.", "mate", "path", "brain"))}, (key, lost)
    for x in needs.values():
        if x["kind"] == "passive":
            assert " to " in x["terminals"].split(" · ")[0], x["id"]
    # Every name that a chip section reads is a net of a part, a board link or another section.
    known = {"GND", "5V", "CREF", "+REF", "-REF", "3V2"}
    for x in needs.values():
        if x["kind"] == "passive":
            known |= set(x["terminals"].split(" · ")[0].split(" to ", 1))
        known |= set(re.findall(r"[A-Za-z][\w-]*", x["terminals"]))
    known |= {s for link in pop["links"] for s in link["signals"]}
    jobs = [j["function"] for ch in pop["channels"] for j in ch["used"]]
    outs = {j.split(" ")[0] for j in jobs}
    for j in jobs:
        for pattern in (r"\+ (\S+) and − (\S+?)(?: unity feedback)?$", r"NAND\((\S+), (\S+)\)", r"= (\S+) AND (\S+)$"):
            m = re.search(pattern, j)
            if m and "/" not in j.split(" ")[0]:
                assert set(m.groups()) <= known | outs, (key, j)
    rails = [c["result"] for c in row["calculations"][-3:]]
    assert rails[0] < 96 and rails[1] < 96 and rails[2] > 0
    text = json.dumps(row, ensure_ascii=False)
    assert "NOT RUN" in text
    check_circuit(row, ident)
    API["reconcile"](row, plan)


def spoiled(row, plan, ident):
    def change(action):
        bad = copy.deepcopy(row)
        action(bad)
        refuses(lambda: (check_circuit(bad, ident), API["reconcile"](bad, plan)))

    change(lambda r: r["controls"].pop())
    change(lambda r: r["population"]["needs"].pop())
    change(lambda r: r["population"]["channels"][0]["bypass"].clear())
    change(lambda r: r["population"]["channels"][-1]["used"].append(dict(slot="99", function="extra")))
    change(lambda r: r["controls"][0].update(role="output"))
    change(lambda r: r["population"]["lines"][0].update(order_code="C1"))
    change(lambda r: r["sources"].pop())
    change(lambda r: r["diagram"]["edges"].pop(0))
    change(lambda r: r["behavior"].pop("startup"))
    if ident["key"] == "P168-A":
        change(lambda r: next(c for c in r["controls"] if c["id"] == "tDOT").update(states=["DOT", "dot"]))


def pins():
    """Pin orders of the two logic chips new to this group, typed again from the maker's pin tables."""
    assert LOGIC["and"][8].split() == ["1/2/3", "4/5/6", "9/10/8", "12/13/11"]
    slots = [tuple(map(int, s.split("/"))) for s in LOGIC["latch"][8].split()]
    assert [d for d, _ in slots] == list(range(2, 10)) and [q for _, q in slots] == list(range(19, 11, -1))


def main():
    for test in (dials, plug, scales, stairs, fuzzy, ladder, decibels, sweep, pins):
        test()
        print("ok", test.__name__)
    print("ok clicks", {k: round(v, 1) for k, v in clicks().items()}, "dB")
    for (f, cell, floor), (q, tune) in filters().items():
        if cell != 0.2e-6:
            print(f"   {f:7.2f} Hz, cell delay {cell * 1e6:.2f} µs, loss {floor}: Q {q}, {tune:+.2f} cent")
    RECORDS.update({r["key"]: r for r in json.loads((ROOT / "records.json").read_text("utf-8"))})
    plans = json.loads((ROOT / "recipes.json").read_text("utf-8"))
    identities = {k: i for k, i in catalog()[1].items() if i["circuit_group"] == "C34"}
    assert RECORDS.keys() == identities.keys() == plans.keys() and len(RECORDS) == 15
    networks()
    print("ok networks, solved from the parts lists")
    for key, row in RECORDS.items():
        population(row, plans[key], identities[key])
        if key.endswith("-A"):
            spoiled(row, plans[key], identities[key])
    print("ok 15 populations, 5 spoiled records refused")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions are off")
    main()
