"""Run with python3 -B -m prototype.C33.test. Desk checks of rules, records and arithmetic only."""
import re
import unittest
from collections import Counter
from copy import deepcopy
from math import pi, sin
from random import Random

from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, decode, digest
from . import rules as r
from .build import API, CONTROLS, ROOT
from .studies import CASES, CONTACTS


def run(machine, ms, events, **settings):
    """Feed edges and levels in ms. Returns {output: [(rise, fall)…]} in ms and the raw trace.

    events: name -> list of times (edges) or of (start, stop) pairs (levels).
    settings: a value, or a function of the time in ms.
    """
    edges = {n: {round(x * 10) for x in v} for n, v in events.items() if not v or not isinstance(v[0], tuple)}
    levels = {n: [(round(a * 10), round(b * 10)) for a, b in v] for n, v in events.items() if n not in edges}
    seen, last, trace = {}, {}, []
    for t in range(round(ms * 10)):
        inputs = {n: t in v for n, v in edges.items()}
        inputs.update({n: any(a <= t < b for a, b in v) for n, v in levels.items()})
        now = {n: v(t / 10) if callable(v) else v for n, v in settings.items()}
        out = machine.step(t, **inputs, **now)
        trace.append(out)
        for n, v in out.items():
            if isinstance(v, bool):
                if v and not last.get(n):
                    seen.setdefault(n, []).append([t / 10, None])
                if not v and last.get(n):
                    seen[n][-1][1] = t / 10
        last = out
    return seen, trace


def clock(period, count, start=0):
    return [start + period * i for i in range(count)]


def rises(seen, name):
    return [a for a, b in seen.get(name, [])]


class Tempo(unittest.TestCase):
    def test_dial(self):
        for count in (4, 6):
            old, path = None, []
            for i in range(2001):
                old = r.zone(i / 2000, count, old)
                path.append(old)
            self.assertEqual(path, sorted(path))
            self.assertEqual(set(path), set(range(count)))
        noise = Random(1)                       # a pot parked on a border must not flicker
        old, states = r.zone(.5, 6), set()
        for _ in range(2000):
            old = r.zone(.5 + noise.uniform(-.015, .015), 6, old)
            states.add(old)
        self.assertEqual(len(states), 1)
        self.assertGreater(len({r.zone(.5 + noise.uniform(-.015, .015), 6) for _ in range(2000)}), 1)

    def test_count(self):
        c = r.Clock()
        for t in range(30000):
            c.step(t, t % 5000 == 0 and t <= 15000)
            self.assertEqual(c.running, 5000 <= t <= 15000 + 2.5 * 5000)
            if c.running:
                self.assertLess(c.phase, c.count + 1)
        c = r.Clock()                           # one missing edge does not stop the grid
        for t in range(26000):
            c.step(t, t in (0, 5000, 10000, 20000, 25000))
            self.assertTrue(c.running or t < 5000)
        self.assertEqual(c.period, 5000)

    def test_reset_beside_a_clock(self):
        for reset, count in ((9990, 0), (10000, 0), (10050, 0), (10051, -1)):
            c = r.Clock()
            for t in range(10060):
                c.step(t, t % 5000 == 0, t == reset)
            self.assertEqual(c.count, count, reset)


