#!/usr/bin/env python3
"""The table check must find each kind of misfit. No simulator."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import jacks  # noqa: E402

GATE_IN = {'direction': 'in', 'kinds': ['gate'], 'ohm': 100e3, 'safe_v': [-12, 12], 'high_v': 2, 'low_v': 1}
GATE_OUT = {'direction': 'out', 'kinds': ['gate'], 'ohm': 1000, 'volts': [0, 5], 'high_v': 5, 'low_v': 0}
CV_IN = {'direction': 'in', 'kinds': ['cv'], 'ohm': 100e3, 'safe_v': [-12, 12], 'full_v': 5}
PITCH_IN = {'direction': 'in', 'kinds': ['pitch'], 'ohm': 100e3, 'safe_v': [-12, 12]}


class Cable(unittest.TestCase):
    def test_good_gate(self):
        self.assertEqual(jacks.cable(GATE_OUT, GATE_IN), ([], []))

    def test_low_gate(self):
        self.assertEqual(len(jacks.cable(GATE_OUT | {'high_v': 1.8}, GATE_IN)[0]), 1)

    def test_gate_that_never_ends(self):
        self.assertEqual(len(jacks.cable(GATE_OUT | {'low_v': 1.5}, GATE_IN)[0]), 1)

    def test_heavy_load(self):
        self.assertEqual(len(jacks.cable(GATE_OUT | {'high_v': 3}, GATE_IN | {'ohm': 1000})[0]), 1)

    def test_unsafe_voltage(self):
        self.assertEqual(len(jacks.cable(GATE_OUT | {'volts': [-15, 15]}, GATE_IN)[0]), 1)

    def test_envelope_above_the_range_is_a_note(self):
        faults, notes = jacks.cable({'direction': 'out', 'kinds': ['cv'], 'ohm': 0, 'volts': [0, 8]}, CV_IN)
        self.assertEqual(faults, [])
        self.assertIn('CV depth at 81 %', notes[0])

    def test_pitch_loss_is_a_note(self):
        self.assertIn('12 cents', jacks.cable({'direction': 'out', 'kinds': ['pitch'], 'ohm': 1000, 'volts': [0, 5]}, PITCH_IN)[1][0])

    def test_incomplete_table(self):
        self.assertEqual(len(jacks.shape('x', {'IN': {'direction': 'in', 'kinds': ['gate'], 'ohm': 1, 'safe_v': [-1, 1]}})), 1)


if __name__ == '__main__':
    unittest.main()
