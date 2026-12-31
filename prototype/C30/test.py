"""Offline checks of the note decisions, the sums and the generated files. No hardware."""
import csv
from copy import deepcopy
from fractions import Fraction
from itertools import permutations, product
from math import pi, sin
from random import Random
import re
import unittest

from prototype.C01.parts import API
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, decode, digest

from . import notes as n
from . import sums
from .build import ROOT
from .studies import STUDIES, VERSIONS
from .surface import STATES


def read(name):
    return decode((ROOT / (name + ".json")).read_text(encoding="utf-8"))


def pulses(moves):
    """Start times of a list of low and high samples."""
    return [i for i, m in enumerate(moves) if m and (i == 0 or not moves[i - 1])]


def play(choose, line):
    """Run the note machine over one voltage per millisecond."""
    machine, out, move = n.Machine(), [], []
    for x in line:
        note, m = machine.tick(lambda p: choose(x, p))
        out.append(note)
        move.append(m)
    return out, pulses(move)


def keeper(shape, seconds, **setting):
    k = n.Keeper(**setting)
    return [k.sample(shape(i / k.FS)) for i in range(int(seconds * k.FS))]


class Common(unittest.TestCase):
    major = n.spread(n.MAJOR)

    def choose(self, x, p):
        return n.nearest(self.major, x, p)

    def test_borders_and_ties(self):
        # E and F are 100 cents apart, C and D 200.
        self.assertEqual(n.nearest(self.major, 450), 400)
        self.assertEqual(n.nearest(self.major, 450, 500), 500)
        self.assertEqual(n.nearest(self.major, 460, 400), 400)
        self.assertEqual(n.nearest(self.major, 460.01, 400), 500)
        self.assertEqual(n.nearest(self.major, 110, 0), 0)
        self.assertEqual(n.nearest(self.major, 110.01, 0), 200)

    def test_extremes(self):
        for x in (-14400, -1, 0):
            self.assertEqual(n.nearest(self.major, x), 0)
        for x in (6000, 6001, 14400):
            self.assertEqual(n.nearest(self.major, x), 6000)
        self.assertEqual(n.nearest(n.spread(n.MAJOR, 1), -500), 0)  # D flat major holds C
        self.assertEqual(n.nearest(n.spread((0,), 7), 0), 700)

    def test_slow_noise(self):
        # 0.1 cent per ms with ±9 cents of noise: up and down give each note once.
        rnd = Random(30)
        line = [min(i, 24000 - i) / 10 + rnd.uniform(-9, 9) for i in range(24001)]
        out, moves = play(self.choose, line)
        self.assertEqual(len(moves), 14)
        # Without hysteresis the same line chatters, so this test can fail.
        _, bad = play(lambda x, p: n.nearest(self.major, x, p, 0), line)
        self.assertGreater(len(bad), 40)

    def test_order_and_rate(self):
        out, moves = play(self.choose, [0] * 20 + [700] * 20)
        change = next(i for i, y in enumerate(out) if y == 700)
        self.assertEqual((change, moves), (21, [change + 2]))
        _, moves = play(self.choose, [700 * (i % 2) for i in range(200)])
        self.assertEqual(moves, [])  # never two equal decisions
        _, moves = play(self.choose, [700 * (i // 3 % 2) for i in range(1000)])
        self.assertGreaterEqual(min(b - a for a, b in zip(moves, moves[1:])), 5)

    def test_start_is_silent(self):
        out, moves = play(self.choose, [1234] * 50)
        self.assertEqual((out[0], out[1], moves), (None, 1200, []))

    def test_root_change(self):
        # C major to D flat major while E sounds: E is no longer allowed, one MOVE.
        line = [0] * 30 + [1] * 30
        targets = [n.spread(n.MAJOR, r) for r in (0, 1)]
        out, moves = play(lambda r, p: n.nearest(targets[r], 400, p), line)
        self.assertEqual((out[29], out[-1], len(moves)), (400, 300, 1))
        # G sounds in C major and in G major, so nothing happens.
        out, moves = play(lambda r, p: n.nearest(n.spread(n.MAJOR, 7 * r), 700, p), line)
        self.assertEqual((set(out[1:]), moves), ({700}, []))

    def test_wrong_reading(self):
        # ±25 cents of converter error never reach the neighbour semitone.
        every = n.spread(range(12))
        for note in range(0, 6001, 100):
            for e in (-25, 25):
                self.assertEqual(n.nearest(every, note + e), note)
                for before in (note - 100, note + 100):
                    if 0 <= before <= 6000:
                        self.assertEqual(n.nearest(every, note + e, before), note)
        self.assertEqual(sums.border_margin(), 40)

    def test_dial_zones(self):
        z = [n.zone(i / 1200, 12) for i in range(1201)]
        self.assertEqual((z[0], z[-1], sorted(set(z))), (0, 11, list(range(12))))
        self.assertEqual(n.zone(1 / 12 + .011, 12, 0), 0)
        self.assertEqual(n.zone(1 / 12 + .013, 12, 0), 1)
        self.assertEqual(n.zone(.5, 5, 9), 2)


class Fade(unittest.TestCase):
    def test_ends_and_single_steps(self):
        sizes = set()
        for a, b in permutations(range(8), 2):
            steps = n.path(n.SCALES[a][1], n.SCALES[b][1])
            self.assertEqual(steps[0], set(n.SCALES[a][1]))
            self.assertEqual(steps[-1], set(n.SCALES[b][1]))
            for x, y in zip(steps, steps[1:]):
                self.assertEqual(len(x ^ y), 1)
            self.assertTrue(all(0 in s for s in steps))
            sizes.add(len(steps) - 1)
        self.assertEqual((min(sizes), max(sizes)), (2, 10))
        self.assertEqual(len(n.path(n.MAJOR, n.MAJOR)), 1)

    def test_story(self):
        names = {3: "♭3", 4: "3", 8: "♭6", 9: "6", 10: "♭7", 11: "7"}
        steps = n.path(n.MINOR, n.MAJOR)
        self.assertEqual([names[next(iter(x ^ y))] for x, y in zip(steps, steps[1:])], ["♭6", "♭7", "♭3", "7", "6", "3"])

    def test_blend_and_swap(self):
        f = n.Fade()
        self.assertEqual(f.scale(1, 6, 0), set(n.MINOR))
        self.assertEqual(f.scale(1, 6, 1), set(n.MAJOR))
        self.assertEqual(f.scale(1, 6, 1, swap=True), set(n.MINOR))
        still = {frozenset(f.scale(1, 6, .5 + .01 * (i % 2))) for i in range(50)}
        self.assertEqual(len(still), 1)
        seen = [f.scale(1, 6, i / 500) for i in range(501)]
        self.assertTrue(all(len(x ^ y) <= 1 for x, y in zip(seen, seen[1:])))

    def test_swap_beside_a_step(self):
        for shift in range(-5, 6):
            f = n.Fade()
            def choose(t, p):
                scale = f.scale(1, 6, 0, swap=t >= 40 + shift)
                return n.nearest(n.spread(scale), 700 if t < 40 else 380, p)
            out, moves = play(choose, range(80))
            self.assertLessEqual(len(moves), 2)
            self.assertTrue(all(b - a >= 5 for a, b in zip(moves, moves[1:])))
            if shift == 0:
                self.assertEqual(len(moves), 1)
            self.assertEqual(out[-1], 400)

    def test_differ(self):
        tables = [set(n.SCALES[i][1]) for i in (1, 6)]
        memory, flag = (None, None), n.Flag()
        rows = []
        for i in range(12001):
            x = min(i, 12000 - i) / 2
            want, memory = n.differ(1, 6, 0, x, memory)
            rows.append((memory, flag.tick(want)))
        for pair, _ in rows[::7]:
            self.assertEqual(pair[0] // 100 % 12 in tables[0] and pair[1] // 100 % 12 in tables[1], True)
        runs = [len(r) for r in re.findall("1+|0+", "".join(str(int(h)) for _, h in rows))]
        self.assertGreaterEqual(min(runs[1:-1]), 2)
        self.assertFalse(n.differ(3, 3, 0, 333, (None, None))[0])
        for x in range(0, 6001, 100):
            a, b = (n.nearest(n.spread(s), x) for s in tables)
            self.assertEqual(n.differ(1, 6, 0, x, (None, None))[0], a != b)


class Heard(unittest.TestCase):
    def test_empty_passes(self):
        h = n.Heard()
        self.assertEqual(h.active(12), [])
        self.assertIsNone(h.choose(1234, None, h.active(12)))

    def test_renew_and_keep(self):
        h = n.Heard()
        for t, x in enumerate((0, 400, 700, 410, 1605)):
            h.event(t, x, mark=True)
        self.assertEqual(h.active(12), [4, 7, 0])
        self.assertEqual(h.active(2), [4, 7])
        self.assertEqual(h.active(12), [4, 7, 0])  # turning KEEP back up brings the old note back
        for p in range(12):
            h.event(9, 100 * p, mark=True)
        self.assertEqual((len(h.memory), h.active(12)[0]), (12, 11))

    def test_same_time(self):
        h = n.Heard()
        h.event(0, 0, mark=True)
        h.event(1, 700, mark=True, clear=True)
        self.assertEqual(h.active(12), [7])
        h.event(2, 200, mark=True, freeze=True)
        self.assertEqual(h.active(12), [7])
        h.event(3, clear=True, freeze=True)
        self.assertEqual(h.active(12), [])

    def test_tie(self):
        h = n.Heard()
        h.event(0, 650, mark=True)
        self.assertEqual(h.active(1), [6])

    def test_fade(self):
        h = n.Heard()
        for t, x in ((0, 0), (1000, 400), (2000, 700)):
            h.event(t, x, mark=True)
        def choose(t, p):
            return h.choose(400, p, h.active(12, t, 4000))
        out, moves = play(choose, range(2000, 9000))
        self.assertEqual(moves, [5000 - 2000 + 1 + 2])
        self.assertEqual((out[-1], h.active(12, 10**9, 4000)), (700, [7]))
        self.assertIsNone(n.life(.03))
        self.assertAlmostEqual(n.life(1), 1000)
        self.assertTrue(7000 < n.life(.5) < 9500)
        self.assertEqual(len(h.active(12, 10**9, None)), 1)


class Bent(unittest.TestCase):
    def test_zero_is_exact(self):
        rnd = Random(148)
        for classes in (n.FIVE, n.SEVEN):
            for _ in range(200):
                knobs = [n.notch(rnd.random()) for _ in classes]
                self.assertEqual(n.bends(classes, knobs, n.amount(.03 * rnd.random())), [0] * len(classes))
            self.assertEqual(n.bends(classes, [n.notch(.5 + .024 * s) for s in (-1, 1, 0, 1, -1, 1, -1)][:len(classes)], 1), [0] * len(classes))
        self.assertEqual([n.notch(x) for x in (0, .5, 1)], [-1, 0, 1])

    def test_never_cross(self):
        for classes in (n.FIVE, n.SEVEN):
            for knobs in product((-1, 0, 1), repeat=len(classes)):
                b = n.bends(classes, knobs, 1)
                p = [100 * c + x for c, x in zip(classes, b)]
                gaps = [y - x for x, y in zip(p, p[1:] + [p[0] + 1200])]
                self.assertGreaterEqual(min(gaps), n.CLOSEST if classes is n.SEVEN else 100)
        b = n.bends(n.SEVEN, (0, 0, 1, -1, 0, 0, 0), 1)
        self.assertEqual((400 + b[2], 500 + b[3]), (435, 465))

    def test_bend_is_not_a_note(self):
        base = n.spread(n.FIVE)
        out, moves = play(lambda t, p: n.nearest(base, 410, p), range(500))
        self.assertEqual(moves, [])
        self.assertEqual(n.bent(3100, 7, n.FIVE, [0, 0, 0, -14, 0]), 3100 - 0)  # G root: G is the first
        self.assertEqual(n.bent(1400, 7, n.FIVE, [0, 0, 0, -14, 0]), 1386)  # D is the fifth of G
        self.assertGreater(-50 / 1200, -sums.LIFT)

    def test_cv(self):
        self.assertEqual((n.amount(0, 5), n.amount(1, -5), n.amount(0, 0)), (1, 0, 0))


class Wide(unittest.TestCase):
    def test_octave_always_full(self):
        rnd = Random(149)
        for _ in range(3000):
            w = [Fraction(rnd.choice((0, 3, rnd.randint(3, 100))), 100) for _ in range(5)]
            for scale in n.WIDE.values():
                zones = n.shares(scale, w)
                self.assertEqual(sum(d + u for _, d, u in zones), 1200 if any(w) else 0)
                self.assertTrue(all(d > 0 and u > 0 for _, d, u in zones))

    def test_numbers(self):
        scale = n.WIDE["MAJOR"]
        width = lambda w: {p: float(d + u) for p, d, u in n.shares(scale, w)}
        self.assertAlmostEqual(width([1, .03, 0, 0, 0])[200], 34.95, places=1)
        self.assertEqual([round(width([1 + .8 * v, 1, 1, 1, 1])[0]) for v in (0, 1, 2.5, 5)], [150, 193, 225, 250])
        self.assertEqual(width([.1] * 5), width([1.] * 5))
        self.assertEqual(width([0, 0, 1, 0, 0]), {400: 1200.})

    def test_all_down_keeps(self):
        c = n.Catch()
        out, moves = play(lambda t, p: c.choose(3 * t, p, n.WIDE["MAJOR"], [1] * 5 if t < 200 else [0] * 5), range(1000))
        self.assertEqual(len(set(out[210:])), 1)
        self.assertEqual(c.near, 5)
        self.assertIsNone(n.Catch().choose(500, None, n.WIDE["MAJOR"], [0] * 5))

    def test_ties_and_hysteresis(self):
        c, scale = n.Catch(), n.WIDE["MAJOR"]
        even = [1] * 5
        self.assertEqual(c.choose(100, None, scale, even), 0)
        self.assertEqual(c.near, 0)
        self.assertEqual((c.choose(100, 200, scale, even), c.choose(109, 0, scale, even), c.choose(111, 0, scale, even)), (200, 0, 200))
        for h in (0, 20, 40):
            up = next(x / 10 for x in range(4000) if c.choose(x / 10, 0, scale, even, hyst=h) != 0)
            down = next(x / 10 for x in range(2000, 0, -1) if c.choose(x / 10, 200, scale, even, hyst=h) != 200)
            self.assertAlmostEqual(up - down, 2 * min(h, 25), delta=.3)
        self.assertEqual(c.choose(-14400, None, scale, even), 0)
        self.assertEqual(c.choose(14400, None, scale, even), 6000)
        self.assertEqual((n.weight(.025), n.weight(.025, True), n.weight(.03), n.weight(.019, True)), (0, .025, .03, 0))

    def test_every_note_reachable(self):
        c = n.Catch()
        w = [1, .03, .03, 1, .03]
        found = {c.choose(x / 2, None, n.WIDE["MINOR"], w, 5) for x in range(12001)}
        self.assertEqual({(f // 100 - 5) % 12 for f in found}, set(n.WIDE["MINOR"]))


class Vibrato(unittest.TestCase):
    def test_vibrato_makes_no_move(self):
        for split, centre in product((.5, 2, 8), (-40, 0, 40)):
            y = keeper(lambda t: 2400 + centre + 30 * sin(2 * pi * 6 * t), 1.5, split=split)
            self.assertEqual(pulses([m for _, _, m in y]), [], (split, centre))

    def test_keep(self):
        shape = lambda t: 2400 + 20 + 30 * sin(2 * pi * 6 * t)
        flat = keeper(shape, 1, split=2, keep=0)
        self.assertEqual({a for a, _, _ in flat[20:]}, {2400})
        for split in (.5, 2, 8):
            full = keeper(shape, 2, split=split, keep=1)[10000:]
            top = max(abs(a - 2400) for a, _, _ in full)
            self.assertTrue(29 < top < 36, (split, top))
            self.assertTrue(all(abs(a - 2400 - w) < 1e-6 for a, w, _ in full))

    def test_delay(self):
        for step in (200, 700, 2400):
            y = keeper(lambda t: 2400 if t < .1 else 2400 + step, .2, keep=0)
            change = next(i for i, (a, _, _) in enumerate(y) if i > 990 and a != 2400)
            self.assertLessEqual(change - 1000, 21)
            self.assertEqual([m // 10 - change // 10 for m in pulses([m for _, _, m in y])], [2])
        # 70 cents stay under the jump gate, so the filter decides when E becomes F.
        for split, half in ((8, 33.4), (2, 133.6)):
            y = keeper(lambda t: 2800 if t < .1 else 2870, 1, split=split, keep=0)
            change = next(i for i, (a, _, _) in enumerate(y) if i > 990 and a != 2800)
            self.assertTrue(half < (change - 1000) / 10 < 6 * half)
            self.assertAlmostEqual(sums.settle_half(split), half, delta=.1)

    def test_start_without_sweep(self):
        y = keeper(lambda t: 4800, .1)
        self.assertEqual({a for a, _, _ in y}, {4800})

    def test_slide(self):
        def glide(seconds, wave=0):
            return lambda t: 2400 + 1200 * n.clamp((t - .5) / seconds) + wave * sin(2 * pi * 6 * t)
        fast = keeper(glide(1), 2.2, slide=True)
        self.assertEqual(len(pulses([m for _, _, m in fast])), 2)
        self.assertAlmostEqual(fast[-1][0], 3600, delta=.05)
        middle = [a for a, _, _ in fast[9000:14000]]
        self.assertLess(max(abs(b - a) for a, b in zip(middle, middle[1:])), 1)
        self.assertEqual(len(pulses([m for _, _, m in keeper(glide(6), 7, slide=True)])), 7)
        self.assertEqual(len(pulses([m for _, _, m in keeper(glide(1), 2.2)])), 7)
        self.assertEqual(pulses([m for _, _, m in keeper(lambda t: 2400 + 30 * sin(2 * pi * 6 * t), 2, slide=True)]), [])
        jump = keeper(lambda t: 2400 if t < .5 else 3600, 1, slide=True)
        self.assertEqual(len(pulses([m for _, _, m in jump])), 1)


class Switches(unittest.TestCase):
    def test_name_stands_at_its_own_state(self):
        """The panel prints name, upper state, lever, lower state. Up is the open contact, read as high."""
        found = set()
        for c in decode((ROOT / "records.json").read_text(encoding="utf-8")):
            with (ROOT / c["population"]["csv"]).open(encoding="utf-8", newline="") as f:
                contacts = {row["terminals"] for row in csv.DictReader(f)}
            for k in c["controls"]:
                if k["states"]:
                    found.add(k["id"])
                    self.assertEqual(k["states"][0], k["label"], (c["key"], k["id"]))
                    self.assertIn(f"2 {k['label']}c, 1 GND, 3 open", contacts)
        self.assertEqual(found, {"tMINOR", "tSEVEN", "tSLIDE"})


class Sums(unittest.TestCase):
    def test_pitch(self):
        self.assertLess(sums.pitch_total(), 3)
        self.assertGreater(sums.pitch_total(), 2.5)
        self.assertAlmostEqual(sums.note_out((5 + sums.LIFT) / sums.GAIN), 5)
        self.assertLess(sums.note_out(0), -.05)
        self.assertGreater(sums.note_out(2.5 * .999), 5.1)
        # 1 % resistors with 100 ppm/K would break the target, so the 0.1 % parts are needed.
        self.assertGreater(sums.ratio_drift(5, ppm=100) * 1200, 3)

    def test_inputs(self):
        self.assertTrue(-.3 > sums.sar_span(-12) > -.5 and sums.sar_span(12) < 5)
        self.assertLess((-.3 - sums.sar_span(-12)) / 100, .002)
        self.assertTrue(0 <= sums.signed(-5) < sums.signed(5) < 3.0)
        self.assertAlmostEqual(sums.TRACK, 3)
        self.assertLess(sums.adc_noise(), 5)


class Files(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["key"]: r for r in read("records")}
        cls.plans = read("recipes")
        cls.ids = {k: v for k, v in catalog()[1].items() if v["circuit_group"] == "C30"}

    def test_register(self):
        self.assertEqual(list(self.rows), list(self.ids))
        self.assertEqual(read("digests"), {k: digest(r) for k, r in self.rows.items()})
        for k, r in self.rows.items():
            self.assertEqual([c["id"] for c in r["controls"]], self.ids[k]["controls"])
            for c in r["controls"]:
                self.assertEqual(c["states"], STATES.get(c["id"], []))
                self.assertTrue(all(len(s) <= 7 for s in c["states"]))
            self.assertLess(r["calculations"][-3]["result"], 96)
            self.assertGreater(r["calculations"][-1]["result"], 0)

    def test_nets(self):
        # Every resistor and capacitor reads "A to B", and no net hangs in the air.
        for key, plan in self.plans.items():
            nets = {}
            for x in plan["local"]:
                text = x["need"]["terminals"]
                if x["need"]["kind"] == "passive":
                    self.assertRegex(text, r"^[^ ]+( V(CC|EE) bypass)? to [^ ]+$" if "bypass" in text else r"^[^ ]+ to [^ ]+$")
                    if "bypass" not in text:
                        for net in text.split(" to "):
                            nets[net] = nets.get(net, 0) + 1
            words = " ".join([x["need"]["terminals"] for x in plan["local"] if x["need"]["kind"] != "passive"] +
                             [s["function"] for x in plan["local"] if "allocation" in x for s in x["allocation"]["used"]] +
                             [" ".join(c.get("signals", [])) for c in plan["calls"]])
            pins = (ROOT / (key + ".md")).read_text(encoding="utf-8").split("Pins: ")[1].split("\n")[0]
            seen = set(re.findall(r"[+A-Z0-9a-z]+", words + " " + pins))
            for net, count in nets.items():
                self.assertTrue(count > 1 or net in seen or net == "VCC", f"{key}: {net} has one end only")

    def test_pins(self):
        for key in self.rows:
            line = (ROOT / (key + ".md")).read_text(encoding="utf-8").split("Pins: ")[1].split("\n")[0]
            pins = re.findall(r"GP(\d+) ", line)
            self.assertEqual(len(pins), len(set(pins)))
            self.assertLessEqual(max(map(int, pins)), 47)

    def test_texts(self):
        self.assertEqual(set(VERSIONS), set(self.ids))
        self.assertEqual({int(k[1:4]) for k in self.ids}, set(STUDIES))
        for field in ("patch", "delta", "risk", "procedure", "criterion"):
            self.assertEqual(len({v[field] for v in VERSIONS.values()}), 15)

    def test_broken_records(self):
        key = "P149-B"
        row = deepcopy(self.rows[key])
        row["population"]["links"].pop()
        with self.assertRaisesRegex(ValueError, "connector"):
            check_circuit(row, self.ids[key])
        row = deepcopy(self.rows[key])
        row["population"]["channels"][0]["bypass"].clear()
        with self.assertRaisesRegex(ValueError, "bypass"):
            check_circuit(row, self.ids[key])
        row = deepcopy(self.rows[key])
        row["controls"][6]["states"].reverse()
        self.assertNotEqual(digest(row), read("digests")[key])
        for lost in ("noteLift", "sar", "ONEfoot"):
            plan = deepcopy(self.plans[key])
            plan["local"] = [x for x in plan["local"] if x["id"] != lost]
            with self.assertRaises(ValueError):
                API["reconcile"](self.rows[key], plan)


if __name__ == "__main__":
    unittest.main(argv=["prototype.C30.test"])
