"""Read the delivered D30 drawings back and compare them with the records. Draws nothing."""
import copy
import json
import re
import unittest
from itertools import combinations
from xml.etree import ElementTree

import shapely as sh

from prototype.shared.designs import check_design

from .build import ROOT, circuits
from .fronts import ROOTS, adapter, plan, widths

NS = "{http://www.w3.org/2000/svg}"
ROWS = json.loads((ROOT / "records.json").read_text(encoding="utf-8"))
CIRCUITS = circuits()
PAIRS = list(zip(CIRCUITS, ROWS, strict=True))


def shape(path):
    """Fill the rings by the even-odd rule, as a browser does. Outer rings are larger than their holes."""
    rings = []
    for ring in path.rstrip("z").split("z"):
        xy = iter(map(float, ring[1:].split()))
        rings.append(sh.make_valid(sh.Polygon(list(zip(xy, xy, strict=True)))))
    depth = [sum(o.covers(r.representative_point()) and o.area > r.area for o in rings) for r in rings]
    levels = [sh.union_all([r for r, d in zip(rings, depth) if d == n]) for n in range(max(depth) + 1)]
    out = levels[0]
    for n, level in enumerate(levels[1:], 1):
        out = out.difference(level) if n % 2 else out.union(level)
    return out


def layouts():
    for c, row in PAIRS:
        study = json.loads((ROOT / row["width_history"]).read_text(encoding="utf-8"))
        for x in row["layouts"]:
            yield c, row, x, study[x["id"]]


