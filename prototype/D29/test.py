"""Read the delivered drawings back and compare them with C29 and the placements. Run from the repository root."""
import json
import unittest
from importlib import import_module
from xml.etree import ElementTree

import shapely as sh

from prototype.C29 import decide
from prototype.shared.designs import check_design
from .build import ROOT, VIEWS, circuits, evidence
from .fronts import NATURALS, ROOT as NAMES, SHARPS, ZONES, adapter, plan, trials

NS = "{http://www.w3.org/2000/svg}"
sectors = import_module("prototype.panel-tools.sectors")


def outline(path):
    """The generator writes closed rings as M x y ... z."""
    rings = []
    for ring in path.rstrip("z").split("z"):
        numbers = iter(map(float, ring[1:].split()))
        rings.append(sh.LinearRing(list(zip(numbers, numbers, strict=True))))
    # Letters such as V touch themselves after rounding to 0.001 mm.
    return sh.build_area(sh.node(sh.MultiLineString(rings)))


def ink(path, ident="print"):
    return outline(ElementTree.parse(path).getroot().find(f".//*[@id='{ident}']").get("d"))


class Fronts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads((ROOT / "records.json").read_text(encoding="utf-8"))
        cls.pairs = list(zip(circuits(), cls.rows, strict=True))
        cls.fronts = [(c, x, *plan(c, x["id"] == "Play")) for c, row in cls.pairs for x in row["layouts"]]

    def test_records_match_circuits_and_placements(self):
        self.assertEqual(len(self.fronts), 30)
        for c, row in self.pairs:
            check_design(row, c)
            evidence.distinct(c, row["layouts"])
            study = json.loads((ROOT / row["width_history"]).read_text(encoding="utf-8"))
            self.assertEqual(study["trials"], trials(c))
            for x in row["layouts"]:
                self.assertEqual((x["hp"], x["parts"], study[x["id"]]), plan(c, x["id"] == "Play"))

    def test_every_control_has_its_hole_and_its_name(self):
        for c, x, hp, points, study in self.fronts:
            with self.subTest(c["key"] + x["id"]):
                panel, _ = adapter.build(c, hp, points, study)
                metal, printed = (ink(ROOT / x["visual_evidence"], i) for i in ("metal", "print"))
                holes = [sh.Polygon(r) for r in metal.interiors]
                self.assertEqual(len(holes), len(c["controls"]) + 2)
                cables = sh.union_all([sh.box(p.x-2, p.y, p.x+2, panel.h) for p in panel.parts if p.kind in ("in", "out")])
                for control in c["controls"]:
                    p = panel[control["id"]]
                    self.assertTrue(any(h.contains(sh.Point(p.x, p.y)) for h in holes))
                    texts = [t for q, _, _, t, _ in adapter.art.labels(panel) if q is p]
                    self.assertEqual([t for t in texts if t not in "\u2212+"], [control["label"], *control["states"]])
                # A round name field can reach into the box of a neighbouring zone number.
                marks = sh.union_all(list(sectors.zone_marks(panel, study["sectors"]["zones"]).values())) if "sectors" in study else sh.Point()
                for _, u, v, text, size in adapter.art.labels(panel):
                    glyph = adapter.art.text(u, v, text, size)
                    self.assertTrue(glyph.disjoint(cables), text)
                    seen = printed.intersection(sh.box(*glyph.bounds)).difference(marks.buffer(.002))
                    self.assertLess(glyph.symmetric_difference(seen).area, .01 * glyph.area, text)

    def test_zone_marks_are_printed(self):
        for c, x, hp, points, study in self.fronts:
            zones = ZONES.get(int(c["key"][1:4]))
            self.assertEqual(study.get("sectors", {}).get("zones"), zones)
            if zones:
                panel, _ = adapter.build(c, hp, points, study)
                marks = sh.union_all(list(sectors.zone_marks(panel, zones).values()))
                self.assertLess(marks.difference(ink(ROOT / x["visual_evidence"]).buffer(.002)).area, .001 * marks.area)

    def test_zone_names_agree_with_the_note_decision(self):
        self.assertEqual([i for i, n in enumerate(NAMES) if n], sorted(decide.MAJOR[1]))
        for order in (decide.MAJOR, decide.MINOR):
            self.assertEqual([str(len(s)) for s in order], ZONES[142]["sSPARSE"])
        self.assertEqual(len(ZONES[145]["kDIV"]), 20)
        for i, name in enumerate(ZONES[145]["kDIV"]):
            self.assertIn(name, ("", str(i + 5)))

    def test_doors_lie_like_a_keyboard(self):
        order = "tC tCS tD tDS tE tF tFS tG tGS tA tAS tB".split()
        for c, x, _, points, _ in self.fronts:
            if c["key"].startswith("P141"):
                at = {p["control"]: p for p in points}
                axis = [at[t]["x"] if x["id"] == "Play" else -at[t]["y"] for t in order]
                self.assertEqual(axis, sorted(axis))
                self.assertEqual(len({at[t]["x" if x["id"] == "Compact" else "y"] for t in NATURALS}), 1)
                self.assertEqual(len({at[t]["x" if x["id"] == "Compact" else "y"] for t in SHARPS}), 1)

    def test_files(self):
        named = {ROOT / x[view] for _, row in self.pairs for x in row["layouts"] for view in VIEWS}
        self.assertEqual((len(named), named), (120, set(ROOT.rglob("*.svg"))))
        self.assertEqual(len({p.read_bytes() for p in named}), 120)
        for _, x, *_ in self.fronts:
            metal = {ElementTree.parse(ROOT / x[v]).getroot().find(".//*[@id='metal']").get("d") for v in VIEWS}
            self.assertEqual(len(metal), 1)

    def test_a_moved_jack_is_refused(self):
        c, _, hp, points, study = self.fronts[0]
        moved = [dict(p, y=p["y"] - 20) if p["control"] == "iIN" else p for p in points]
        report = adapter.diagnose(c, hp, moved, study)
        self.assertTrue(report.failures())


if __name__ == "__main__":
    unittest.main()
