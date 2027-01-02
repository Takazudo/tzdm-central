"""Round-trip the public wire formats, including reordered and branch-only terms."""
import json
import unittest

from prototype.index.packing import expand, fronts, search, unpack
from prototype.site.drawings import drawing, restore


class Projection(unittest.TestCase):
    def test_front(self):
        row = dict(key="P171-Core", name="Split Gong", family="mode-shapes", selected="Compact",
                   controls={"iIN": [["in", 6, False, []], "IN", False],
                             "oOUT": [["out", 6, True, []], "OUT", False]},
                   layouts=[dict(layout=layout, hp=9, w=45.32, h=128.5, screws=[[4, 3]],
                                 points=[["oOUT", 32, 54, 90], ["iIN", 6, 8, 0]])
                            for layout in ("Compact", "Play")])
        wire = json.loads(json.dumps(fronts([row])))
        self.assertEqual(len(wire["sizes"]), 1)
        self.assertEqual(len(wire["positions"]), 2)
        self.assertEqual(unpack(wire), [row])
        with self.assertRaises(ValueError):
            unpack(dict(wire, v=3))

    def test_search(self):
        rows = [dict(parts=parts) for parts in [[2, 0, 4], [0, 4, 3], [4, 2, 0], [1, 2, 3, 4]]]
        original = dict(versions=rows, terms=list("abcde"))
        wire = search(rows, original["terms"])
        self.assertEqual(expand(json.loads(json.dumps(wire))), original)
        self.assertEqual(expand(original), original)
        with self.assertRaises(ValueError):
            expand(dict(wire, v=3))
        wire["versions"][0]["parts"] = [[0, 99]]
        with self.assertRaises(ValueError):
            expand(wire)

    def test_micrometres(self):
        source = (b'<path id="metal" fill="#123" fill-rule="evenodd" d="M0 0 3.001 2 2 1zM1 2 1 3 2 1z"/>'
                  b'<path id="reference" d="M5 138v4m0 -2h50m0 -2v4" fill="none" stroke="black"/>')
        self.assertEqual(drawing("P170-B", source), source)
        encoded = drawing("P171-Core", source)
        self.assertIn(b"l3001 2000-1001-1000z", encoded)
        self.assertEqual(restore(encoded), source)
        with self.assertRaises(ValueError):
            drawing("P171-Core", source.replace(b"3.001", b"3.0001"))


if __name__ == "__main__":
    unittest.main()
