"""Offline checks of the note decisions and of the generated circuits, with cases that must fail."""
import csv
import json
import random
import re
import unittest
from copy import deepcopy
from fractions import Fraction
from pathlib import Path

from prototype.C29 import decide as d
from prototype.C29 import hardware as h
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog

ROOT = Path(__file__).resolve().parent
CENT, SEMI, OCTAVE = d.CENT, d.SEMI, d.OCTAVE


def ramp(a, b, step):
    return range(a, b, step if b > a else -step)


def play(xs, held, allowed):
    """Notes of the plain quantizer, repeated notes removed."""
    out = []
    for x in xs:
        held = d.settle(x, held, allowed)
        if not out or out[-1] != held:
            out.append(held)
    return out


class Common(unittest.TestCase):
    def test_tie_and_band(self):
        all12 = d.notes(range(12))
        self.assertEqual(d.settle(SEMI // 2, None, all12), SEMI)
        self.assertEqual(d.settle(SEMI // 2, 0, all12), 0)
        self.assertEqual(d.settle(58 * CENT, 0, all12), 0)
        self.assertEqual(d.settle(58 * CENT + 1, 0, all12), SEMI)
        self.assertEqual(d.settle(42 * CENT, SEMI, all12), SEMI)
        self.assertEqual(d.settle(42 * CENT - 1, SEMI, all12), 0)
        self.assertEqual(d.settle(-SEMI // 2, None, all12), 0)

    def test_ends_of_the_range(self):
        one = d.notes({11})
        self.assertEqual(d.settle(d.units(12), None, one), one[-1])
        self.assertEqual(d.settle(d.units(-12), None, one), one[0])
        self.assertTrue(all(d.LOW <= n <= d.HIGH for n in one))

    def test_slow_noisy_ramp_never_steps_back(self):
        rnd = random.Random(29)
        for classes in d.MAJOR + d.MINOR:
            allowed = d.notes(classes, 3)
            heard = play((x + rnd.randint(-7 * CENT, 7 * CENT) for x in ramp(0, 3 * OCTAVE, 37)), None, allowed)
            self.assertEqual(heard, sorted(set(heard)))

    def test_more_noise_than_the_band_does_chatter(self):
        rnd = random.Random(29)
        heard = play((x + rnd.randint(-20 * CENT, 20 * CENT) for x in ramp(0, OCTAVE, 7)), None, d.notes(range(12)))
        self.assertNotEqual(heard, sorted(set(heard)))

    def test_zones(self):
        for count in (6, 12, 20):
            self.assertEqual([d.zone(c, count) for c in (0, 4095)], [0, count - 1])
            for code in range(0, 4096, 5):
                for held in range(count):
                    z = d.zone(code, count, held)
                    self.assertEqual(d.zone(code, count, z), z)
                    self.assertLessEqual(abs(z - d.zone(code, count)), 1)
        size = 4096 / 12
        self.assertEqual(d.zone(size * 1.14, 12, 0), 0)
        self.assertEqual(d.zone(size * 1.16, 12, 0), 1)

    def test_trigger(self):
        t, levels = d.Trigger(0), []
        for k in range(200):
            levels.append(t.step(SEMI if k >= 10 else 0))
        self.assertEqual((levels.index(True), sum(levels), t.up), (10 + d.WAIT, d.PULSE, True))
        # Nothing for a note that came back, and one shared pulse for changes during a pulse.
        t = d.Trigger(0)
        self.assertFalse(any(t.step(SEMI if 5 <= k < 10 else 0) for k in range(100)))
        t, seen = d.Trigger(0), []
        for k in range(200):
            seen.append(t.step((0 if k < 5 else 1 if k < 20 else 2 if k < 25 else 3) * SEMI))
        edges = [k for k in range(1, 200) if seen[k] and not seen[k - 1]]
        self.assertEqual(len(edges), 2)
        gap = edges[1] - edges[0] - d.PULSE
        self.assertGreaterEqual(gap, d.REST)
        self.assertEqual(t.told, 3 * SEMI)


class Doors(unittest.TestCase):
    def test_closed_doors_keep_the_note(self):
        held, t = 7 * SEMI, d.Trigger(7 * SEMI)
        for x in ramp(-OCTAVE, 3 * OCTAVE, 997):
            held = d.doors(x, held, set())
            self.assertFalse(t.step(held))
        self.assertEqual(held, 7 * SEMI)
        self.assertIsNone(d.doors(0, None, set()))

    def test_closing_the_sounding_door_moves_once(self):
        t = d.Trigger(5 * SEMI)
        pulses, last, held = 0, False, 5 * SEMI
        for k in range(400):
            held = d.doors(5 * SEMI, held, {5, 7} if k < 50 else {7})
            now = t.step(held)
            pulses += now and not last
            last = now
        self.assertEqual((held, pulses), (7 * SEMI, 1))

    def test_hold(self):
        self.assertEqual(d.doors(9 * SEMI, 5 * SEMI, {7}, hold=True), 5 * SEMI)
        self.assertEqual(d.doors(9 * SEMI, 5 * SEMI, {7}), 7 * SEMI)
        self.assertEqual(d.doors(9 * SEMI, None, {7}, hold=True), 7 * SEMI)

    def test_transpose(self):
        self.assertEqual([d.semitone(v * SEMI + e) for v in (-60, 0, 60) for e in (-34 * CENT, 34 * CENT)],
                         [-60, -60, 0, 0, 60, 60])
        self.assertEqual(d.semitone(64 * CENT, 0), 0)
        self.assertEqual(d.semitone(66 * CENT, 0), 1)
        for n in range(-200, 200):
            f = d.fold(n * SEMI)
            self.assertTrue(d.LOW <= f <= d.HIGH and (f // SEMI - n) % 12 == 0)


class Thinning(unittest.TestCase):
    def test_only_removes(self):
        for chain in (d.MAJOR, d.MINOR):
            self.assertEqual([len(s) for s in chain], [12, 7, 5, 3, 2, 1])
            self.assertTrue(all(b < a for a, b in zip(chain, chain[1:])))
        # The usual minor pentatonic with a second would break the rule.
        self.assertFalse({0, 2, 3, 7, 8} < d.MINOR[1] and d.MINOR[3] < {0, 2, 5, 7, 9})

    def test_minor_changes_third_sixth_seventh(self):
        self.assertEqual(d.MAJOR[1] - d.MINOR[1], {4, 9, 11})
        self.assertEqual(d.MINOR[1] - d.MAJOR[1], {3, 8, 10})

    def test_held_note_survives_if_it_stays_allowed(self):
        for minor in (False, True):
            for root in range(12):
                for step in range(5):
                    now, then = d.thin(step, root, minor), d.thin(step + 1, root, minor)
                    for x in range(0, OCTAVE, 1301):
                        held = d.settle(x, None, now)
                        after = d.settle(x, held, then)
                        self.assertIn(after, then)
                        if held in then:
                            self.assertEqual(after, held)

    def test_root_change_moves_to_the_nearest(self):
        self.assertEqual(d.settle(4 * SEMI, 4 * SEMI, d.thin(3, 1)), 5 * SEMI)


class Leaning(unittest.TestCase):
    ENDS = [(d.line(l), y) for l in (0, 500, 1000) for y in (0, 1000)]

    def test_no_gap_and_no_overlap(self):
        for scale in (d.notes(range(12)), d.thin(1), d.thin(1, 4, True)):
            low, high = 5 * SEMI, 17 * SEMI
            window = [n for n in scale if 0 <= n <= 2 * OCTAVE]
            for where, hyst in self.ENDS:
                for x in range(low, high, 211):
                    stable = [n for n in window if d.lean(x, n, scale, where, hyst) == n]
                    self.assertIn(len(stable), (1, 2), (where, hyst, x))
                    for n in window:
                        self.assertIn(d.lean(x, n, scale, where, hyst), stable)
                # A note at rest always sounds itself, whatever came before.
                for n in window:
                    for other in window:
                        for error in (-4 * CENT, 4 * CENT):
                            self.assertEqual(d.lean(n + error, other, scale, where, hyst), n)

    def test_a_wider_setting_would_lose_notes(self):
        self.assertNotEqual(d.lean(SEMI, 0, d.notes(range(12)), 950, 1000), SEMI)

    def test_direction_of_lean(self):
        scale = d.notes(range(12))

        def change(lean, a, b):
            held = d.nearest(a, scale)
            for x in ramp(a, b, 1):
                new = d.lean(x, held, scale, d.line(lean), 0)
                if new != held:
                    return x
        self.assertLess(change(0, 0, SEMI), change(500, 0, SEMI))
        self.assertLess(change(500, 0, SEMI), change(1000, 0, SEMI))
        self.assertLess(change(0, SEMI, 0), change(1000, SEMI, 0))
        self.assertEqual((change(500, 0, SEMI), change(500, SEMI, 0)), (5801, 4199))

    def test_middle_is_the_plain_quantizer(self):
        scale, a, b = d.thin(1), 0, 0
        rnd = random.Random(143)
        for _ in range(20_000):
            x = rnd.randint(-OCTAVE, 2 * OCTAVE)
            a, b = d.settle(x, a, scale), d.lean(x, b, scale, 500, 0)
            self.assertEqual(a, b)

    def test_glide_ends_on_the_note(self):
        g = d.Glide(0)
        for k in range(300):
            g.step(7 * SEMI if k < 100 else -5 * SEMI, 160)
        self.assertEqual(g.at, -5 * SEMI)
        g = d.Glide(0)
        self.assertEqual(g.step(SEMI, 0), SEMI)
        path = [g.step(0, 8) for _ in range(9)]
        self.assertEqual(path, sorted(path, reverse=True))


class Patience(unittest.TestCase):
    scale = d.thin(1)

    def run_notes(self, xs, dwell, width=1000, now=()):
        p, out = d.Patient(), []
        for k, x in enumerate(xs):
            n = p.step(x, self.scale, dwell, width, k in now)
            if not out or out[-1] != n:
                out.append(n)
        return out, p

    def test_glide_through_five_notes(self):
        glide = [0] * 100 + [k * 9 * SEMI // 3200 for k in range(3200)] + [9 * SEMI] * 2000
        self.assertEqual(self.run_notes(glide, h.scans(150))[0], [0, 9 * SEMI])
        self.assertEqual(self.run_notes(glide, 0)[0], [n * SEMI for n in (0, 2, 4, 5, 7, 9)])

    def test_zero_dwell_is_a_plain_quantizer(self):
        rnd, xs, x = random.Random(144), [], 0
        for _ in range(20_000):
            x = d.clamp(x + rnd.randint(-900, 900), -OCTAVE, 2 * OCTAVE)
            xs.append(x)
        for width in (150, 600, 1000):
            self.assertEqual(self.run_notes(xs, 0, width)[0], play(xs, None, self.scale))

    def test_wobble_and_parking(self):
        wobble = [0] * 10 + [2 * SEMI if k // 200 % 2 else 0 for k in range(8000)]
        self.assertEqual(self.run_notes(wobble, 400)[0], [0])
        self.assertEqual(self.run_notes(wobble, 150)[0][:3], [0, 2 * SEMI, 0])
        notes, p = self.run_notes([0] * 10 + [130 * CENT] * 9000, 400, 300)
        self.assertEqual((notes, p.waiting), ([0], 2 * SEMI))

    def test_now(self):
        xs = [0] * 10 + [2 * SEMI] * 1000
        for at in range(10, 500, 7):
            notes, p = self.run_notes(xs, 400, now={at})
            self.assertEqual((notes, p.waiting), ([0, 2 * SEMI], None))

    def test_removed_note_does_not_wait(self):
        p = d.Patient()
        p.step(4 * SEMI, d.thin(1), 4000, 1000)
        self.assertEqual(p.step(4 * SEMI, d.thin(1, 0, True), 4000, 1000), 5 * SEMI)


class Tiles(unittest.TestCase):
    def test_twelve_is_semitones(self):
        self.assertEqual(d.tiles(12), [(n, n * SEMI) for n in range(-24, 73)])

    def test_positions(self):
        for div in range(5, 25):
            for stretch in (0, 333, 1000):
                size = Fraction(OCTAVE) + Fraction(OCTAVE * stretch, 10_000)
                for n, at in d.tiles(div, stretch):
                    self.assertLessEqual(abs(at - n * size / div), Fraction(1, 2))
        self.assertEqual(dict(d.tiles(7, 1000))[7], OCTAVE * 11 // 10)

    def test_skip(self):
        steps = [n % 7 for n, _ in d.tiles(7, 0, True) if 0 <= n < 14]
        self.assertEqual(steps, [0, 2, 4, 6, 0, 2, 4, 6])
        self.assertEqual([n for n, _ in d.tiles(12, 0, True) if 0 <= n < 12], [0, 2, 4, 6, 8, 10])

    def test_moving_div(self):
        x, grid = d.units(4), d.tiles(12)
        held = d.tile(x, None, grid, False)
        for div in list(range(13, 25)) + list(range(23, 4, -1)):
            grid = d.tiles(div)
            held = d.tile(x, held, grid, False)
            self.assertLessEqual(2 * abs(dict(grid)[held] - x), Fraction(OCTAVE, div) + 1)
        # Remembering the step number would leave the octave.
        self.assertGreater(abs(dict(d.tiles(5)).get(48, 10 * OCTAVE) - x), OCTAVE)

    def test_stretch_keeps_the_tile_until_another_is_nearer(self):
        x, held, seen = d.units(1), 12, []
        for s in range(0, 1001, 4):
            held = d.tile(x, held, d.tiles(12, s), True)
            seen.append(held)
        self.assertEqual((seen[0], seen[-1]), (12, 11))
        self.assertEqual(len({*seen}), 2)
        self.assertGreater(seen.count(12), 100)


class Hardware(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["key"]: r for r in json.loads((ROOT / "records.json").read_text("utf-8"))}
        cls.ids = catalog()[1]

    def fitted(self, key):
        with (ROOT / (key + ".csv")).open(encoding="utf-8", newline="") as f:
            return {r["instance"]: r for r in csv.DictReader(f)}

    @staticmethod
    def pins(row):
        """Pin to net for terminals such as '1 GND, 2 wiperROOT, 3 +REF'."""
        return dict(re.findall(r"(?:^|, )(\w+) ([^,]+)", row["terminals"]))

    @staticmethod
    def array(row):
        return re.findall(r"\d ([^ ,]+) and \d ([^ ,]+)", row["terminals"])

    def solve(self, arms, node, known):
        """Voltage of a sum node, all arms equal."""
        others = [a if b == node else b for a, b in arms if node in (a, b)]
        return sum(known[o] for o in others) / len(others)

    def test_transfer_from_the_fitted_wiring(self):
        for key in self.rows:
            parts = self.fitted(key)
            arms = self.array(parts["inArray"])
            self.assertEqual(len(arms), 4)
            for volts, node in ((-10, 0), (0, 2.5), (10, 5), (12, 5.5)):
                self.assertAlmostEqual(self.solve(arms, "mean", {"IN": volts, "+REF": 5, "GND": 0}), node)
            arms = self.array(parts["outArray"])
            for code, volts in ((0, -2.5), (1.25, 2.5), (2.5, 7.5)):
                self.assertAlmostEqual(self.solve(arms, "sum", {"PITCH": volts, "ref25": 2.5, "GND": 0}), code)
            if "errArray" in parts:
                arms = self.array(parts["errArray"])
                plus = self.solve(arms, "errPlus", {"PITCH": 3.1, "GND": 0})
                self.assertAlmostEqual(self.solve(arms, "errMinus", {"IN": 2.9, "ERROR": .2}), plus)

    def test_every_net_has_two_ends(self):
        for key, row in self.rows.items():
            parts = self.fitted(key)
            words = " ".join([p["terminals"] for p in parts.values()] + [p["channels"] for p in parts.values()]
                             + [b["topology"] for b in row["diagram"]["blocks"]]).split()
            count = {}
            for w in words:
                count[w.strip(",/")] = count.get(w.strip(",/"), 0) + 1
            for ref, p in parts.items():
                if p["value_spec"][0].isdigit() and p["kind"] == "passive" and "." not in ref:
                    ends = p["terminals"].split(" · ")[0].split(" to ")
                    self.assertEqual(len(ends), 2, ref)
                    for e in ends:
                        self.assertGreaterEqual(count.get(e, 0), 2, (key, ref, e))

    def test_pins_against_the_data_sheets(self):
        want = {"adc": {"1": "refAdc", "2": "3V2", "3": "adcIn", "4": "GND", "5": "GND", "6": "CONV", "7": "RX",
                        "8": "SCLK", "9": "3V2", "10": "3V2"},
                "dac": {"1": "3V2", "2": "dacOut", "4": "GND", "5": "GND", "6": "DCLK", "7": "SYNC", "8": "TX",
                        "10": "vrefio"}}
        for key in self.rows:
            parts = self.fitted(key)
            for ref, pins in want.items():
                self.assertLessEqual(pins.items(), self.pins(parts[ref]).items())

    def test_ports(self):
        for key in self.rows:
            b = h.assemble(self.ids[key])
            self.assertEqual(len(set(b.gpio.values())), len(b.gpio))
            self.assertTrue(all(0 <= p < 48 for p in b.gpio.values()))
            self.assertTrue(all(40 <= b.gpio[n] <= 47 for n in b.slow))
            self.assertEqual((b.gpio["RX"] % 4, b.gpio["SCLK"] % 4, b.gpio["DCLK"] % 4, b.gpio["TX"] % 4), (0, 2, 2, 3))
            if key.startswith("P141"):
                self.assertEqual([b.gpio[n] for n in ("C", "CS", "D", "DS", "E", "F", "FS", "G", "GS", "A", "AS", "B")],
                                 list(range(16, 28)))

    def test_budgets(self):
        self.assertTrue(all(h.cents(h.total(h.out_budget(v / 10))) <= 3 for v in range(-20, 61)))
        self.assertLess(h.cents(h.total(h.in_budget(5))), 6)
        # Four single 25 ppm/K resistors in place of the array miss the target alone.
        array = [v for k, v in h.out_budget(5).items() if k.startswith("Array")][0]
        self.assertGreater(h.cents(array * 5), 3)
        self.assertLess(1200 * h.tail(10), .01)
        self.assertGreater(1200 * h.tail(10, until=2e-4), 3)

    def test_notes_show_the_calculated_budgets(self):
        text = (ROOT / "engineering.md").read_text("utf-8")
        for budget, points in ((h.out_budget, (-2, 0, 5, 6)), (h.in_budget, (0, 5))):
            columns = [budget(v) for v in points]
            for line in columns[0]:
                self.assertIn(f"| {line} | " + " | ".join(f"{c[line]:.3f}" for c in columns) + " |", text)
            self.assertIn("| **Sum, cents** | " + " | ".join(
                f"**{h.cents(h.total(c)):.2f}**" for c in columns) + " |", text)

    def test_versions_differ_only_by_their_own_controls(self):
        for study in {k[:4] for k in self.rows}:
            core = {i: p["mpn"] for i, p in self.fitted(study + "-Core").items() if not i.startswith(("mate", "hands", "pitch"))}
            for v in "AB":
                other = {i: p["mpn"] for i, p in self.fitted(f"{study}-{v}").items()}
                self.assertLessEqual(core.items(), other.items())
                self.assertGreater(len(other), len(self.fitted(study + "-Core")))

    def refuse(self, change):
        row = deepcopy(self.rows["P142-B"])
        change(row)
        with self.assertRaises(Exception):
            check_circuit(row, self.ids["P142-B"])

    def test_broken_records_are_refused(self):
        check_circuit(deepcopy(self.rows["P142-B"]), self.ids["P142-B"])
        self.refuse(lambda r: r["controls"].pop())
        self.refuse(lambda r: r["population"]["lines"].pop())
        self.refuse(lambda r: r["population"]["channels"][0]["bypass"].clear())
        self.refuse(lambda r: r["population"]["channels"][-1]["used"].pop())
        self.refuse(lambda r: r["population"]["links"][0]["signals"].pop())
        self.refuse(lambda r: r["controls"][0].update(label="OUT"))
        self.refuse(lambda r: next(c for c in r["controls"] if c["id"] == "bFINE").update(centre_zero=False))
        self.refuse(lambda r: r["sources"].pop(0))


if __name__ == "__main__":
    unittest.main()
