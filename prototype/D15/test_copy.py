"""Protect the instructions read by the player after guide compilation."""
import json
import unittest

from prototype.site.compiler import guide
from .build import ROOT


def check_copy(design, paragraphs):
    key = design["key"]
    choice = design["selection_reason"]
    text = " ".join(paragraphs)
    for layout in design["layouts"]:
        if layout["grouping"] not in choice:
            raise ValueError(key+" changed a front legend or grouping")
    if key == "P072-B":
        for phrase in ("UP to the right names the switch", "BOTH at the upper end",
                       "UP at the lower end", "contact check remains unrun"):
            if phrase not in text:
                raise ValueError(key+" missing switch instruction")
    if key == "P073-Core":
        for phrase in ("leave TRIG open", "external clock to TRIG", "Slow the clock further",
                       "only if both settle", "1,000 time-aligned settled pairs"):
            if phrase not in text:
                raise ValueError(key+" incomplete clock or settling instructions")
    if key == "P074-B":
        if "Set LIMIT high" not in text or "bottom of the panel" not in choice or "LIMIT low" in choice:
            raise ValueError(key+" ambiguous freeze setting")


class PlayingCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {d["key"]: d for d in json.loads((ROOT/"records.json").read_text())}
        cls.notes = {k: guide(ROOT/d["comparison"]) for k, d in cls.rows.items()}

    def test_guides(self):
        for key, d in self.rows.items():
            with self.subTest(key=key):
                check_copy(d, self.notes[key])

    def test_changed_legend(self):
        for key, label in (("P071-B", "REST"), ("P073-Core", "LINK"),
                           ("P074-B", "STOP"), ("P075-B", "RECOIL")):
            d = self.rows[key]
            broken = d["selection_reason"].replace(label, label[0].lower()+label[1:])
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "legend"):
                check_copy(dict(d, selection_reason=broken), self.notes[key])

    def test_freeze_conflict(self):
        d = self.rows["P074-B"]
        broken = d["selection_reason"]+" Leave LIMIT low and clear."
        with self.assertRaisesRegex(ValueError, "freeze"):
            check_copy(dict(d, selection_reason=broken), self.notes[d["key"]])

    def test_missing_or_false_guidance(self):
        for key, phrase in (("P073-Core", "external clock to TRIG"), ("P073-Core", "only if both settle"),
                            ("P072-B", "BOTH at the upper end"), ("P072-B", "contact check remains unrun")):
            broken = [s.replace(phrase, "checked") for s in self.notes[key]]
            with self.subTest(phrase=phrase), self.assertRaises(ValueError):
                check_copy(self.rows[key], broken)


if __name__ == "__main__":
    unittest.main()
