"""Isolated corruption tests against a fresh, repository-validated register."""
import csv
import json
import sys
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from prototype.parts.identity import HERE, read
from prototype.parts.register import build, compact, export_bom
from prototype.parts.verify_export import compare_index, verify_pair
from prototype.shared.contract import digest


class Export(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expected = build()
        cls.row = next(r for r in read(HERE.parent / "C06/records.json") if r["key"] == "P026-Core")
        cls.expand = staticmethod(run_path(str(HERE.parent / "circuit-tools/validate.py"))["expanded_csv"])

    def test_instance_totals(self):
        # Count CSV instances once, independently of group_qty and the builder.
        fields = ("manufacturer", "mpn", "suffix", "package", "supplier", "order_code")

        def identity(row):
            return tuple(row[k] or "" for k in fields)

        candidates = self.expected["candidates"]
        routes = {identity(row): rid for rid, row in candidates.items()}
        self.assertEqual(len(routes), len(candidates))
        coverage = Counter()
        for key, option in self.expected["options"].items():
            with self.subTest(key=key):
                path = HERE.parent / option["owner"] / option["csv"]
                with path.open(encoding="utf-8", newline="") as stream:
                    rows = list(csv.DictReader(stream))
                opened = [r for r in rows if json.loads(r["gaps"])]
                counts = dict(lines=len({r["line"] for r in rows}), proposed=len(rows),
                              open_lines=len({r["line"] for r in opened}), with_gaps=len(opened))
                for name, value in counts.items():
                    self.assertEqual(option[name], value)
                assembly = Counter(r["assembly"] for r in rows)
                self.assertEqual(assembly, option["assembly"])
                self.assertEqual(Counter(routes[identity(r)] for r in rows), option["routes"])
                coverage.update(counts, unresolved=assembly["unresolved"])
            if key == "P140-B":
                self.assertEqual((coverage["lines"], coverage["proposed"]), (67205, 87078))
            if key == "P170-B":
                self.assertEqual(coverage, dict(lines=78293, proposed=102259, open_lines=76654,
                                                with_gaps=100620, unresolved=100530))
        self.assertEqual(coverage, dict(lines=118240, proposed=151926, open_lines=116601,
                                        with_gaps=150287, unresolved=150197))

    def test_index(self):
        # Round trip through JSON so counters, sets of keys and nested lists
        # cannot share state with the trusted register.
        index = json.loads(compact(self.expected))
        compare_index(index, self.expected)
        route = next(t for t, r in index["candidates"].items() if not r["order_code"])
        gap = next(g for g, r in index["gaps"].items()
                   if r["route"] == route and r["field"] == "order_code")
        for section, mutation in (
            ("owner_receipts", lambda x: x["C28"].clear()),
            ("access", lambda x: x.pop(next(iter(x)))),
            ("gaps", lambda x: x[gap].update(resolve="resolved")),
            ("gaps", lambda x: x[gap].update(consequence="none")),
            ("candidates", lambda x: x[route].update(order_code="invented")),
            ("candidates", lambda x: x[route]["evidence"].clear()),
            ("candidates", lambda x: x[route]["open_fields"].clear()),
            ("by_mpn", lambda x: x.pop("SSI2164S-TU")),
        ):
            with self.subTest(section=section, mutation=mutation):
                changed = dict(index)
                changed[section] = deepcopy(index[section])
                mutation(changed[section])
                self.assertNotEqual(changed[section], index[section])
                with self.assertRaisesRegex(ValueError, section):
                    compare_index(changed, self.expected)

    def test_pair(self):
        key = self.row["key"]
        info = self.expected["options"][key]
        access = self.expected["access"]
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            export_bom(path, "C06", self.row, access)
            verify_pair(path, key, info, access, self.expand)
            # Change a specification while preserving every instance and line ID.
            changed = deepcopy(self.row)
            changed["population"]["lines"][0]["value_spec"] = "different specification"
            export_bom(path, "C06", changed, access)
            forged = deepcopy(self.expected)
            forged["options"][key]["digest"] = digest(changed)
            with self.assertRaisesRegex(ValueError, "options"):
                compare_index(forged, self.expected)
            with self.assertRaisesRegex(ValueError, "standalone JSON"):
                verify_pair(path, key, info, access, self.expand)
            # Even given the forged digest, the original CSV contradicts the JSON.
            with self.assertRaisesRegex(ValueError, "CSV differs from JSON"):
                verify_pair(path, key, forged["options"][key], access, self.expand)


if __name__ == "__main__":
    unittest.main()