class Pull(unittest.TestCase):
    """P161, clock 500 ms."""

    def one(self, gates, ms=3000, clk=None, **k):
        pitch = k.pop("lead", False)
        return run(r.GridPull(pitch), ms, dict(gate=gates, clk=clk or clock(500, 6)), **k)[0]

    def test_length_kept(self):
        for pull, start in ((0, 1130), (.5, 1315), (1, 1500)):
            seen = self.one([(1130, 1203)], pull=pull)
            self.assertAlmostEqual(seen["OUT"][0][0], start, delta=.11)
            self.assertAlmostEqual(seen["OUT"][0][1] - seen["OUT"][0][0], 73, delta=.01)
            self.assertEqual("WAIT" in seen, pull > 0)

    def test_exact_line_and_late_player(self):
        for start, out in ((1000, 1000), (1000.1, 1000.1), (1005, 1005), (1005.2, 1500), (1499.9, 1500)):
            self.assertAlmostEqual(self.one([(start, start + 20)])["OUT"][0][0], out, delta=.11)

    def test_second_gate(self):
        gates = [(1100, 1140), (1300, 1390)]
        keep, drop = (self.one(gates, div=2, drop=d) for d in (False, True))
        self.assertEqual(rises(keep, "OUT"), [1250, 1500])
        self.assertEqual(self.one([(1100, 1140), (1200, 1220)], drop=True)["OUT"], [[1500, 1540]])
        self.assertEqual(self.one([(1100, 1140), (1200, 1220)])["OUT"], [[1500, 1540], [2000, 2020]])
        self.assertEqual(rises(drop, "OUT"), [1250, 1500])

    def test_queue_is_bounded(self):
        m = r.GridPull()
        seen, _ = run(m, 4500, dict(gate=[(1010 + 20 * i, 1020 + 20 * i) for i in range(9)], clk=clock(500, 9)))
        self.assertEqual(rises(seen, "OUT"), [1500, 2000, 2500, 3000])
        self.assertEqual(m.lost, 5)

    def test_missing_clock(self):
        # The last edge comes at 1000. Everything is released 2.5 periods later with its spacing.
        seen = self.one([(1100, 1140), (1300, 1310)], ms=3000, clk=clock(500, 3))
        self.assertAlmostEqual(seen["OUT"][0][0], 2250.1, delta=.11)
        self.assertAlmostEqual(seen["OUT"][1][0] - seen["OUT"][0][0], 200, delta=.11)
        self.assertEqual(self.one([(700, 720)], clk=[0], ms=1000)["OUT"], [[700, 720]])

    def test_tempo_change(self):
        early = self.one([(1100, 1120)], clk=[0, 500, 1000, 1400, 1800])
        late = self.one([(1100, 1120)], clk=[0, 500, 1000, 1600, 2200])
        self.assertEqual((rises(early, "OUT"), rises(late, "OUT")), ([1400], [1600]))

    def test_reset(self):
        m = r.GridPull()
        seen, _ = run(m, 3600, dict(gate=[(1100, 1120), (1700, 1720)], clk=clock(500, 8), reset=[1200]), div=.25)
        self.assertEqual(rises(seen, "OUT"), [3500])

    def test_live_pull(self):
        seen = self.one([(1100, 1120)], pull=lambda ms: 1 if ms < 1300 else 0)
        self.assertAlmostEqual(seen["OUT"][0][0], 1300, delta=.11)

    def test_overlap_keeps_an_edge(self):
        seen = self.one([(1100, 1700), (1720, 1800)])
        self.assertEqual(seen["OUT"], [[1500, 2000], [2001, 2081]])

    def test_pitch(self):
        line = lambda ms: 1. if ms < 1100.6 else 2. if ms < 1300 else 3.
        seen, trace = run(r.GridPull(True), 2100, dict(gate=[(1100, 1140), (1300, 1340)], clk=clock(500, 5)), pitch=line)
        self.assertEqual(rises(seen, "OUT"), [1501, 2001])
        self.assertEqual([round(b) for a, b in seen["WAIT"]], [2000])
        self.assertEqual([trace[t]["HELD"] for t in (14990, 15000, 19990, 20000)], [0, 2, 2, 3])
        seen, _ = run(r.GridPull(True), 2100, dict(gate=[(1000, 1040)], clk=clock(500, 5)), pitch=line)
        self.assertEqual(rises(seen, "OUT"), [1002])
        self.assertNotIn("WAIT", seen)


