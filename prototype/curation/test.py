"""Exercise bad comparisons and shortlist drift without touching proposal files."""
import copy
import csv
import unittest

from check import HERE, burden, catalog, editorial, projection, validate_sets


class Choices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.names, _ = catalog()
        with (HERE / "choices.tsv").open(encoding="utf-8") as stream:
            cls.rows = list(csv.DictReader(stream, delimiter="\t"))
        cls.data = projection()

    def test_studies(self):
        self.assertEqual(len(self.data["decisions"]), 390)
        for change in (
            lambda a: a.pop(),
            lambda a: a.append(a[0]),
            lambda a: a[0].update(compare="P000"),
            lambda a: a[1].update(compare="P002"),
            lambda a: a[5].update(compare="P005"),
            lambda a: a[0].update(B="ready"),
            lambda a: a[0].update(reasonA=""),
            lambda a: a[2].update(reasonB=a[1]["reasonCore"]),
        ):
            rows = copy.deepcopy(self.rows)
            change(rows)
            with self.assertRaises(ValueError):
                editorial(self.names, rows)

    def test_sets(self):
        for change in (
            lambda s: s[0].update(hp=53),
            lambda s: s[1]["choices"].update({"P999-A": "bad link"}),
            lambda s: s[2]["choices"].update({"P001-B": "two versions"}),
        ):
            sets = copy.deepcopy(self.data["sets"])
            change(sets)
            with self.assertRaises(ValueError):
                validate_sets(self.data["decisions"], sets)
        rows = copy.deepcopy(self.data["decisions"])
        next(r for r in rows if r["key"] == "P020-Core")["newCandidates"] += 1
        with self.assertRaises(ValueError):
            validate_sets(rows, self.data["sets"])

    def test_identity_counts(self):
        line = dict(id="L1", manufacturer="Maker", mpn="A-1", package="P", order_code="C1",
                    supplier="LCSC", assembly="unresolved", gaps=[{"field": "assembly"}])
        lines = [line, dict(line, id="L2"), dict(line, id="L3", package="Q"),
                 dict(line, id="L4", order_code=None), dict(line, id="L5", mpn="A-2", order_code="C2")]
        counts = burden(dict(lines=lines, channels=[], fitted=5), {("Maker", "A-1", "P", "C1")})
        self.assertEqual((counts["reuseCandidates"], counts["newCandidates"], counts["unresolvedLines"],
                          counts["openLines"], counts["nonstandardLines"]), (1, 1, 2, 5, 5))


if __name__ == "__main__":
    unittest.main()
