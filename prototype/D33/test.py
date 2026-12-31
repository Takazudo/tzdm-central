"""Read the delivered drawings back and measure them without the placement code or the screens of panel-tools."""
import copy
import json
import re
import unittest
from itertools import combinations
from xml.etree import ElementTree

import shapely as sh

from prototype.shared.contract import digest
from prototype.shared.designs import check_design
from .build import C33, HERE, adapter, evidence, plan
from .fronts import SOURCES, ZONES

NS = "{http://www.w3.org/2000/svg}"
CIRCUITS = {c["key"]: c for c in json.loads((C33 / "records.json").read_text())}
ROWS = json.loads((HERE / "records.json").read_text())
FRONTS = [(CIRCUITS[r["key"]], r, lay) for r in ROWS for lay in r["layouts"]]
# Radius of the finger or plug, half of the travel, size of the hole.
SHAPES = {"i": (5, 0, (7, 7)), "o": (5, 0, (7, 7)), "k": (9, 0, (7, 7)), "s": (5.5, 15.25, (3, 38)), "t": (4.5, 3.2, (5.8, 5.8))}


def drawing(name, ident=None):
    doc = ElementTree.parse(HERE / name).getroot()
    return doc if ident is None else doc.find(f".//*[@id='{ident}']").get("d")


def area(path):
    rings = [[float(v) for v in r.replace("M", " ").split()] for r in path.split("z") if r.strip()]
    shapes = [sh.make_valid(sh.Polygon(list(zip(r[::2], r[1::2])))) for r in rings]
    return sh.symmetric_difference_all(shapes)           # even-odd filling, as in the drawing


def grip(p):
    radius, travel, _ = SHAPES[p["control"][0]]
    axis = sh.LineString([(p["x"], p["y"] - travel), (p["x"], p["y"] + travel)]) if travel else sh.Point(p["x"], p["y"])
    return axis.buffer(radius)


class Drawings(unittest.TestCase):
    def test_every_control_has_its_hole_and_nothing_else_is_cut(self):
        cuts = set()
        for c, _, lay in FRONTS:
            path = drawing(lay["cut"], "metal")
            cuts.add(path)
            metal = max(sh.get_parts(area(path)), key=lambda part: part.area)
            self.assertEqual(len(metal.interiors), len(c["controls"]) + 2, c["key"])
            for p in lay["parts"]:
                hole = next(sh.Polygon(r) for r in metal.interiors if sh.Polygon(r).contains(sh.Point(p["x"], p["y"])))
                w, h = SHAPES[p["control"][0]][2]
                for found, wanted in zip(hole.bounds, (p["x"] - w / 2, p["y"] - h / 2, p["x"] + w / 2, p["y"] + h / 2)):
                    self.assertAlmostEqual(found, wanted, delta=.002)
        self.assertEqual(len(cuts), 30)

    def test_the_four_drawings_show_the_same_front(self):
        for c, _, lay in FRONTS:
            for ident in ("metal", "print"):
                views = [v for v in ("visual_evidence", "plugged", "print") if v != "print" or ident == "metal"]
                self.assertEqual(len({drawing(lay[v], ident) for v in views}), 1, c["key"])
            self.assertEqual(drawing(lay["visual_evidence"]).get("height"), "128.5mm")

    def test_fingers_and_plugs_do_not_collide(self):
        for c, _, lay in FRONTS:
            grips = {p["control"]: grip(p) for p in lay["parts"]}
            for (a, one), (b, two) in combinations(grips.items(), 2):
                self.assertGreaterEqual(one.distance(two), .09, f"{c['key']} {lay['id']} {a} {b}")
            for ref, shape in grips.items():
                self.assertGreater(shape.bounds[0], 0, ref)
                self.assertLess(shape.bounds[2], lay["width_mm"], ref)

    def test_straight_leads_hide_no_ink_of_a_name_or_state(self):
        for c, _, lay in FRONTS:
            hp, points, intent = plan(c, lay["id"] == "Play")
            panel, _ = adapter.build(c, hp, points, intent)
            opaque = sh.union_all([sh.box(p["x"] - 2, p["y"], p["x"] + 2, 128.5) for p in points if p["control"][0] in "io"]
                                  + [sh.Point(p["x"], p["y"]).buffer({"k": 6}.get(p["control"][0], 4)) for p in points if p["control"][0] != "s"])
            ink = area(drawing(lay["visual_evidence"], "print"))
            printed, height = {}, {}
            for part, x, y, text, size in adapter.art.labels(panel):
                printed.setdefault(part.ref, []).append(text)
                height.setdefault(part.ref, []).append(y)
                glyph = adapter.art.text(x, y, text, size)
                self.assertTrue(glyph.disjoint(opaque), f"{c['key']} {lay['id']} {text}")
                self.assertLess(glyph.difference(ink).area, .01 * glyph.area, f"{c['key']} {text} is not in the drawing")
            self.assertEqual(printed, {k["id"]: [k["label"], *k["states"]] for k in c["controls"]})
            for k in (k for k in c["controls"] if k["id"][0] == "t"):
                name, top, low = height[k["id"]]
                lever = next(p["y"] for p in points if p["control"] == k["id"])
                self.assertTrue(name < top < lever < low, f"{c['key']} {lay['id']} {k['id']}")


