"""Run with python3 -B -m prototype.C32.test. Offline only: note decisions and circuit arithmetic."""
from copy import deepcopy
import json
from itertools import product
from random import Random
import unittest

from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from . import theory as t
from .build import API, ROOT
from .hardware import R as CODES, RANGE, pitch_error

KEYS = [t.Key(root, minor) for root in range(12) for minor in (False, True)]
OHM = {code: float(name.replace("37k4", "37.4k").replace("k5", ".5k").replace("k2", ".2k").replace("k7", ".7k")
                   .replace("R", "").replace("k", "e3").replace("M", "e6")) for name, code in CODES.items()}


def read(name):
    return json.loads((ROOT/(name+".json")).read_text("utf-8"))


ROWS = {r["key"]: r for r in read("records")}
PLANS = read("recipes")
IDS = {k: v for k, v in catalog()[1].items() if v["circuit_group"] == "C32"}


def solve(key, fixed, clamp=()):
    """DC node voltages of the fitted resistors, read from the terminals text. clamp: (net, low, high)."""
    parts = []
    for p in PLANS[key]["local"]:
        code = p["selection"]["order_code"]
        if p["need"]["kind"] == "passive" and code in OHM:
            parts.append((*p["need"]["terminals"].split(" to "), OHM[code]))
    v = {n: 0. for part in parts for n in part[:2]}
    v.update(fixed)
    for _ in range(4000):
        change = 0
        for net in v:
            if net in fixed:
                continue
            touching = [(b if a == net else a, r) for a, b, r in parts if net in (a, b)]
            new = sum(v[o]/r for o, r in touching)/sum(1/r for _, r in touching)
            for n, low, high in clamp:
                if n == net:
                    new = t.bound(new, low, high)
            change = max(change, abs(new-v[net]))
            v[net] = new
        if change < 1e-9:
            break
    return v


class Notes(unittest.TestCase):
    def test_nearest_against_search(self):
        for key in KEYS:
            notes = [key.pitch(d) for d in range(-28, 56)]
            self.assertEqual(notes, sorted(set(notes)))
            for i in range(-240, 721):
                x = i/10
                best = min(abs(n-x) for n in notes)
                self.assertEqual(key.pitch(key.nearest(x)), max(n for n in notes if abs(abs(n-x)-best) < 1e-9))

    def test_ties_go_up(self):
        major = t.Key()
        self.assertEqual([major.pitch(major.nearest(x)) for x in (1, 4.5, 11.5, -.5, 60)], [2, 5, 12, 0, 60])
        self.assertEqual(t.Key(0, True).pitch(t.Key(0, True).nearest(4)), 5)

    def test_slow_noisy_border(self):
        """±9 mV of noise on a 20 s ramp: one change per scale note with memory, a flutter without."""
        rng, key = Random(32), t.Key()
        kept = bare = 0
        held = last = 0
        for i in range(20001):
            x = i/20000*12+rng.uniform(-.108, .108)
            new = key.track(x, held)
            kept, held = kept+(new != held), new
            now = key.nearest(x)
            bare, last = bare+(now != last), now
        self.assertEqual(kept, 7)
        self.assertGreater(bare, 100)

    def test_dial_zones(self):
        self.assertEqual([t.zone(x, 12) for x in (-1, 0, .0832, .0834, .999, 1, 2)], [0, 0, 0, 1, 11, 11, 11])
        for border in range(1, 12):
            self.assertEqual(t.zone(border/12+.008, 12, border-1), border-1)
            self.assertEqual(t.zone(border/12-.008, 12, border), border)
            self.assertEqual(t.zone(border/12+.009, 12, border-1), border)
        self.assertEqual({t.zone(i/8, 9)-4 for i in range(9)}, set(range(-4, 5)))
        self.assertEqual(t.zone(.5, 9)-4, 0)


