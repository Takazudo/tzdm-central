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
        self.assertEqual(len(self.data["decisions"]), 780)
        at = {r["id"]: i for i, r in enumerate(self.rows)}
        for change in (
            lambda a: a.pop(),
            lambda a: a[at["P140"]].update(compare="P095"),
            lambda a: a[at["P135"]].update(compare="P137"),
            lambda a: a[at["P138"]].update(compare="P136"),
            lambda a: a[at["P151"]].update(compare="P152"),
            lambda a: a[at["P169"]].update(compare="P167"),
            lambda a: a[at["P171"]].update(compare="P187"),
            lambda a: a[at["P203"]].update(compare="P201"),
            lambda a: a[at["P234"]].update(compare="P248"),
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

    def test_playing_advice(self):
        reasons = {r["key"]: r["reason"] for r in self.data["decisions"]}
        # Pin the gesture and signal distinctions at the public export boundary.
        expected = {
            "P141-Core": ("lever per semitone",),
            "P139-B": ("SEND", "TEXT", "self-ducking"),
            "P140-A": ("ENV", "RELCV", "direct CV"),
            "P140-B": ("SEND", "RET", "TRIM"),
            "P018-Core": ("AMTA and AMTB", "fixed-duration trigger packets by hand"),
            "P019-Core": ("WAIT fader", "EDIT unpatched", "DEPTH only scales EDIT"),
            "P033-A": ("recording at SOURCE time the sparks", "GRAIN keeps the internal noise"),
            "P037-Core": ("fade BAND", "dry signal minus BAND", "shared corner frequency",
                          "half the input amplitude at shallow SLOPE", "a quarter at steep SLOPE"),
            "P040-A": ("LINK changes the BOTTOM fader from negative threshold to makeup gain",
                       "TOP takes over both limits"),
        }
        for key, details in expected.items():
            with self.subTest(key=key):
                for detail in details:
                    self.assertIn(detail, reasons[key])
        first = next(s for s in self.data["sets"] if s["id"] == "first")
        advice = first["choices"]["P037-Core"]
        self.assertIn("residual sound in BAND", advice)
        self.assertIn("add REST at equal gain", advice)
        self.assertNotIn("mute", (advice + reasons["P037-Core"]).lower())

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
