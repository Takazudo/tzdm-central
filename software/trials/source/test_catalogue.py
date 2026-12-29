"""Negative cases use copies only. No generated evidence or alternate input in the CLI."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from . import catalogue as cat


class Rejection(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for path in ("shared/instruments.jsonl", "curation/sets.json", "curation/choices.tsv",
                     "C01/records.json", "C01/P001-Core.md", "D01/records.json"):
            dest = self.root / path
            dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(cat.SOURCE / path, dest)
        shutil.copytree(cat.SOURCE / "D01/P001-Core", self.root / "D01/P001-Core")
        self.c = self.root / "C01/records.json"
        self.d = self.root / "D01/records.json"

    def reject(self, reason):
        with patch.object(cat, "SOURCE", self.root), self.assertRaisesRegex(ValueError, reason):
            cat.project()

    def test_superset(self):
        names, identities = cat.catalog()
        register = [json.loads(line)["id"] for line in
                    (self.root / "shared/instruments.jsonl").read_bytes().splitlines()]
        register.append("P999")
        names["P999"] = "Synthetic fixture"
        identities["P999-Core"] = {}
        report = cat.drift_report(register, names, identities)
        self.assertIn("P999", report["excludedStudies"])
        self.assertIn("P999-Core", report["excludedInstruments"])
        register[0] = "P999"
        with self.assertRaisesRegex(ValueError, "study sequence"):
            cat.drift_report(register, names, identities)

    def test_duplicates(self):
        self.c.write_text('[{"key":1,"key":2}]')
        self.reject("duplicate")
        self.c.write_text('[{"key":"P001-Core"},{"key":"P001-Core"}]')
        self.reject("duplicate")

    def test_group_order_and_membership(self):
        for path in (self.c, self.d):
            rows = json.loads(path.read_bytes())
            keys = [r["key"] for r in rows]
            path.write_text(json.dumps(rows[::-1]))
            group = cat.records(self.root, path.parent.name, keys)
            self.assertEqual([group[key] for key in keys], rows)
            for invalid in (rows[:-1], rows + [{"key": "P999-A"}]):
                path.write_text(json.dumps(invalid))
                with self.assertRaisesRegex(ValueError, "expected exactly"):
                    cat.records(self.root, path.parent.name, keys)

    def test_join_and_pins(self):
        c, d = json.loads(self.c.read_bytes()), json.loads(self.d.read_bytes())
        c[0]["patch"] = "Synthetic fixture"
        self.c.write_text(json.dumps(c))
        self.reject("circuit join")
        d[0]["circuit_sha256"] = cat.digest(c[0])
        self.d.write_text(json.dumps(d))
        self.reject("unreviewed source drift")

    def test_design(self):
        d = json.loads(self.d.read_bytes())
        d[0]["gesture"] = "Synthetic fixture"
        self.d.write_text(json.dumps(d))
        self.reject("unreviewed source drift")
        d[0]["layouts"].pop()
        self.d.write_text(json.dumps(d))
        self.reject("fronts")

    def test_fixture_and_case(self):
        c = json.loads(self.c.read_bytes())
        c[0]["scope"] = "fixture"
        self.c.write_text(json.dumps(c))
        self.reject("scope")
        c[0]["key"] = "p001-Core"
        self.c.write_text(json.dumps(c))
        self.reject("expected exactly")

    def test_missing_front(self):
        (self.root / "D01/P001-Core/Play-visual_evidence.svg").unlink()
        with patch.object(cat, "SOURCE", self.root), self.assertRaisesRegex(FileNotFoundError, "Play-visual"):
            cat.project()

    def test_missing_supplement(self):
        c = json.loads((cat.SOURCE / "C26/records.json").read_bytes())[0]
        d = json.loads((cat.SOURCE / "D26/records.json").read_bytes())[0]
        self.assertTrue(c.pop("supplemental"))
        c["supplemental"] = []
        d["circuit_sha256"] = cat.digest(c)
        study = json.loads((cat.SOURCE / "shared/instruments.jsonl").read_bytes().splitlines()[125])
        with self.assertRaisesRegex(ValueError, "control coverage"):
            cat.instrument(self.root, study, "Core", cat.catalog()[1][c["key"]], c, d, {}, {})

    def test_inheritance(self):
        c = json.loads(self.c.read_bytes())
        d = json.loads(self.d.read_bytes())
        c[2]["controls"].append(c[1]["controls"][-1])
        d[2]["circuit_sha256"] = cat.digest(c[2])
        study = json.loads((self.root / "shared/instruments.jsonl").read_bytes().splitlines()[0])
        with self.assertRaisesRegex(ValueError, "control IDs"):
            cat.instrument(self.root, study, "B", cat.catalog()[1]["P001-B"], c[2], d[2], {}, {})


if __name__ == "__main__":
    unittest.main()