class Slope(unittest.TestCase):
    def test_runs_leave_nothing_out(self):
        for key in KEYS:
            r = t.Runner(key, 0)
            start = r.now
            r.listen(36)
            heard = [start]
            while (n := r.step()):
                heard.append(n[0])
            scale = [key.pitch(d) for d in range(-7, 35)]
            self.assertEqual(heard, [n for n in scale if start <= n <= heard[-1]])
            self.assertEqual(heard[-1], key.pitch(key.nearest(36)))

    def test_turn_and_overfill(self):
        r = t.Runner(t.Key(), 0)
        r.listen(36)
        self.assertEqual(len(r.path()), 21)
        r.step(), r.step()
        r.listen(0)
        self.assertEqual(len(r.path()), 19+21)
        turns = 0
        while (n := r.step()):
            turns += n[1]
        self.assertEqual((turns, r.now), (1, 0))
        r.listen(60)
        self.assertEqual(len(r.path()), 35)
        for _ in range(3):
            r.step()
        r.listen(0)
        self.assertEqual(r.path(), [4, 2, 0])

    def test_random_input(self):
        rng = Random(156)
        for key in KEYS[::5]:
            r, x = t.Runner(key, 0), 0.
            notes = {key.pitch(d) for d in range(-30, 60)}
            for _ in range(4000):
                x = t.bound(x+rng.gauss(0, 4), -40, 80)
                r.listen(x)
                self.assertLessEqual(len(r.path()), r.LIMIT)
                if rng.random() < .3 and (n := r.step()):
                    self.assertIn(n[0], notes)
                    self.assertTrue(-24 <= n[0] <= 61)
            while r.step():
                pass
            self.assertEqual(r.now, key.pitch(r.seen))

    def test_key_change(self):
        r = t.Runner(t.Key(), 16)
        self.assertIsNone(r.step())
        r.rekey(t.Key(0, True), 16)
        self.assertEqual([n[0] for n in iter(r.step, None)], [17])
        longest = 0
        for key in KEYS:
            r = t.Runner(key, -24)
            r.listen(60)
            longest = max(longest, len(r.path()))
        self.assertEqual(longest, 49)


class Walk(unittest.TestCase):
    def test_every_step_is_legal(self):
        for leap, home, pos in product(range(8), (0, .3, 1), range(-14, 15)):
            for i in range(101):
                new = t.walk(pos, leap, home, i/100)
                self.assertTrue(-14 <= new <= 14)
                self.assertLessEqual(abs(new-pos), leap)
        for pos in range(1, 15):
            self.assertTrue(all(0 <= t.walk(pos, 7, 1, i/100) < pos for i in range(101)))

    def test_known_tune(self):
        w, rng = t.Walker(), Random(157)
        tune = [w.clock(3, .5, rng.random())[0] for _ in range(12)]
        w, rng = t.Walker(), Random(157)
        self.assertEqual(tune, [w.clock(3, .5, rng.random())[0] for _ in range(12)])
        self.assertEqual(tune[0], 0)
        self.assertTrue(all(b != a for a, b in zip(tune, tune[1:])))

    def test_home_moves_the_centre(self):
        share = [t.settled(3, h, grid=840)[t.EDGE] for h in (0, .5, 1)]
        for got, want in zip(share, (.0357, .160, .422)):
            self.assertAlmostEqual(got, want, places=3)
        rng, w, roots = Random(5), t.Walker(), 0
        for _ in range(8000):
            roots += w.clock(3, 1, rng.random())[0] == 0
        self.assertAlmostEqual(roots/8000, .422, delta=.02)

    def test_source_and_repeat(self):
        self.assertEqual([t.walk(0, 7, 0, v/5) for v in (0, 2.49, 2.5, 5)], [-7, -1, 1, 7])
        w, same = t.Walker(), 0
        for i in range(400):
            same += w.clock(4, .5, .9, 1, .5)[1]
        self.assertEqual(same, 399)
        w.armed = True
        w.pos = 5
        self.assertEqual(w.clock(4, 0, .9, 1, .5), (0, False))
        self.assertEqual(w.clock(0, 0, .9), (0, True))


