"""Run with python3 -B -m prototype.D32.test. Reads the delivered fronts back, draws nothing new."""
from copy import deepcopy
from functools import reduce
import json
import re
import unittest
from xml.etree import ElementTree

import shapely as sh

from prototype.shared.designs import check_design

from .build import C32, ROOT, circuits, evidence, squeeze
from .fronts import adapter, plan, widths

NS = "{http://www.w3.org/2000/svg}"
UP = {"tMINOR": ["MINOR", "MAJOR"], "tABOVE": ["ABOVE", "BELOW"], "tREV": ["REV", "FWD"]}


def rings(path):
    numbers = [list(map(float, ring[1:].split())) for ring in path.rstrip("z").split("z")]
    return [sh.make_valid(sh.Polygon(list(zip(r[::2], r[1::2])))) for r in numbers]


def ink(shapes, field):
    """White inside a small field, by the even-odd rule that the SVG names. shapely.build_area loses a letter here."""
    near = [s.intersection(field) for s in shapes if s.intersects(field)]
    return reduce(lambda a, b: a.symmetric_difference(b), near, sh.Polygon())


class Fronts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.circuits = {c["key"]: c for c in circuits()}
        cls.rows = {r["key"]: r for r in json.loads((ROOT/"records.json").read_text("utf-8"))}
        cls.studies = {k: json.loads((ROOT/k/"study.json").read_text("utf-8")) for k in cls.rows}

    def each(self):
        for key, row in self.rows.items():
            for layout in row["layouts"]:
                yield key, self.circuits[key], layout, self.studies[key][layout["id"]]

    def test_records_match_the_placement(self):
        self.assertEqual(list(self.rows), list(self.circuits))
        for key, c, layout, study in self.each():
            check_design(self.rows[key], c)
            self.assertEqual(plan(c, layout["id"] == "Play"), (layout["hp"], layout["parts"], study))
            report = adapter.diagnose(c, layout["hp"], layout["parts"], study)
            self.assertEqual((report.failures(), report.warnings), ([], []))
            for margin in report.margins():
                self.assertIn(margin, layout["margins"])
        self.assertEqual(sum(len(layout["parts"]) for *_, layout, _ in self.each()), 294)

    def test_faders_rise(self):
        for key, _, layout, study in self.each():
            turned = {p["control"]: p["rotation"] for p in layout["parts"]}
            for f in study["faders"]:
                self.assertEqual((f["high"], f["low"]), (1, 3) if turned[f["control"]] else (3, 1))
                self.assertEqual((f["positive"], f["negative"], f["dummy"]), ("B", "E", "L"))
        c = self.circuits["P156-Core"]
        hp, points, study = plan(c, False)
        study["faders"][1]["high"] = 3
        with self.assertRaisesRegex(ValueError, "track direction"):
            adapter.build(c, hp, points, study)

    def test_every_control_is_heard(self):
        for key, c, _, study in self.each():
            heard = {x for path in study["signal"] for x in path}
            self.assertLessEqual({p["id"] for p in c["controls"]}, heard, key)

    def test_names_are_printed_and_free(self):
        for key, c, layout, study in self.each():
            panel, _ = adapter.build(c, layout["hp"], layout["parts"], study)
            svg = ElementTree.parse(ROOT/layout["visual_evidence"])
            white = rings(svg.find(".//*[@id='print']").get("d"))
            self.assertEqual(len(rings(svg.find(".//*[@id='metal']").get("d"))), len(panel.parts)+3)
            cables = sh.union_all([sh.box(p.x-2, p.y, p.x+2, 128.5) for p in panel.parts if p.kind in adapter.art.JACKS])
            controls = {p["id"]: p for p in c["controls"]}
            printed = {}
            for part, x, y, text, size in adapter.art.labels(panel):
                glyph = adapter.art.text(x, y, text, size)
                field = sh.box(*glyph.bounds)
                self.assertLess(glyph.symmetric_difference(ink(white, field)).area, .02*glyph.area, (key, text))
                self.assertTrue(glyph.disjoint(cables), (key, text))
                printed.setdefault(part.ref, []).append(text)
            for ref, control in controls.items():
                self.assertEqual(control["states"], UP.get(ref, []))
                self.assertEqual([t for t in printed[ref] if t not in "+−"], [control["label"], *control["states"]])

    def test_files(self):
        named = {layout[v] for *_, layout, _ in self.each() for v in ("visual_evidence", "plugged", "cut", "print")}
        self.assertEqual({p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.svg")}, named)
        self.assertEqual(len({(ROOT/n).read_bytes() for n in named}), 120)
        for key, _, layout, _ in self.each():
            head = (ROOT/layout["cut"]).read_text("utf-8")[:300]
            self.assertIn(f'width="{layout["width_mm"]}mm" height="128.5mm"', head)
            text = (ROOT/self.rows[key]["comparison"]).read_text("utf-8")
            for link in re.findall(r"\]\(([^)#]+)", text):
                self.assertTrue((ROOT/key/link).exists(), (key, link))
            self.assertIn(f"## {key}\n", (ROOT/"review.md").read_text("utf-8"))

    def test_zone_marks(self):
        for key, c, layout, study in self.each():
            zones = study["sectors"]["zones"]
            self.assertEqual(zones["kROOT"], ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"])
            for ref, count in dict(sLEAP=8, sMOVE=8, kLENGTH=8, kTURNS=9, sREPEAT=9).items():
                self.assertEqual(len(zones.get(ref, range(count))), count)
        broken = deepcopy(plan(self.circuits["P156-Core"], False))
        broken[2]["sectors"]["zones"]["kROOT"].pop()
        with self.assertRaisesRegex(ValueError, "range must say"):
            adapter.diagnose(self.circuits["P156-Core"], *broken)

    def test_narrower_trials_fail(self):
        count = 0
        for key, row in self.rows.items():
            c, study, small = self.circuits[key], self.studies[key], row["layouts"][0]
            trial, = study["trials"]
            self.assertEqual(trial["parts"], squeeze(small["parts"], small["hp"], trial["hp"]))
            lower, failed = evidence.ladder(c, small, study["Compact"], study["trials"])
            self.assertEqual((lower, failed), (study["lower_hp"], row["rejections"]))
            self.assertEqual(failed[-1]["hp"], small["hp"]-1)
            count += len(failed)
        self.assertGreaterEqual(count, 15)

    def test_play_is_another_way_of_playing(self):
        """In Play both hands reach the two main controls. In Compact they share one hand."""
        for key, row in self.rows.items():
            evidence.distinct(self.circuits[key], row["layouts"])
            pair = self.studies[key]["Compact"]["pairs"][0]
            gaps = []
            for layout in row["layouts"]:
                spot = {p["control"]: (p["x"], p["y"]) for p in layout["parts"]}
                gaps.append(sh.Point(spot[pair[0]]).distance(sh.Point(spot[pair[1]])))
            self.assertGreater(abs(gaps[0]-gaps[1]), 1, (key, gaps))

    def test_collisions_are_found(self):
        c = self.circuits["P160-Core"]
        hp, points, study = plan(c, False)
        for ref, dx, check in (("sREPEAT", -2.5, "pitch"), ("tMINOR", -3, "reach"), ("kROOT", -8, "drape")):
            moved = [dict(p, x=p["x"]+dx) if p["control"] == ref else p for p in points]
            self.assertIn(check, {m["check"] for m in adapter.diagnose(c, hp, moved, study).failures()})
        for hp in (7, 8, 10, 12, 13):
            self.assertIn(hp, widths.WIDTHS)


if __name__ == "__main__":
    unittest.main()
