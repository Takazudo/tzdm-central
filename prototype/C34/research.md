# Real modules that this group was compared with

Read on 31 December 2026 on the makers' own pages. Only published behaviour is used. No circuit or panel was copied.

| Module | What the maker says | What this group does differently |
| --- | --- | --- |
| [Doepfer A-156 Dual Quantizer](https://doepfer.de/a156.htm) | Two channels for 0…+10 V. Switches choose semitones, major, minor and chords. An open trigger input means continuous quantizing, a patched one means one step per rising edge. A trigger output reports a new note. The transpose input does not start a new quantization | P167 keeps the trigger convention but detects the plug, so a cable at 0 V also stops the tracking. Between two notes it draws instead of rounding, and two outputs say which side won. A new key acts at once if nothing is in TRIG |
| [Mutable Instruments Marbles](https://pichenette.readthedocs.io/en/latest/modules/marbles/manual/) | STEPS goes from smooth random voltage over quantized notes to few notes and octaves only. The external voltage input samples on the clock. A few milliseconds of skew between clock and voltage are tolerated | In Marbles the random value comes first and the scale then sieves it. P167 has no random voltage of its own: the played pitch decides which two notes compete, and FUZZ how even the contest is. P170-A also waits 2 ms after HIT, for the same reason as Marbles waits |
| [4ms SMR](https://4mscompany.com/smr.php) | Six resonant band-pass filters with frequencies chosen from scales. They can be struck like a marimba at high Q and follow 1 V/oct inputs | P170 has one filter and one hand on it. It gives the note back as an exact voltage, so an oscillator can play in unison. The filter is analog and its tracking error is stated on its own |

## Neighbours in this collection

| Study | Close relative | Difference you can hear or patch |
| --- | --- | --- |
| P166 Rounded Stairs | P039 Voltage Terraces shapes audio | For slow voltages. It has a number of stairs, a time for the corner and one pulse per stair |
| P168 Rung Gates | Level detectors with one threshold | Six lines move together between two levers, and the picture can be turned upside down |
| P169 Decibel Steps | An ordinary VCA behind a quantizer | Equal steps in loudness, not in voltage. It walks through every rung on the way |
| P170 Scale Sweep | A quantizer in front of a filter | One module with one tuning table, a matching PITCH output and a level that does not depend on RING |

## Limits of this comparison

* The A-156 page gives no hysteresis, error or settling figures. None are quoted here.
* Prices, stock and sound were not compared.