class Stamp(unittest.TestCase):
    def stamp(self, notes, length=None):
        p = t.Phrase()
        for x in notes:
            p.clock(t.Key(), length or len(notes), 0, True, x)
        return p

    def test_degrees_survive_the_key(self):
        p = self.stamp((0, 2, 4, 7))
        slots = list(p.slots)
        self.assertEqual([p.clock(t.Key(9, True), 4, 0)[0] for _ in range(4)], [9, 11, 12, 16])
        self.assertEqual([p.clock(t.Key(), 4, 2)[0] for _ in range(4)], [4, 5, 7, 11])
        self.assertEqual(p.slots, slots)
        # Moving by semitones instead would leave the scale.
        self.assertNotIn(4+2, {t.Key().pitch(d) for d in range(7)})

    def test_reset_length_reverse(self):
        p = t.Phrase()
        self.assertEqual(p.clock(t.Key(), 5, 0), (None, True))
        seen = [1]
        for back in (0, 0, 1, 1, 1, 1, 1):
            p.clock(t.Key(), 5, 0, back=back)
            seen.append(p.at+1)
        self.assertEqual(seen, [1, 2, 3, 2, 1, 5, 4, 3])
        for back, slot in ((False, 1), (True, 5)):
            p.armed = True
            self.assertTrue(p.clock(t.Key(), 5, 0, back=back)[1])
            self.assertEqual(p.at+1, slot)
        p.at = 4
        p.clock(t.Key(), 2, 0)
        self.assertEqual(p.at, 0)

    def test_output_ends(self):
        for name, moves in (("P158", range(8)), ("P158-B", range(-7, 15))):
            low, high = RANGE[name]
            for key, move in product(KEYS, moves):
                p = t.Phrase()
                for x in (0, 60):
                    out = p.clock(key, 2, t.bound(move, -7, 7), True, x)[0]/12
                    self.assertTrue(low-1e-9 <= out <= high, (name, move, out))


class Decorated(unittest.TestCase):
    def test_count_and_landing(self):
        self.assertEqual([len(t.ornament(3, n, True)) for n in (0, 1, 3, 8)], [1, 3, 7, 17])
        for n, above in product(range(9), (False, True)):
            line = t.ornament(3, n, above)
            self.assertEqual((line[0], line[-1]), (3, 3))
            self.assertEqual(set(line)-{3}, {4 if above else 2} if n else set())

    def test_swell(self):
        for s, total in ((0, 1000), (.5, 725.445), (1, 553.056)):
            self.assertAlmostEqual(t.beats(9, 8, s)[-1], total, places=2)
        gaps = [b-a for a, b in zip(t.beats(17, 30, 1), t.beats(17, 30, 1)[1:])]
        self.assertEqual(gaps, sorted(gaps, reverse=True))
        self.assertAlmostEqual(gaps[0]/gaps[-1], 4)
        # Move OUT, wait 1.5 ms, pulse, rest 1 ms.
        self.assertGreater(min(gaps), 1.5+5+1)
        self.assertEqual(t.beats(1, 8, 1), [0])

    def test_neighbour_range(self):
        out = [key.pitch(key.nearest(x)+s)/12 for key in KEYS for x in (0, 60) for s in (-1, 1)]
        self.assertTrue(RANGE["P159"][0] <= min(out) < 0 and 5 < max(out) <= RANGE["P159"][1])


