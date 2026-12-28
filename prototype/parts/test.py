"""Fast negative and accounting checks. The complete group sweep lives in check.py."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from prototype.parts.check import parse_args
from prototype.parts.identity import HERE, check_identities, read, route_id, token
from prototype.parts.register import count_lines, selected_set, selection, verify_matrix
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit


class Parts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ids = catalog()[1]
        cls.row = read(HERE.parent / "C01/records.json")[0]

    def test_selection(self):
        self.assertEqual(selection(["P001", "P130-B:Play"], self.ids),
                         {"P001-Core": "Compact", "P130-B": "Play"})
        for args in (["P001", "P001-A"], ["P001-A", "P001-A:Play"], ["P131"],
                     ["P012:"], ["P003:Wide"], ["P001-D"], ["P001-B:Play:Compact"]):
            with self.assertRaises(ValueError):
                selection(args, self.ids)

    def test_repeated_select_flags(self):
        args = parse_args(["--select", "P001", "P038-B:Play", "--select", "P130-A"])
        self.assertEqual(selection(args.select, self.ids),
                         {"P001-Core": "Compact", "P038-B": "Play", "P130-A": "Compact"})
        for other in ("P001", "P001-Core:Play", "P001-A"):
            with self.subTest(other=other), self.assertRaisesRegex(ValueError, "only once"):
                repeated = parse_args(["--select", "P001", "--select", other])
                selection(repeated.select, self.ids)

    def test_assembly(self):
        r = self.row
        routes = {route_id(x): token(x) for x in r["population"]["lines"]}
        result = [selected_set([r], {r["key"]: layout}, routes, {}) for layout in ("Compact", "Play")]
        for s in result:
            self.assertEqual(s["proposed"], len(r["population"]["needs"]))
            self.assertEqual(s["proposed"], sum(s["by_assembly"].values()))
            self.assertEqual(s["proposed"], sum(x["qty"] for x in s["routes"].values()))
            self.assertGreater(sum(s["separate_extras"].values()), 0)
            self.assertEqual(len(s.pop("choices")), 1)
        self.assertEqual(*result)

    def test_collision(self):
        a = self.row["population"]["lines"][0]
        for change in (dict(manufacturer="Other"), dict(mpn="New", suffix="New"),
                       dict(package="Other"), dict(suffix="Wrong")):
            b = dict(a, **change)
            with self.assertRaises(ValueError):
                check_identities({route_id(x): x for x in (a, b)})

    def test_accounting(self):
        for mutate in (lambda p: p["lines"].pop(),
                       lambda p: p["lines"].append(p["lines"][0]),
                       lambda p: p["needs"].pop(),
                       lambda p: p["lines"][0].update(qty=True)):
            r = deepcopy(self.row)
            mutate(r["population"])
            with self.assertRaises(ValueError):
                count_lines(r)

    def test_contract(self):
        for mutate in (lambda p: p["channels"][0].update(capacity=99),
                       lambda p: p["channels"][0].update(bypass=[]),
                       lambda p: p["links"].pop(),
                       lambda p: p["lines"][0].update(controls=["iCLK"]),
                       lambda p: p["lines"][0].update(evidence=["missing"])):
            r = deepcopy(self.row)
            mutate(r["population"])
            with self.assertRaises(ValueError):
                check_circuit(r, self.ids[r["key"]])

    def test_matrix(self):
        with self.assertRaisesRegex(ValueError, "nonreciprocal"):
            verify_matrix(dict(options={"A": dict(routes={"p": 2})},
                               candidates={"p": dict(where_used={"A": 1})}))


if __name__ == "__main__":
    unittest.main()