class Delivered(unittest.TestCase):
    def test_records_follow_the_circuits(self):
        for c, row in PAIRS:
            check_design(row, c)
            self.assertEqual(row["tests"], "NOT RUN")
        self.assertEqual(sum(len(x["parts"]) for r in ROWS for x in r["layouts"]), 290)

    def test_every_view_exists_once(self):
        named = [x[v] for r in ROWS for x in r["layouts"] for v in ("visual_evidence", "plugged", "cut", "print")]
        self.assertEqual({p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.svg")}, set(named))
        self.assertEqual(len({(ROOT / n).read_bytes() for n in named}), 120)

    def test_holes_ink_and_plugs(self):
        for c, row, x, intent in layouts():
            hp, points, now = plan(c, x["id"] == "Play")
            with self.subTest(c["key"], layout=x["id"]):
                self.assertEqual((hp, points, now), (x["hp"], x["parts"], intent))
                panel, _ = adapter.build(c, hp, points, intent)
                bare = ElementTree.parse(ROOT / x["visual_evidence"]).getroot()
                metal, ink = (shape(bare.find(f".//*[@id='{i}']").get("d")) for i in ("metal", "print"))
                self.assertEqual(len(metal.interiors), len(points) + 2)
                self.assertTrue(metal.buffer(.002).covers(ink))
                holes = [sh.Polygon(r) for r in metal.interiors]
                for p in points:
                    self.assertEqual(sum(h.contains(sh.Point(p["x"], p["y"])) for h in holes), 1, p)
                cables = sh.union_all([sh.box(p["x"] - 2, p["y"], p["x"] + 2, 128.5) for p in points if p["control"][0] in "io"])
                for part, tx, ty, text, size in adapter.art.labels(panel):
                    glyph = adapter.art.text(tx, ty, text, size)
                    self.assertTrue(glyph.disjoint(cables), (part.ref, text))
                    self.assertLess(glyph.symmetric_difference(ink.intersection(sh.box(*glyph.bounds))).area, .01 * glyph.area, text)
                plugged = ElementTree.parse(ROOT / x["plugged"]).getroot()
                self.assertFalse(plugged.find(".//*[@id='cable-warning']").text)
                paper = ElementTree.parse(ROOT / x["print"]).getroot()
                self.assertIn("h50m", paper.find(".//*[@id='reference']").get("d"))
                self.assertEqual(paper.get("height"), "150mm")

    def test_fingers_have_room(self):
        size = {"i": (0, 5), "o": (0, 5), "s": (15.25, 5.5), "k": (0, 9), "b": (0, 9), "t": (3.2, 4.5)}
        for c, _, x, _ in layouts():
            grips = {}
            for p in x["parts"]:
                stroke, radius = size[p["control"][0]]
                grips[p["control"]] = sh.LineString([(p["x"], p["y"] - stroke), (p["x"], p["y"] + stroke + 1e-9)]), radius
            for (n, (a, r)), (m, (b, s)) in combinations(grips.items(), 2):
                self.assertGreaterEqual(a.distance(b) - r - s, .1 - 1e-5, (c["key"], x["id"], n, m))

    def test_same_words_everywhere(self):
        for c, _, _, intent in layouts():
            states = {k["id"]: k["states"] for k in c["controls"]}
            self.assertEqual(states.get("tMINOR", ["MINOR", "MAJOR"]), ["MINOR", "MAJOR"])
            self.assertEqual(intent["sectors"]["zones"].get("kROOT", ROOTS), ROOTS)
            self.assertEqual(len(ROOTS), 12)

    def test_faders_rise(self):
        for c, _, x, intent in layouts():
            for p, f in zip([p for p in x["parts"] if p["control"][0] == "s"], intent["faders"], strict=True):
                self.assertEqual((f["control"], f["high"]), (p["control"], 1 if p["rotation"] else 3))

    def test_hands_differ(self):
        for c, row in PAIRS:
            a, b = ({p["control"]: p for p in x["parts"]} for x in row["layouts"])
            main = [k for k in a if k[0] not in "io"]
            order = [sorted(main, key=lambda k: (d[k]["x"], d[k]["y"])) for d in (a, b)]
            turned = any(a[k]["rotation"] != b[k]["rotation"] for k in main)
            side = max(abs(a[k]["x"] / row["layouts"][0]["width_mm"] - b[k]["x"] / row["layouts"][1]["width_mm"]) for k in main)
            self.assertTrue(order[0] != order[1] or turned or side > .3, c["key"])

    def test_widths_are_the_narrowest_tried(self):
        for _, row in PAIRS:
            self.assertEqual(row["layouts"][0]["hp"], min(x["hp"] for x in row["layouts"]))
            tried = [t["hp"] for t in row["rejections"]]
            self.assertEqual(tried, list(range(tried[0], row["layouts"][0]["hp"])))
            self.assertTrue(all(t["limit"]["actual_mm"] < t["limit"]["required_mm"] for t in row["rejections"]))

    def test_texts_belong_to_one_version(self):
        for name in ("gesture", "reject_test"):
            self.assertEqual(len({r[name] for r in ROWS}), 15)
        review = (ROOT / "review.md").read_text(encoding="utf-8")
        for r in ROWS:
            self.assertEqual(len(re.findall(rf"^## {r['key']}$", review, re.M)), 1)


class Rejected(unittest.TestCase):
    """The same screen must stop a bad front."""

    def failures(self, key, second, change, hp=None):
        c = next(c for c in CIRCUITS if c["key"] == key)
        own, points, intent = plan(c, second)
        points = copy.deepcopy(points)
        change({p["control"]: p for p in points})
        report = adapter.diagnose(c, hp or own, points, dict(intent, faders=adapter.tracks(points)))
        return {m["check"] for m in report.failures()} | ({"warning"} if report.warnings else set())

    def test_two_faders_too_close(self):
        self.assertIn("reach", self.failures("P149-Core", False, lambda p: p["sTWO"].update(x=p["sONE"]["x"] + 10.9)))

    def test_upright_faders_cannot_stand_close(self):
        self.assertIn("orientation", self.failures("P150-Core", False, lambda p: p["sKEEP"].update(rotation=0)))

    def test_five_faders_do_not_fit_11_hp(self):
        def squeeze(p):
            for i, k in enumerate(("sONE", "sTWO", "sTHREE", "sFIVE", "sSEVEN")):
                p[k].update(x=round(5.55 + i * (widths.WIDTHS[11] - 11.1) / 4, 3))
            for i, k in enumerate(("iIN", "oOUT", "oMOVE")):
                p[k].update(x=7 + 20.7 * i)
        self.assertEqual(self.failures("P149-Core", False, squeeze, 11), {"reach"})

    def test_name_under_cable(self):
        c = next(c for c in CIRCUITS if c["key"] == "P150-Core")
        hp, points, intent = plan(c, False)
        self.assertTrue(adapter.diagnose(c, hp, points, dict(intent, offsets=[])).warnings)

    def test_dial_against_the_edge(self):
        self.assertTrue(self.failures("P148-Core", False, lambda p: p["bDEG1"].update(x=6)))


if __name__ == "__main__":
    unittest.main()