class Repeats(unittest.TestCase):
    def test_fold(self):
        for key in KEYS:
            lo, hi = t.limits(key)
            self.assertTrue(-24 <= key.pitch(lo) and key.pitch(hi) <= 84)
            self.assertTrue(key.pitch(lo-1) < -24 and key.pitch(hi+1) > 84)
            for u in range(-150, 150):
                self.assertTrue(lo <= t.fold(u, lo, hi) <= hi)
                self.assertEqual(abs(t.fold(u+1, lo, hi)-t.fold(u, lo, hi)), 1)

    def test_tail(self):
        rung = [p for _, p, _ in t.tail(t.Key(), 28, 4, 8)]
        self.assertEqual(rung, [48, 55, 62, 69, 76, 83, 79, 72, 65])
        self.assertEqual(t.tail(t.Key(), 0, 2, 0), [(0, 0, False)])
        self.assertEqual([last for *_, last in t.tail(t.Key(), 0, 0, 3)], [False, False, False, True])

    def test_one_voice_and_kill(self):
        e, key = t.Echo(), t.Key()
        e.note(0, 0)
        for now in (250, 500, 750):
            self.assertEqual(e.due(250, 8), now)
            e.repeat(key, now, 4, 8)
        e.note(800, 7)
        self.assertEqual(e.due(250, 8), 1050)
        self.assertEqual(e.repeat(key, 1050, 4, 8)[0], key.pitch(11))
        e.kill()
        self.assertIsNone(e.due(250, 8))
        # New key: the running staircase continues from its degree.
        e.note(0, 0)
        self.assertEqual(e.repeat(t.Key(2, True), 250, 2, 8)[0], 5)

    def test_clock_ratio(self):
        self.assertEqual([round(t.clocked(500, (i+.5)/8)) for i in range(8)], [125, 167, 250, 333, 375, 500, 750, 1000])
        self.assertEqual((t.clocked(5, 0), t.clocked(9000, 1)), (10, 8000))


class Plug(unittest.TestCase):
    def test_probe(self):
        rng = Random(16)
        sent = [rng.random() < .5 for _ in range(16)]
        self.assertTrue(t.unplugged(sent, sent))
        for cable in ([False]*16, [True]*16, [not b for b in sent], sent[1:]+[not sent[0]], sent[:15]):
            self.assertFalse(t.unplugged(sent, cable))
        found = sum(t.unplugged(sent, [rng.random() < .5 for _ in range(16)]) for _ in range(20000))
        self.assertLessEqual(found, 2)

    def test_probe_level_passes_the_comparator(self):
        v = solve("P159-Core", dict(GND=0, PROBE=3.2, TRIGQ=0, **{"3V2": 3.208}), ())
        # The probe reaches the tip through TN, its own 10 kΩ and the 100 kΩ load and arm.
        tip = 3.2*(1/10)/(1/10+1/100+1/1100)
        self.assertGreater(tip, 1.77+.2)
        self.assertAlmostEqual(v["TRIP"], 1.604, places=3)


class Nets(unittest.TestCase):
    def test_event_levels(self):
        for q, border in ((0, 1.7644), (3.208, 1.4452)):
            for offset, above in ((-.01, False), (.01, True)):
                v = solve("P157-Core", dict(GND=0, CLKtip=border+offset, CLKQ=q, RESETtip=0, RESETQ=0, **{"3V2": 3.208}))
                self.assertEqual(v["CLKplus"] > v["TRIP"], above)

    def test_converter_pins(self):
        rail = {"3V2": 3.208, "GND": 0}
        for buf, want in ((0, 0), (5, 2.5), (5.0833, 2.5417)):
            self.assertAlmostEqual(solve("P160-Core", dict(rail, INbuf=buf))["INadc"], want, places=3)
        seen = [solve("P158-B", dict(rail, **{"M-CVbuf": v}))["M-CVadc"] for v in (-5, 0, 5)]
        for got, want in zip(seen, (.2832, 1.2832, 2.2832)):
            self.assertAlmostEqual(got, want, places=3)
        for v in (-12, 12):
            free = solve("P158-B", dict(rail, **{"M-CVbuf": v}))["M-CVadc"]
            self.assertTrue(-1.13 < free < 3.7)
            current = abs(v-t.bound(free, -.3, 3.5))/20e3
            self.assertLess(current, .001)

    def test_output_law(self):
        ratio = next(p for p in PLANS["P156-Core"]["local"] if p["id"] == "ratio")["need"]["terminals"]
        ends = dict(x.strip().split(" ", 1) for x in ratio.split(","))
        pairs = [{ends[str(a)], ends[str(9-a)]} for a in range(1, 5)]
        self.assertEqual(pairs, [{"OUTtip", "MINUS"}, {"GND", "MINUS"}, {"GND", "MINUS"}, {"VREF", "MINUS"}])

        def out(d, arms=(1, 1, 1, 1), ref=2.5):
            f, a, b, c = arms
            return d+f*(d/a+d/b+(d-ref)/c)
        self.assertEqual([out(d) for d in (0, .625, 2.5)], [-2.5, 0, 7.5])
        # Swapping VREF with a ground arm is the same circuit, swapping it with feedback is not.
        self.assertNotAlmostEqual(out(1, (1, 1, 1, .5)), out(1))
        for low, high in RANGE.values():
            self.assertTrue(-2.4 < low < high < 7.4)

    def test_pitch_budget_can_fail(self):
        for low, high in RANGE.values():
            self.assertLess(sum(pitch_error(low, high).values())*1.2, 3)
        self.assertGreater(sum(pitch_error(-2, 7, kelvin=20).values())*1.2, 3)
        # Four loose 25 ppm/K resistors instead of the array.
        e = pitch_error(-2, 7)
        self.assertGreater((sum(e.values())+4*e["array tracking, 5 ppm/K each"])*1.2, 3)

    def test_gate_level(self):
        v = solve("P156-Core", dict(GND=0, HIT=3.208))
        self.assertAlmostEqual(v["HITdiv"]*2, 5.0624, places=3)
        self.assertEqual(solve("P156-Core", dict(GND=0, HIT=0))["HITdiv"], 0)