class Meaning(unittest.TestCase):
    def test_the_numbers_on_a_dial_are_the_zones_of_the_circuit(self):
        for c in CIRCUITS.values():
            zoned = {k["id"]: k["range"] for k in c["controls"] if "zones" in k["range"]}
            zones = ZONES[c["key"][:4]]
            self.assertEqual(zoned.keys(), zones.keys())
            for ref, text in zoned.items():
                count, values = re.fullmatch(r"(\d+) zones: (.+)", text).groups()
                self.assertEqual([v.split()[0] for v in values.split(", ")], zones[ref])
                self.assertEqual(int(count), len(zones[ref]))

    def test_every_control_reaches_an_output(self):
        for c, row, lay in FRONTS:
            paths = json.loads((HERE / row["width_history"]).read_text())[lay["id"]]["signal"]
            self.assertEqual({k["id"] for k in c["controls"]}, {i for p in paths for i in (p[0], p[-1])}, c["key"])
        for table in SOURCES.values():
            self.assertTrue(all(out.startswith("o") for out in table))

    def test_texts_belong_to_one_version(self):
        for field in ("gesture", "reject_test"):
            self.assertEqual(len({r[field] for r in ROWS}), 15)
        review = (HERE / "review.md").read_text()
        parts = re.split(r"^## (P\d+-\w+)$", review, flags=re.M)[1:]
        self.assertEqual(parts[::2], list(CIRCUITS))
        self.assertEqual(len(set(parts[1::2])), 15)


class Refusals(unittest.TestCase):
    def setUp(self):
        self.circuit, self.row = CIRCUITS["P161-A"], ROWS[1]

    def test_delivered_rows_pass(self):
        for r in ROWS:
            check_design(r, CIRCUITS[r["key"]])
            evidence.distinct(CIRCUITS[r["key"]], r["layouts"])

    def test_a_changed_circuit_makes_the_front_stale(self):
        changed = copy.deepcopy(self.circuit)
        changed["controls"][0]["function"] += " again"
        self.assertNotEqual(digest(changed), self.row["circuit_sha256"])
        with self.assertRaisesRegex(ValueError, "stale circuit"):
            check_design(self.row, changed)

    def test_a_stretched_copy_is_not_a_second_front(self):
        clone = copy.deepcopy(self.row["layouts"])
        clone[1]["parts"] = [dict(p, x=p["x"] * 1.5) for p in clone[0]["parts"]]
        with self.assertRaisesRegex(ValueError, "rescaled clone"):
            evidence.distinct(self.circuit, clone)

    def test_a_dial_pushed_to_the_fader_is_refused(self):
        hp, points, intent = plan(self.circuit, True)
        self.assertFalse(adapter.diagnose(self.circuit, hp, points, intent).failures())
        next(p for p in points if p["control"] == "kDIV")["x"] += 6
        failed = {m["check"] for m in adapter.diagnose(self.circuit, hp, points, intent).failures()}
        self.assertIn("reach", failed)


if __name__ == "__main__":
    unittest.main()
