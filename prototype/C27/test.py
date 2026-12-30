"""Independent desk checks. Run from the repository root with python3 -B -m prototype.C27.test."""
from collections import Counter
from copy import deepcopy
from itertools import product
import csv
import math
import unittest

from prototype.shared.contract import catalog, decode, digest
from prototype.shared.circuits import check_circuit
from .build import ROOT, API, voice_notes
from .limits import bend, corners, duty, duty_limits, poles, switched_pole
from .studies import routes


def read(name):
    return decode((ROOT/name).read_text(encoding="utf-8"))


ROWS = {r["key"]: r for r in read("records.json")}
IDS = {k: i for k, i in catalog()[1].items() if i["circuit_group"] == "C27"}
PLANS = read("recipes.json")
PROFILES = {"i": "HYCW-PJ301CM-146B", "o": "HYCW-PJ301CM-146B",
            "s": "PTL30-10R0-103B2", "k": "PTV09A-4025F-B104"}


def audit(row):
    key = row["key"]
    check_circuit(row, IDS[key])
    API["reconcile"](row, PLANS[key])


class DrumTests(unittest.TestCase):
    def test_surface(self):
        manifest, hashes = read("interfaces.json"), read("digests.json")
        self.assertEqual(set(ROWS), set(IDS))
        self.assertEqual(len(ROWS), 15)
        self.assertEqual(hashes, {k: digest(r) for k, r in ROWS.items()})
        self.assertEqual(set(manifest), set(ROWS))
        total = Counter()
        for k, row in ROWS.items():
            audit(row)
            self.assertEqual([c["id"] for c in row["controls"]], IDS[k]["controls"])
            self.assertFalse(row["supplemental"])
            self.assertTrue(row["hold"] and row["tests"] == "NOT RUN")
            self.assertEqual(len(row["controls"]), len(manifest[k]))
            for c, m in zip(row["controls"], manifest[k]):
                code = c["id"]
                total[code[0]] += 1
                self.assertEqual(c["label"], code[1:])
                self.assertLessEqual(len(c["label"]), 7)
                self.assertEqual(c["states"], [])
                line, = [l for l in row["population"]["lines"] if code in l["controls"]]
                self.assertEqual(m, dict(**c, mpn=line["mpn"], code=line["order_code"]))
                self.assertEqual(m["mpn"], PROFILES[code[0]])
                if code[0] == "s":
                    self.assertEqual(c["normal"], "Up increases")
                    self.assertIn("B positive, E negative, L free", c["lamp"])
            self.assertEqual(sum(c["id"][0] == "s" for c in row["controls"]), 1)
        self.assertEqual(total, dict(i=37, o=21, k=58, s=15))

    def test_power_and_channels(self):
        for k, row in ROWS.items():
            with self.subTest(key=k):
                pop = row["population"]
                self.assertEqual({b["board"] for b in row["diagram"]["blocks"]}, {"engine", "front"})
                self.assertTrue(all("GND" in link["signals"] for link in pop["links"]))
                self.assertEqual((ROOT/pop["csv"]).read_bytes(), API["expanded_csv"](row).encode())
                self.assertEqual((ROOT/(k+"-bom.md")).read_bytes(), API["table"](row).encode())
                ch = {a["instance"]: a for a in pop["channels"]}
                self.assertEqual(len(ch["cpu.processor"]["bypass"]), 18)
                self.assertEqual(ch["codec"]["capacity"], 4)
                self.assertEqual(len(ch["codec"]["bypass"]), 2)
                self.assertEqual("tankmux1" in ch, k[:4] in ("P131", "P133"))
                for name in ("Bass", "Low", "High"):
                    if (name == "Bass" and k.startswith("P131")) or (name != "Bass" and k.startswith("P133")):
                        selections = {l["id"]: l["selection"]["mpn"] for l in PLANS[k]["local"]}
                        self.assertEqual(selections[name+"range"], "RC0603FR-0737K4L")
                        self.assertEqual(selections[name+"shunt"], "RC0603FR-072K2L")
                values = {m["subject"]: m["result"] for m in row["calculations"]}
                self.assertGreater(values["Compute slack"], 0)
                self.assertGreaterEqual(values["ADC spare"], 0)
                self.assertAlmostEqual(values["PTC margin"]+values["Positive rail"], 96)
                self.assertGreater(values["PTC margin"], 6)
                self.assertLess(values["Negative rail"], 33)
                self.assertLess(values["Ballast fault"], .4)

    def test_normals_and_routes(self):
        for key, row in ROWS.items():
            normals = {c["id"]: c["normal"] for c in row["controls"] if c["id"].startswith("i")}
            for name, normal in normals.items():
                expected = {("P133-B", "iNOISE"): "local NOISEBUS via 1.5 kΩ",
                            ("P134-B", "iACC2"): "ACC follower via 10 kΩ"}.get((key, name), "0 V")
                self.assertEqual(normal, expected)
            graph = routes(key)
            nodes = {n for edge in graph for n in edge}
            sinks = {n for n in nodes if not any(a == n for a, _ in graph)}
            self.assertEqual({x.split()[-1] for x in sinks},
                             {x[1:] for x in IDS[key]["controls"] if x.startswith("o")})
            self.assertIn(voice_notes(key), (ROOT/row["analysis"]).read_text())
        self.assertNotIn("NOISEBUS", voice_notes("P133-A"))
        self.assertNotIn("DAMP", voice_notes("P131-Core"))
        self.assertNotIn("ACC2", voice_notes("P134-A"))

    def test_signed_cv_corners(self):
        # Independent nodal current balance, kΩ and V. Retain the failed corner as a control.
        def node(x, ref, ri, ro, rg, rb=math.inf):
            return (x/ri + ref/ro + ref/rb)/(1/ri + 1/ro + 1/rg + 1/rb)

        self.assertAlmostEqual(node(-5, 4.99, 19.8, 20.2, 10.1), -.0276130653)
        self.assertAlmostEqual(-4.99*19.8/20.2, -4.89119, places=5)
        cases = {"P131-A": ("PITCH", "GPIO45"), "P132-B": ("BENDCV", "GPIO46"),
                 "P135-A": ("RATIOCV", "GPIO45"), "P133-B": ("NOISE", "GPIO45")}
        for key, (name, pin) in cases.items():
            parts = {x["id"]: x for x in PLANS[key]["local"]}
            expected = {"feed": ("RC0603FR-0720KL", "AA2" if name == "NOISE" else name, pin),
                        "offset": ("RC0603FR-0720KL", "+REF", pin),
                        "lower": ("RC0603FR-0710KL", pin, "GND")}
            if name != "NOISE":
                expected["bias"] = ("RT0603BRD07100KL", "+REF", pin)
            else:
                self.assertNotIn("NOISEbias", parts)
            for suffix, (mpn, src, dst) in expected.items():
                arm = parts[name+suffix]
                self.assertEqual(arm["selection"]["mpn"], mpn)
                self.assertEqual(arm["selection"]["tolerance"], "0.1%" if suffix == "bias" else "1%")
                self.assertEqual(arm["need"]["terminals"], f"{src} to {dst}")

        nodes = {-5: [], 0: [], 5: []}
        spans, errors = [], []
        for signs in product((-1, 1), repeat=5):
            ri, ro, rg, rb, ref = [a + s*d for a, d, s in zip(
                (20, 20, 10, 100, 5), (.2, .2, .1, .1, .01), signs)]
            self.assertGreater(node(-3, ref, ri, ro, rg), .475)
            self.assertLess(node(3, ref, ri, ro, rg), 2.023)
            for x in nodes:
                nodes[x].append(node(x, ref, ri, ro, rg, rb))
            spans.append(nodes[5][-1]-nodes[-5][-1])
            # Use a fixed pair of calibrated codes, then move REF 4 mV toward nominal.
            for supply in (3.10, 3.208, 3.35):
                low, high = (round(nodes[x][-1]*4096/supply) for x in (-5, 5))
                self.assertTrue(0 < low < high < 4095)
                for x in [-4.99, 4.99] + [i/10 for i in range(-50, 51)]:
                    y = node(x, ref-.004*signs[-1], ri, ro, rg, rb)
                    estimate = 10*(round(y*4096/supply)-low)/(high-low)-5
                    errors.append(1000*abs(estimate-x))
        self.assertGreater(min(nodes[-5]), .210)
        self.assertLess(max(nodes[5]), 2.646)
        self.assertGreater(max(abs(4.2*y-6) for y in nodes[0]), .09)
        for key in ("P131-A", "P132-B", "P135-A"):
            rows = {m["subject"]: m for m in ROWS[key]["calculations"]}
            for x, values in nodes.items():
                m = rows[f"Signed CV at {x} V"]
                self.assertAlmostEqual(m["result"], min(values), places=5)
                self.assertIn(f"Maximum {max(values):.5f} V", m["assumptions"])
            self.assertAlmostEqual(rows["Signed CV span"]["result"], min(spans), places=5)
            bound = rows["Signed CV calibration"]["result"]
            self.assertLessEqual(max(errors), bound)
            self.assertLessEqual(bound+11, 20)

    def test_pair_headroom(self):
        key = "P135-A"
        pair, = [c for c in read("interfaces.json")[key] if c["id"] == "oPAIR"]
        self.assertIn("0.35 × (lower + upper)", pair["function"])
        self.assertIn("0.35 × (lower + upper)", voice_notes(key))
        self.assertIn("±0.70 FS, ±3.08 V", pair["range"])
        values = {m["subject"]: m["result"] for m in ROWS[key]["calculations"]}
        peaks = [.35*(a+b) for a, b in product((-1, 1), repeat=2)]
        self.assertEqual(peaks, [-.7, 0, 0, .7])
        self.assertEqual(max(peaks), values["PAIR peak"])
        self.assertAlmostEqual(.8-max(peaks), values["PAIR margin"])
        self.assertGreater(.5*(1+1), .8)
        self.assertAlmostEqual(max(peaks)*4.4, 3.08)
        self.assertAlmostEqual(values["PAIR loaded"], 3.08/1.015, places=5)
        self.assertAlmostEqual(.4*.0025+.04*.020+.0002, values["Interval error"])
        self.assertLessEqual(values["Interval error"], .002)

    def test_damped_frequency_and_duty(self):
        # Recompute roots via trace/determinant in (Y,M), independent of duty inversion.
        for c, frequencies, tails in [(30e-9, (40, 55, 65, 94.25), (0, .45, .90)),
                                      (10e-9, (135, 180, 270, 306), (1,))]:
            lo, hi = duty_limits(min(frequencies), max(frequencies), c)
            self.assertTrue(.04 < lo < hi < .95)
            for t in tails:
                for f in frequencies:
                    d = duty(f, c, t)
                    self.assertTrue(lo < d < hi)
                    trace = ((51/61)*2e-6*t-2e-6)/c
                    det = (1/51000 + 2e-6*t + d/(120 + 2200*37400/39600))/(1e6*c*c)
                    self.assertAlmostEqual(math.sqrt(4*det-trace**2)/(4*math.pi), f)
                    self.assertTrue(all(0 < tau < .17 for _, tau in corners(f, c, t)))
        self.assertGreater(duty_limits(135, 340, 10e-9)[1], .95)
        with self.assertRaises(ValueError):
            corners(400, 10e-9, 1)
        with self.assertRaises(ValueError):
            poles(10e-9, 10e-9, 1e6, 50e-6, 2.1e-6)
        self.assertLess(30e-9/(1e-6+1/100120), .003)

    def test_pwm_period(self):
        for c, freqs, returns in [(30e-9, range(40, 95), [0, .04, .25, .5, .75, .9]),
                                  (10e-9, range(135, 307), [1])]:
            for t in returns:
                for f in freqs:
                    measured_model, radius = switched_pole(f, c, t)
                    self.assertLess(abs(measured_model/f-1), .001)
                    self.assertAlmostEqual(radius, math.exp(-(1-(51/61)*round(3840*t)/3840)/(31250*1e6*c)), places=7)
        with self.assertRaises(ValueError):
            switched_pole(300, 10e-9, 1.3)

    def test_pitch_and_mix(self):
        self.assertEqual(bend(52, 24, 8, 0), 208)
        self.assertGreater(bend(52, 24, 90, 50), bend(52, 24, 8, 50))
        for fall in (8, 90):
            self.assertLess(1200*math.log2(bend(52, 24, fall, 900)/52), 1)
        self.assertAlmostEqual(48*2**.25, 57.08, places=2)
        self.assertLess(1200*math.log2(1+.002/1.05), 5)
        self.assertLess(640*1.85*15, 18000)
        self.assertLess(4*93750, 500000)
        self.assertEqual(sum(c[0] in "ks" or c.startswith("iACC") for c in IDS["P134-B"]["controls"]), 8)
        self.assertLess(.55+.20, .80)
        self.assertLess(.40+.35, .80)

    def test_corruptions(self):
        def reject(key, mutate):
            row = deepcopy(ROWS[key])
            mutate(row)
            with self.assertRaises(ValueError):
                audit(row)
        reject("P131-A", lambda r: r["controls"].pop())
        reject("P132-B", lambda r: r["delta"]["add"].reverse())
        reject("P133-B", lambda r: next(c for c in r["controls"] if c["id"] == "iNOISE").update(normal="0 V"))
        reject("P134-B", lambda r: r["population"]["links"][0]["signals"].remove("GND"))
        reject("P135-B", lambda r: r["population"]["channels"][0]["bypass"].clear())
        reject("P133-A", lambda r: next(a for a in r["population"]["channels"]
                                      if a["instance"] == "tankmux1")["unused"].clear())
        reject("P131-B", lambda r: r["population"]["lines"][0].update(order_code="C0000"))
        reject("P135-A", lambda r: r["sources"][0].update(date="2026-12-32"))

    def test_receipts(self):
        with (ROOT/"access.csv").open(newline="") as f:
            receipts = list(csv.DictReader(f))
        self.assertEqual({r["literal_mpn"] for r in receipts},
                         {"OPA4191IPWR", "TMUX6112PWR", "PCM3060PWR", "RP2354B"})
        for receipt in receipts:
            self.assertIn(receipt["url"], (ROOT/"engineering.md").read_text())
            blocked = receipt["response_host"] == "www.digikey.com"
            self.assertEqual(receipt["http"], "403" if blocked else "200")
            self.assertEqual(receipt["pdf_signature"], "0" if blocked else "1")
        self.assertEqual(len(receipts), 5)
        for row in ROWS.values():
            codec, = [l for l in row["population"]["lines"] if l["mpn"] == "PCM3060PWR"]
            self.assertIn("supplier refresh", {g["field"] for g in codec["gaps"]})


if __name__ == "__main__":
    unittest.main(verbosity=2)