class Cases(unittest.TestCase):
    """The criteria written in studies.py, replayed on the reference model."""

    def test_tempo_step(self):
        edges = clock(500, 5) + clock(550, 5, 2550)
        gates = [(t + 10, t + 40) for t in edges[2:-1]] + [(t + 137.5 * k - 10, t + 137.5 * k) for t in (2000, 2550) for k in (1, 2, 3)]
        seen, _ = run(r.GridPull(), 4700, dict(gate=sorted(gates), clk=edges), div=4)
        first = [t for t in rises(seen, "OUT") if 2000 < t <= 2550]
        for t in first:
            self.assertLess(min(abs(t - 2000 - 137.5 * k) for k in range(5)), 37.6)
        for t in (t for t in rises(seen, "OUT") if t > 2690):
            self.assertLess(min(abs(t - 2550 - 137.5 * k) for k in range(20)), .2)

    def test_queue_and_switch(self):
        gates = [(1010 + 50 * i, 1030 + 50 * i) for i in range(8)]
        for drop, count in ((False, 4), (True, 1), (lambda ms: ms > 1130, 3)):
            seen, _ = run(r.GridPull(), 4000, dict(gate=gates, clk=clock(500, 9)), drop=drop)
            self.assertEqual(len(seen["OUT"]), count)
            self.assertTrue(all(round(b - a, 1) == 20 for a, b in seen["OUT"]))

    def test_swing_voltage(self):
        wave = lambda ms: .625 + .25 * sin(2 * pi * .007 * ms)
        seen, _ = run(r.SwungCatch(), 10100, dict(clk=clock(250, 41)), swing=wave, div=8)
        grid = [t for t in rises(seen, "GRID") if 249 < t < 9999]
        self.assertEqual(len(grid), 8 * 39)
        self.assertGreater(min(b - a for a, b in zip(grid, grid[1:])), 10)

    def test_late_window(self):
        for line, gap in ((1000, 375), (1375, 125)):
            for late in range(1, gap, 4):
                seen, _ = run(r.SwungCatch(), 1600, dict(hit=[line + late], clk=clock(500, 4)), swing=.75, drop=True)
                out, miss = rises(seen, "OUT"), rises(seen, "MISS")
                self.assertEqual((len(out), len(miss)), (0, 1) if 5 < late < gap / 4 else (1, 0), (line, late))

    def test_moving_loop(self):
        places = (.99, 4.5, 8., 8.3, 15.8)
        m, laps = r.TightLoop(), 9
        sweep = lambda ms: abs((ms / 500) % 2 - 1)
        seen, _ = run(m, 125 + 2000 * laps, dict(hit=[2125 + 125 * x for x in places], clk=clock(125, 2 + 16 * laps, 125)), tight=sweep)
        self.assertEqual(len(m.hits), 5)
        seen, _ = run(r.TightLoop(), 125 + 2000 * laps, dict(hit=[2125 + 125 * x for x in places], clk=clock(125, 2 + 16 * laps, 125)), tight=1)
        self.assertEqual({round(t / 125 - 1) % 16 for t in rises(seen, "PLAY") if t > 6200}, {0, 1, 5, 8})

    def test_added_hits(self):
        taps = [6000 + 125 * x for x in (3.1, 3.4, 3.6)] + [8000 + 125 * 3.41]
        for add, stored in ((True, 4), (False, 1)):
            m = r.TightLoop()
            seen, _ = run(m, 12100, dict(hit=[125 * 26] + taps, clk=clock(125, 97)), tight=1, add=add)
            self.assertEqual(len(m.hits), stored)
            later = [round(t / 125) % 16 for t in rises(seen, "PLAY") if 10100 < t < 12000]
            self.assertEqual(later, [3, 4, 10] if add else [10])
            self.assertEqual(len([t for t in rises(seen, "PLAY") if 6300 < t < 6470]), 3 if add else 0)

    def test_ratio_rests_before_the_beat(self):
        seen, trace = run(r.RatioLock(), 9000, dict(clk=clock(500, 18)), rate=lambda ms: 1 + ms / 2500, catch=.08)
        beats = [round(t * 10) for t in rises(seen, "BEAT") if t > 1100]
        moved = [i for i in range(11000, len(trace)) if trace[i]["RATIO"] != trace[i - 1]["RATIO"]]
        self.assertGreater(len(moved), 5)
        for i in moved:
            self.assertTrue(any(7 <= b - i <= 14 for b in beats) or i > beats[-1], i)

    def test_time_to_close(self):
        slow = 0
        for start in range(3000, 3500, 50):
            seen, trace = run(r.RatioLock(), 6000, dict(clk=clock(500, 13)), rate=lambda ms: 2.1 if ms > start else 1.63, catch=.1)
            slow = max(slow, next(t for t, x in enumerate(trace) if x["TRUE"]) / 10 - start)
        self.assertLess(slow, 2.1 * 500)

    def test_ratio_walk(self):
        names, last = [], None
        m = r.RatioLock()
        for t in range(100000):
            m.step(t, t % 5000 == 0, rate=2., cv=-5 + t / 10000, catch=.1)
            if m.ratio and m.ratio != last:
                names.append(m.ratio)
                last = m.ratio
        self.assertEqual(names, list(r.RATIOS))

    def test_tie_borders(self):
        for second, cut, tie in ((300, 302, None), (499.8, 501.8, None), (500, 502, None), (500.2, 502, 502), (520, 520, 520)):
            for on, start in ((False, cut), (True, tie)):
                seen, _ = run(r.LengthRuler(), 1700, dict(gate=[(1000, 1200), (1000 + second, 1040 + second)], clk=clock(500, 4)), tie=on)
                found = rises(seen, "OUT")
                self.assertEqual(found, [1000] if start is None else [1000, 1000 + start], (second, on))

    def test_round_voltage(self):
        for at in (250, 450):
            seen, _ = run(r.LengthRuler(), 1700, dict(gate=[(1000, 1200)], clk=clock(500, 4)), turn=lambda ms: float(ms < 1000 + at))
            self.assertAlmostEqual(seen["OUT"][0][1], 1000 + at, delta=.11)
        for end, short in ((1999, False), (2000, False), (2800, True)):
            seen, _ = run(r.LengthRuler(), 3000, dict(gate=[(1000, end)], clk=clock(500, 7)), most=2)
            self.assertEqual(rises(seen, "SHORT"), [2000] if short else [])