class Records(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(list(ROWS), list(IDS))
        self.assertEqual(read("digests"), {k: digest(r) for k, r in ROWS.items()})
        for key, row in ROWS.items():
            check_circuit(row, IDS[key])
            API["reconcile"](row, PLANS[key])
            self.assertEqual([c["id"] for c in row["controls"]], IDS[key]["controls"])
            self.assertIn("12 zones", next(c["range"] for c in row["controls"] if c["id"] == "kROOT"))
            cents = next(m["result"] for m in row["calculations"] if m["subject"] == "Pitch error in cents")
            self.assertLessEqual(cents, 3)

    def test_passives_name_two_nets(self):
        for key, plan in PLANS.items():
            named = " ".join(p["need"]["terminals"] for p in plan["local"])
            named += json.dumps([c for p in plan["local"] for c in p.get("allocation", {}).get("used", [])])
            named += " ".join(e["signal"] for e in ROWS[key]["diagram"]["edges"])
            for p in plan["local"]:
                if p["need"]["kind"] != "passive":
                    continue
                a, b = p["need"]["terminals"].split(" to ")
                self.assertNotEqual(a, b)
                for net in (a, b):
                    self.assertNotIn(" ", net)
                    if not net.startswith("GP"):
                        self.assertGreater(named.count(net), 1, (key, net))

    def test_versions_differ_from_core(self):
        for key, row in ROWS.items():
            if key.endswith("Core"):
                continue
            core = ROWS[key[:4]+"-Core"]
            for field in ("patch",):
                self.assertNotEqual(row[field], core[field])
            self.assertNotEqual(row["experiment"], core["experiment"])
            self.assertNotEqual(row["behavior"], core["behavior"])
        for field in ("risk", "procedure", "criterion"):
            self.assertEqual(len({r["experiment"][field] for r in ROWS.values()}), 15)

    def test_damaged_records_fail(self):
        key = "P160-A"
        for damage, words in ((lambda r: r["population"]["links"].pop(), "connector"),
                              (lambda r: r["population"]["channels"][-1]["bypass"].clear(), "bypass"),
                              (lambda r: r["controls"].pop(), "")):
            row = deepcopy(ROWS[key])
            damage(row)
            with self.assertRaisesRegex(ValueError, words):
                check_circuit(row, IDS[key])
        plan = deepcopy(PLANS[key])
        plan["local"] = [p for p in plan["local"] if p["id"] != "ratio"]
        with self.assertRaises(ValueError):
            API["reconcile"](ROWS[key], plan)


if __name__ == "__main__":
    unittest.main()
