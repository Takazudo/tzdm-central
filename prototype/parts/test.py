"""Fast negative and accounting checks. The complete group sweep lives in check.py."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from prototype.parts.check import parse_args
from prototype.parts.identity import (CHECKED, HERE, LATEST_RECEIPT, OWNER_RECEIPT, QUANTIZER_RECEIPT,
                                      check_identities, check_source,
                                      owner_receipts, provider_checks, read, receipt_map, receipt_rows,
                                      reviewed_claims, route_id, token)
from prototype.parts.register import (build, checked_public_sources, count_lines, selected_set,
                                      selection, verify_matrix)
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
        for args in (["P001", "P001-A"], ["P001-A", "P001-A:Play"], ["P261"], ["P201-A", "P201-B"],
                     ["P139-Core", "P139-B:Play"],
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

    def test_receipts(self):
        access = provider_checks()
        reports = owner_receipts()
        self.assertEqual((len(access), len(reports["C27"]), len(reports["C28"])), (246, 5, 14))
        c28 = reports["C28"]
        self.assertEqual(sum(r["http"] == 200 for r in c28.values()), 12)
        reference = c28["https://www.ti.com/lit/ds/symlink/ref50.pdf"]
        self.assertEqual((reference["authority"], reference["accessed"], reference["http"]),
                         ("manufacturer", OWNER_RECEIPT, 200))
        self.assertEqual(len(set(reports["C28"]) - access.keys()), 1)
        for owner, expected in (("C27", 1), ("C28", 2)):
            rows = reports[owner]
            denied = [url for url, r in rows.items() if str(r["http"]) == "403"]
            self.assertEqual(len(denied), expected)
            for url in denied:
                self.assertEqual(access[url]["http"], "403")
                self.assertEqual(access[url]["checked_utc"], CHECKED)
                if owner == "C28":
                    self.assertIsNone(rows[url]["sha256"])
                    self.assertIsNone(rows[url]["bytes"])

    def test_line_sources(self):
        from prototype.parts.identity import check_group_sources, line_receipts
        reports = owner_receipts()
        for n in range(35, 53):
            group = f"C{n}"
            self.assertEqual(len(reports[group]["followups"]), 9 if n < 41 else 8 if n < 47 else 0)
            rows = read(HERE.parent / group / "records.json")
            check_group_sources(group, rows)
            rows[-1]["sources"][0]["locator"] += " drift"
            with self.assertRaisesRegex(ValueError, "changed source claims"):
                check_group_sources(group, rows)
        for bad in ("url", "accessed", "sha256"):
            entries = receipt_rows("C47/receipts.json")
            entries[0][bad] = entries[1]["url"] if bad == "url" else "2026-12-28"
            with patch("prototype.parts.identity.receipt_rows", return_value=entries):
                with self.assertRaises(ValueError):
                    line_receipts("C47", reports["C28"])

    def test_quantizer_receipts(self):
        first = {r["url"] for r in receipt_rows("parts/access.csv")}
        rows = receipt_rows("parts/quantizer-access.csv")
        self.assertEqual((len(rows), {r["checked_utc"] for r in rows}, {r["http"] for r in rows}),
                         (20, {QUANTIZER_RECEIPT}, {"200"}))
        # Two converter sheets were read again. Everything else is new.
        self.assertEqual({r["url"].rsplit("/", 1)[1] for r in rows if r["url"] in first},
                         {"ads8866.pdf", "dac80502.pdf"})
        changed = [dict(r, http="403") for r in rows]
        with patch("prototype.parts.identity.receipt_rows", side_effect=[receipt_rows("parts/access.csv"), changed]):
            with self.assertRaisesRegex(ValueError, "conflicting provider receipts"):
                provider_checks()

    def test_new_source_claim(self):
        rows = read(HERE.parent / "C34/records.json")
        rows[0]["sources"][0]["locator"] = "another page"
        reviewed_claims.cache_clear()
        self.addCleanup(reviewed_claims.cache_clear)
        with patch("prototype.parts.identity.read",
                   side_effect=lambda p: rows if p.parent.name == "C34" else read(p)):
            with self.assertRaisesRegex(ValueError, "source claims in C29–C34"):
                reviewed_claims()

    def test_invalid_receipts(self):
        source = next(s for s in self.row["sources"] if s["authority"] == "manufacturer")
        url = source["url"]
        row = provider_checks()[url]
        self.assertEqual(check_source(source, {url: row}), url)
        for bad in ({}, {url: dict(row, checked_utc="2026-12-16")},
                    {url: dict(row, url=url + "/other")}):
            with self.assertRaises(ValueError):
                check_source(source, bad)
        for change in (dict(checked_utc="2026-02-29"), dict(checked_utc="20261228"),
                       dict(checked_utc=LATEST_RECEIPT), dict(http="201")):
            with self.assertRaises(ValueError):
                receipt_map([dict(row, **change)], CHECKED)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            receipt_map([row, dict(row, http="403")], CHECKED)
        with self.assertRaises(ValueError):
            check_source(dict(source, date=LATEST_RECEIPT), {url: row})
        with self.assertRaises(ValueError):
            check_source(dict(source, url="https://github.com/unreviewed"), {})

    def test_project_references(self):
        access = provider_checks()
        sources = self.row["sources"]
        project = next(s for s in sources if s["id"] == "design-C7501626")
        private = next(s for s in sources if "/.claude/" in s["url"])
        primary = next(s for s in sources if s["authority"] == "manufacturer")
        supplier = next(s for s in sources if s["authority"] == "supplier")
        self.assertEqual(checked_public_sources([project, private], access),
                         [project, dict(private, url=None)])
        fake = project["url"].replace(project["revision"], "0" * 40)
        for bad in (dict(primary, url=fake), dict(primary, url=project["url"]),
                    dict(project, url=fake), dict(project, url=project["url"] + "#L9"),
                    dict(project, authority="manufacturer"), dict(project, authority="supplier"),
                    dict(project, verdict="UNSOURCED"), dict(private, verdict="NEEDS BENCH"),
                    dict(project, locator="other part"), dict(primary, url=supplier["url"])):
            with self.subTest(source=bad["id"], url=bad["url"]):
                with self.assertRaisesRegex(ValueError, "unreviewed"):
                    check_source(bad, access)
                with self.assertRaisesRegex(ValueError, "unreviewed"):
                    checked_public_sources([project, bad], access)

    def test_register_rejects_forged_primary_before_export(self):
        # Inject after recipe validation, at the register boundary.
        row = deepcopy(self.row)
        source = next(s for s in row["sources"] if s["authority"] == "manufacturer")
        source["url"] = "https://github.com/Takazudo/tzdm-fake/blob/" + "a" * 40 + "/data.pdf"
        with patch("prototype.parts.register.group_rows", return_value=[row]), \
                patch("prototype.parts.register.export_bom") as export:
            with self.assertRaisesRegex(ValueError, "unreviewed project reference"):
                build(directory=HERE)
            export.assert_not_called()

    def test_owner_collision(self):
        reports = owner_receipts()
        url = next(url for url, r in reports["C27"].items() if r["http"] == "403")
        reports["C28"][url]["http"] = 200
        rows = [list(group.values()) for group in reports.values()]
        with patch("prototype.parts.identity.receipt_rows", side_effect=rows):
            with self.assertRaisesRegex(ValueError, "conflicting owner receipts"):
                owner_receipts()

    def test_supplier_namespace(self):
        line = self.row["population"]["lines"][0]
        self.assertEqual(line["supplier"], "JLCPCB")
        other = dict(line, supplier="LCSC", mpn="Other", suffix="Other")
        with self.assertRaisesRegex(ValueError, "identity collision"):
            check_identities({"a": line, "b": other})
        check_identities({"a": line, "b": dict(other, supplier="DigiKey")})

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