class Swing(unittest.TestCase):
    """P162, clock 500 ms."""

    def go(self, hits, ms=3000, clk=None, **k):
        return run(r.SwungCatch(), ms, dict(hit=hits, clk=clk or clock(500, 6)), **k)[0]

    def test_grid(self):
        for swing, odd in ((.5, 250), (.6, 300), (.75, 375)):
            grid = rises(self.go([], swing=swing), "GRID")
            for i, t in enumerate(grid):
                self.assertAlmostEqual(t, 500 + 500 * (i // 2) + (odd if i % 2 else 0), delta=.11)
        slow = rises(self.go([], ms=2900, swing=.75, div=1), "GRID")
        self.assertEqual([round(t) for t in slow], [750, 1000, 1750, 2000, 2750])

    def test_hits(self):
        seen = self.go([1100, 1320, 1600, 1620], swing=.6)
        self.assertEqual([round(t) for t in rises(seen, "OUT")], [1300, 1500, 1800])
        on = self.go([1003], swing=.6)
        self.assertEqual(rises(on, "OUT"), [1003])
        both = self.go([990, 1003], swing=.6)   # the line is already taken
        self.assertEqual(rises(both, "OUT"), [1000])

    def test_drop(self):
        hits = [1020, 1100]
        late, drop = (self.go(hits, swing=.6, drop=d) for d in (False, True))
        self.assertEqual((rises(late, "OUT"), "MISS" in late), ([1300], False))
        self.assertEqual((rises(drop, "OUT"), rises(drop, "MISS")), ([1300], [1020]))
        self.assertEqual(rises(self.go([1074.9], swing=.6, drop=True), "MISS"), [1074.9])
        self.assertNotIn("MISS", self.go([1075], swing=.6, drop=True))

    def test_tempo_change(self):
        up = self.go([1100], swing=.75, clk=[0, 500, 1000, 1350, 1700, 2050])
        self.assertEqual(rises(up, "OUT"), [1350])              # the odd line at 1375 is skipped
        self.assertEqual(len([t for t in rises(up, "GRID") if 1000 <= t < 1400]), 2)
        down = self.go([1100], swing=.6, clk=[0, 500, 1000, 1700, 2400])
        self.assertEqual([round(t) for t in rises(down, "OUT")], [1300])
        moved = self.go([], ms=3000, swing=lambda ms: .5 if ms < 1260 else .75)
        gaps = [b - a for a, b in zip(rises(moved, "GRID"), rises(moved, "GRID")[1:])]
        self.assertGreater(min(gaps), 100)

    def test_width_and_silence(self):
        seen = self.go([1100, 1300, 1550], width=2500, swing=.5)
        self.assertTrue(all(b - a <= 248.1 for a, b in seen["OUT"]))
        self.assertEqual(len(seen["OUT"]), 3)
        self.assertEqual(rises(self.go([300, 1700], clk=[0], ms=2000), "OUT"), [300, 1700])


class Loop(unittest.TestCase):
    """P163, clock 125 ms, one bar is 2 s."""

    def go(self, hits, bars=1, laps=3, **k):
        extra = {n: k.pop(n) for n in ("clear", "reset", "clk") if n in k}
        m = r.TightLoop()
        ms = 125 + 2000 * bars * laps
        seen, _ = run(m, ms, dict(dict(hit=hits, clk=clock(125, 1 + 16 * bars * laps)), **extra), bars=bars, **k)
        return m, seen

    def test_both_directions(self):
        hits = [1000 + 40, 1500 - 40]                           # one late, one early
        for tight, places in ((0, (3040, 3460)), (.5, (3020, 3480)), (1, (3000, 3500))):
            _, seen = self.go(hits, tight=tight)
            found = [t for t in rises(seen, "PLAY") if 2500 <= t < 4000]
            for a, b in zip(found, places, strict=True):
                self.assertAlmostEqual(a, b, delta=.3)
        self.assertEqual(rises(self.go(hits, tight=1)[1], "PLAY")[:2], hits)       # heard as played

    def test_two_hits_one_line(self):
        hits = [1010, 1040, 1500]
        m, tight = self.go(hits, tight=1)
        self.assertEqual(len([t for t in rises(tight, "PLAY") if 2900 < t < 3200]), 1)
        self.assertEqual(len(m.hits), 3)                        # both stay stored
        _, free = self.go(hits, tight=0)
        self.assertEqual(len([t for t in rises(free, "PLAY") if 2900 < t < 3200]), 2)

    def test_halfway_and_loop_end(self):
        self.assertEqual((r.nearest(2.5), r.nearest(2.4999), r.nearest(3.5)), (3, 2, 4))
        _, seen = self.go([500, 1980], tight=1, laps=4)         # rounds to the next downbeat
        self.assertIn(4000, [round(t) for t in rises(seen, "PLAY")])
        self.assertEqual([round(t) for t in rises(seen, "DOWN")], [2000, 4000, 6000, 8000])

    def test_closed_after_one_pass(self):
        m, seen = self.go([300, 700, 2500, 2900], tight=0)
        self.assertEqual(len(m.hits), 2)
        m, _ = self.go([300, 700, 2500, 2900], tight=0, add=True)
        self.assertEqual(len(m.hits), 4)
        m, _ = self.go([300, 2305], tight=0, add=True)          # a repeat of the same hit
        self.assertEqual(len(m.hits), 1)

    def test_no_loss_while_moving(self):
        turn = lambda ms: (ms // 7 % 10) / 9
        _, seen = self.go([300, 710, 1040, 1460], tight=turn, laps=6)
        played = [t for t in rises(seen, "PLAY") if t > 2300]
        self.assertEqual(len(played), 4 * 5 - 1 + (played[-1] > 12000))

    def test_thin(self):
        hits = [250 + 125 * i for i in range(14)]
        count = []
        for thin in (0, .25, .5, .75, 1):
            _, seen = self.go(hits, tight=1, thin=thin, laps=4)
            count.append((len([t for t in rises(seen, "PLAY") if 4060 < t < 6060]),
                          len([t for t in rises(seen, "LOST") if 4060 < t < 6060])))
        self.assertEqual([sum(c) for c in count], [14] * 5)
        self.assertEqual([c[0] for c in count], [14, 11, 7, 4, 1])
        m, _ = self.go(hits, laps=2)
        lines = [r.nearest(h["at"]) for i in m.weak(.5) for h in m.hits if id(h) == i]
        self.assertTrue(all(r.strength(x) == 0 for x in lines))

    def test_clear_and_clock_loss(self):
        m, seen = self.go([300, 700, 2600], clear=[2600])
        self.assertEqual(len(m.hits), 1)                        # CLEAR first, then the hit counts
        m, seen = self.go([300, 700], clk=clock(125, 20) + clock(125, 20, 4000))
        self.assertFalse([t for t in rises(seen, "PLAY") if 2720 < t < 4124])
        full = r.TightLoop()
        full.size = 64
        for i in range(400):
            full.store(i * 64 / 400)
        self.assertEqual(len(full.hits), r.TightLoop.LIMIT)

    def test_reset(self):
        _, seen = self.go([250], tight=0, laps=4, reset=[2610])
        self.assertEqual([round(t) for t in rises(seen, "PLAY")][:3], [250, 2250, 2875])


class Lock(unittest.TestCase):
    """P164, clock 500 ms."""

    def go(self, ms=20000, clk=None, **k):
        reset = k.pop("reset", [])
        return run(r.RatioLock(), ms, dict(clk=clock(500, 60) if clk is None else clk, reset=reset), **k)

    def test_zones_do_not_touch(self):
        at = sorted(r.log2(p / q) for p, q in r.RATIOS.values())
        self.assertGreater(min(b - a for a, b in zip(at, at[1:])), 2 * (.19 + r.RatioLock.OUT_BAND))
        self.assertEqual(set(r.EVEN) & set(r.TRIPLE), set())
        self.assertEqual(set(r.EVEN) | set(r.TRIPLE), set(r.RATIOS))

    def test_every_ratio(self):
        for name, (p, q) in r.RATIOS.items():
            seen, trace = self.go(ms=16000, rate=2 * p / q * 1.05, catch=.1)
            self.assertTrue(trace[-1]["TRUE"], name)
            late = [t for t in rises(seen, "BEAT") if t > 8000]
            for a, b in zip(late, late[1:]):
                self.assertAlmostEqual(b - a, 500 * q / p, delta=.31)
            self.assertAlmostEqual(trace[-1]["RATIO"], 2 + r.log2(p / q), places=9)
            on = min(abs(t - 500 * round(t / 500)) for t in late)
            self.assertLess(on, 6, name)

    def test_no_double_beat(self):
        dice = Random(33)
        for i in range(12):
            start, rate = dice.uniform(3000, 5000), dice.choice((1.9, 2.1, 2.9, 1.42))
            seen, trace = self.go(ms=11000, rate=lambda ms: rate if ms > start else 1.63, catch=.1)
            beats = [t for t in rises(seen, "BEAT") if t > 600]
            shortest = 1000 / max(rate, 1.63) / 1.25 / 1.08
            self.assertGreater(min(b - a for a, b in zip(beats, beats[1:])), shortest)
            self.assertTrue(trace[-1]["TRUE"])

    def test_border(self):
        inside, outside = (self.go(ms=6000, rate=2 * 2 ** d, catch=.1)[1][-1]["TRUE"] for d in (.099, .101))
        self.assertEqual((inside, outside), (True, False))
        shaky = Random(4)
        _, trace = self.go(ms=8000, rate=lambda ms: 2 * 2 ** (.1 + shaky.uniform(-.004, .004)), catch=.1)
        self.assertLessEqual(sum(a["TRUE"] != b["TRUE"] for a, b in zip(trace, trace[1:])), 1)
        self.assertFalse(self.go(ms=5000, rate=2, catch=0)[1][-1]["TRUE"])

    def test_reset(self):
        seen, trace = self.go(ms=9000, rate=2.05, catch=.1, reset=[5200])
        self.assertEqual({trace[t]["RAMP"] for t in range(52010, 54990)}, {0})
        self.assertEqual([t for t in rises(seen, "BEAT") if 5100 < t < 5900], [5500])
        seen, _ = self.go(ms=3000, rate=2, clk=[], reset=[1230])
        self.assertAlmostEqual([t for t in rises(seen, "BEAT") if t > 1200][0], 1230, delta=.01)

    def test_free_run_and_choice(self):
        seen, trace = self.go(ms=5000, rate=4, clk=[])
        beats = rises(seen, "BEAT")
        self.assertAlmostEqual(beats[1] - beats[0], 250, delta=.2)
        self.assertFalse(any(x["TRUE"] for x in trace))
        self.assertFalse(self.go(ms=6000, rate=3, names=r.EVEN, catch=.1)[1][-1]["TRUE"])
        self.assertTrue(self.go(ms=6000, rate=3, names=r.TRIPLE, catch=.1)[1][-1]["TRUE"])

    def test_tempo_step(self):
        clk = clock(500, 10) + clock(450, 30, 4950)
        seen, trace = self.go(ms=15000, rate=2.1, catch=.19, clk=clk)
        self.assertTrue(trace[-1]["TRUE"])
        beats = [t for t in rises(seen, "BEAT") if t > 600]
        self.assertGreater(min(b - a for a, b in zip(beats, beats[1:])), 340)


class Ruler(unittest.TestCase):
    """P165, clock 500 ms."""

    def go(self, gates, ms=6000, clk=None, **k):
        return run(r.LengthRuler(), ms, dict(gate=gates, clk=clk or clock(500, 12)), **k)[0]

    def size(self, length, **k):
        seen = self.go([(1130, 1130 + length)], **k)
        return round(seen["OUT"][0][1] - seen["OUT"][0][0], 1), seen

    def test_rounding(self):
        for real, turn, out in ((200, 1, 500), (200, .5, 350), (200, 0, 200), (700, 1, 1000), (1000, 1, 1000),
                                (1030, 1, 1030), (1040, 1, 1500)):
            self.assertAlmostEqual(self.size(real, turn=turn)[0], out, delta=.11)
        _, seen = self.size(200)
        self.assertEqual(seen["EXTRA"], [[1330, 1630]])

    def test_limits(self):
        length, seen = self.size(1800, most=2)
        self.assertEqual((length, "SHORT" in seen), (1000, True))
        self.assertAlmostEqual(self.size(100, least=3)[0], 1500, delta=.11)
        for real in (100, 700, 1800):                           # MIN above MAX, MAX decides
            length, seen = self.size(real, least=4, most=1)
            self.assertAlmostEqual(length, 500, delta=.11)
            self.assertEqual("SHORT" in seen, real > 500)

    def test_new_gate_in_added_time(self):
        gates = [(1000, 1200), (1300, 1400)]
        self.assertEqual(self.go(gates)["OUT"], [[1000, 1300], [1302, 1800]])
        self.assertEqual(self.go(gates, tie=True)["OUT"], [[1000, 1500]])
        chain = [(1000 + 300 * i, 1250 + 300 * i) for i in range(6)]
        seen = self.go(chain, tie=True, most=2)
        self.assertEqual(seen["OUT"][0], [1000, 2000])
        self.assertEqual(rises(self.go([(1000, 1200), (1500, 1600)], tie=True), "OUT"), [1000])

    def test_no_clock(self):
        self.assertEqual(self.go([(700, 955)], clk=[0], turn=1, least=3, most=1)["OUT"], [[700, 955]])
        seen = self.go([(1100, 1200)], clk=clock(500, 3), least=8)
        self.assertAlmostEqual(seen["OUT"][0][1], 2250.1, delta=.11)

    def test_tempo_change(self):
        seen = self.go([(1100, 1200)], clk=[0, 500, 1000, 1400, 1800, 2200])
        self.assertAlmostEqual(seen["OUT"][0][1], 1480, delta=.2)


def read(name):
    return decode((ROOT / (name + ".json")).read_text(encoding="utf-8"))


def lonely(row, pins=""):
    """Nets that only one terminal of a locally drawn part carries. A misspelt net shows up here."""
    seen, own = Counter(), set()
    text = [pins]
    for need in row["population"]["needs"]:
        if "." in need["id"] and need["kind"] != "mate":
            continue
        ends = re.fullmatch(r"(.+?) to (.+?)(?: · .*)?", need["terminals"]) if need["kind"] == "passive" else None
        if ends:
            own |= set(ends.groups())
            seen.update(ends.groups())
        else:
            text.append(need["terminals"])
    text += [s["function"] for a in row["population"]["channels"] for s in a["used"]]
    words = Counter(re.findall(r"[+A-Za-z0-9-]+", " ".join(text)))
    return sorted(net for net in own if seen[net] + words[net] < 2)


class Records(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {x["key"]: x for x in read("records")}
        cls.plans, cls.front = read("recipes"), read("interfaces")
        cls.ids = {k: v for k, v in catalog()[1].items() if v["circuit_group"] == "C33"}

    def ohm(self, key, part):
        line = next(x for x in self.rows[key]["population"]["lines"] if part in x["instances"])
        number, unit = re.match(r"([\d.]+)([kM]?)", line["value_spec"]).groups()
        return float(number) * dict(k=1e3, M=1e6).get(unit, 1)

    def test_complete(self):
        self.assertEqual(list(self.rows), list(self.ids))
        self.assertEqual(read("digests"), {k: digest(x) for k, x in self.rows.items()})
        self.assertEqual(sum(len(x["controls"]) for x in self.rows.values()), CONTROLS)
        for key, row in self.rows.items():
            self.assertEqual([c["id"] for c in row["controls"]], self.ids[key]["controls"])
            for c, printed in zip(row["controls"], self.front[key], strict=True):
                self.assertTrue(all(printed[f] == v for f, v in c.items()))
                self.assertEqual((c["label"], c["states"]), (c["id"][1:], CONTACTS.get(c["id"][1:], [])))
                self.assertTrue(all(len(x) <= 7 for x in c["states"]))
            self.assertTrue(row["hold"] and row["tests"] == "NOT RUN")
            fuse = next(x for x in row["calculations"] if x["subject"] == "Fuse margin")
            self.assertGreater(fuse["result"], 40)

    def test_deltas_start_from_core(self):
        for study in {k[:4] for k in self.rows}:
            core = {n["id"] for n in self.rows[study + "-Core"]["population"]["needs"] if not n["id"].startswith(("mate", "front", "events"))}
            for v in "AB":
                mine = {n["id"] for n in self.rows[f"{study}-{v}"]["population"]["needs"]}
                self.assertLessEqual(core, mine)
                self.assertGreater(len(mine - core), 3)

    def test_text_is_not_reused(self):
        for i in range(6):
            texts = [case[i] for case in CASES.values()]
            self.assertEqual(len(set(texts)), 15)
        for study in {k[:4] for k in self.rows}:
            self.assertEqual(len({self.rows[f"{study}-{v}"]["diagram"]["blocks"][1]["behavior"] for v in ("Core", "A", "B")}), 3)

    def test_nets(self):
        for key, row in self.rows.items():
            page = (ROOT / (key + ".md")).read_text("utf-8")
            pins = re.search(r"Processor pins: (.+)", page)[1]
            self.assertEqual(lonely(row, pins), [], key)
            # A switch signal crosses the board plugs under its own name. An analog net must not use that name too.
            switches = {c["id"][1:] for c in row["controls"] if c["id"][0] == "t"}
            used = {end for n in row["population"]["needs"] for end in re.split(r" to | · ", str(n.get("terminals", "")))[:2]}
            self.assertFalse(switches & used, key)
        row = deepcopy(self.rows["P164-Core"])
        part = next(n for n in row["population"]["needs"] if n["id"] == "RAMPtwo")
        part["terminals"] = part["terminals"].replace("RAMPmid", "RAMPmitt")
        self.assertEqual(lonely(row, "RAMPpwm"), ["RAMPmitt"])

    def test_wrong_records(self):
        key = "P161-B"
        for damage, message in ((lambda x: x["population"]["links"].pop(), "connector"),
                                (lambda x: x["population"]["channels"][-1]["bypass"].clear(), "bypass"),
                                (lambda x: x["controls"].pop(), "front set"),
                                (lambda x: x["population"]["needs"].pop(), "ledger mismatch")):
            row = deepcopy(self.rows[key])
            damage(row)
            with self.assertRaisesRegex(ValueError, message):
                check_circuit(row, self.ids[key])
        plan = deepcopy(self.plans[key])
        plan["local"] = [x for x in plan["local"] if x["id"] != "HELDfast"]
        with self.assertRaises(ValueError):
            API["reconcile"](self.rows[key], plan)
        row = deepcopy(self.rows["P165-A"])
        row["controls"][-1]["states"] = ["TIE", "TIE"]
        with self.assertRaisesRegex(ValueError, "toggle meanings"):
            check_circuit(row, self.ids["P165-A"])

    def test_gate_levels(self):
        for key in self.rows:
            first = next(c["id"][1:] for c in self.rows[key]["controls"] if c["id"] in ("iGATE", "iHIT", "iCLK"))
            trip = 5 * self.ohm(key, "edgeFoot") / (self.ohm(key, "edgeTop") + self.ohm(key, "edgeFoot"))
            sense, hyst, pull = (self.ohm(key, first + x) for x in ("sense", "hyst", "pull"))
            rise = trip * (sense + hyst) / hyst
            fall = trip * (1 + sense / (hyst + pull)) - 3.2 * sense / (hyst + pull)
            self.assertAlmostEqual(rise, 1.833, delta=.001)
            self.assertAlmostEqual(fall, 1.515, delta=.001)
            out = next(c["id"][1:] for c in self.rows[key]["controls"] if c["id"] in ("oOUT", "oPLAY", "oBEAT"))
            gain = 1 + self.ohm(key, out + "gain") / self.ohm(key, out + "foot")
            self.assertAlmostEqual(3.2 * gain, 4.96, delta=.001)
            self.assertGreater(3.1 * 1.539 * 1e5 / 101.5e3, 4.6)
            self.assertLess(120e-6 * self.ohm(key, out + "idle"), .8)

    def test_pitch_copy(self):
        key = "P161-B"
        r51 = [self.ohm(key, x) for x in ("armIn", "armRef", "armA", "armB")]
        code = lambda volts: (volts / r51[0] + 5 / r51[1]) / sum(1 / x for x in r51)
        four = 5 * sum(self.ohm(key, f"refLeg{i}") for i in range(1, 5)) / (self.ohm(key, "refTop") + sum(self.ohm(key, f"refLeg{i}") for i in range(1, 5)))
        self.assertAlmostEqual(four, 4)
        for pitch in (-2, 0, 7):
            self.assertAlmostEqual(code(pitch), (pitch + 5) / 4)
            self.assertTrue(0 < code(pitch) < four)
        back = self.ohm(key, "back")
        legs = sum(1 / x for x in (self.ohm(key, "legA"), self.ohm(key, "legB"), self.ohm(key, "legC") + self.ohm(key, "legD")))
        down = self.ohm(key, "downA") + self.ohm(key, "downB")
        held = lambda raw: raw * (1 + back * (legs + 1 / down)) - 5 * back / down
        self.assertAlmostEqual(held(0), -2.5)
        self.assertAlmostEqual(held(2.5), 7.5)
        # The loop: a poor DAC path and a poor measuring path still copy, because both readings share it.
        bad = lambda volts: round((code(volts) * 1.004 + .003) / four * 65536)
        actual = lambda word: held(word / 65536 * 2.5 * .999 - .0015) * 1.002
        for pitch in (-2, .5833, 3, 7):
            word = round((pitch + 2.5) / 10 * 65536)
            for _ in range(2):
                word += round((bad(pitch) - bad(actual(word))) * 4 / 65536 * 4 / 10 * 65536)
            self.assertLess(abs(actual(word) - pitch), .00035)
        error = next(x["result"] for x in self.rows[key]["calculations"] if x["subject"] == "HELD error in cents")
        self.assertLess(error, 3)

    def test_bipolar_scan(self):
        for key, n in (("P162-A", "S-CV"), ("P164-A", "R-CV"), ("P165-B", "R-CV")):
            g = {x: 1 / self.ohm(key, n + x) for x in ("feed", "bias", "guard", "half")}
            node = lambda volts: (volts * g["feed"] + 5 * (g["bias"] + g["guard"])) / sum(g.values())
            self.assertAlmostEqual(node(-5), 1 / 4.2)
            self.assertAlmostEqual(node(5), 11 / 4.2)
            self.assertLess((node(11.3) - 3.5) / (1 / g["feed"]), .001)

    def test_dac_reference_has_room(self):
        """SBAS793A p5: undivided the reference needs twice its voltage as supply, divided only once, plus 0.2 V under 3.3 V."""
        most, least = 2.5025, 2.4975
        for key, rail in (("P161-B", 3.1), ("P164-B", 5 * .999)):
            n = {x["subject"]: x["result"] for x in self.rows[key]["calculations"]}
            vdd = rail - self.ohm(key, "dacDamp") * 1.01 * .0026
            limit = vdd - (.2 if vdd < 3.3 else 0)
            self.assertGreater(limit - most, .3)
            self.assertLess(limit / 2, least)                    # the setting after reset is refused in both versions
            self.assertAlmostEqual(n["Lowest converter supply"], vdd, places=4)
            self.assertAlmostEqual(n["Reference limit undivided"], limit / 2, places=4)
            self.assertAlmostEqual(n["Reference margin"], limit - most, places=4)
        text = (ROOT / "engineering.md").read_text("utf-8")
        self.assertEqual(text.count("DAC register 4 = 0103h"), 2)
        self.assertEqual((0x0103 >> 8 & 1, 0x0103 & 1), (1, 1))  # REF-DIV, BUFF-A-GAIN

    def test_upper_position_is_the_name(self):
        up = {"DROP": "DROP", "LATE": "LATE", "OVER": "ADD", "TRIP": "TRIPLE", "TIE": "TIE"}
        text, found = (ROOT / "engineering.md").read_text("utf-8"), {}
        for key, row in self.rows.items():
            for c in (c for c in row["controls"] if c["id"][0] == "t"):
                top, low = c["states"]
                found[c["label"]] = top
                self.assertEqual((c["normal"], c["range"]), (top + " with the contact open", f"{top} or {low}"))
                self.assertIn(f"| {c['label']} on {key} | {top} | {low} |", text)
                switch = next(n for n in row["population"]["needs"] if n["id"] == f"sw{c['label']}.panel")
                self.assertIn("1 ground", switch["terminals"])
        self.assertEqual(found, up)

    def test_ratio_send(self):
        key = "P164-B"
        gain = 1 + self.ohm(key, "RATIOremote") / self.ohm(key, "RATIOfoot")
        self.assertEqual(gain, 2)
        for p, q in r.RATIOS.values():
            self.assertTrue(0 <= (2 + r.log2(p / q)) / gain < 2.4975)
        n = {x["subject"]: x["result"] for x in self.rows[key]["calculations"]}
        slow, quick, dt = self.ohm(key, "RATIOremote") * 1.05e-9, self.ohm(key, "rawR") * 1e-8, 1e-7
        half = state = t = 0
        while 4 - (half + state) > 1e-4:                         # jack = plus input, and plus input again through R and C
            half += (2 - half) * dt / quick
            state += (half - state) * dt / slow
            t += dt
        self.assertAlmostEqual(t * 1e3, n["RATIO settles"], delta=.01)
        self.assertLess(n["RATIO settles"], .6)

    def test_ratio_budget(self):
        numbers = {x["subject"]: x["result"] for x in self.rows["P164-B"]["calculations"]}
        self.assertLess(numbers["RATIO error in cents"], 3)
        self.assertGreater(numbers["Uncorrected error"] / .8333, 3)      # the two stored readings are needed
        self.assertAlmostEqual(numbers["RATIO at 3/2"], 2.58496, places=5)


if __name__ == "__main__":
    unittest.main()
