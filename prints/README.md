# Printed rings

Rings that fill the gap between a switch body and the rear of the panel. Without one, the nut in front pulls the switch towards the panel and strains its solder joints. Print them at home.

| File | For | Goes over | Outside | Start with |
| --- | --- | --- | --- | --- |
| `toggle-ring-*.stl` | Dailywell 2MS toggles in tzdm-ab, tzdm-ar and tzdm-osc, one each | Thread of 4.83 mm | 8.0 mm | 1.4 mm |
| `octave-ring-*.stl` | Octave switch SRBV160803 in tzdm-osc, one | Thread of 9.0 mm | 13.6 mm | 2.5 mm |

- **Use the thickest ring with which the panel still lies flat on the jacks.** The parts differ a little: by their drawings the gap at a toggle is 0.96 to 1.76 mm.
- Print them flat, solid, with layers of 0.1 or 0.2 mm. No support is needed.
- The switch may already be soldered. The ring goes over its thread from the front, before the panel.
- Leave out the 14 mm washer of the octave switch, so that its nut gets enough thread.

Sizes come from the drawings of the makers. **No ring has been printed or tried yet.**

`python3 prints/rings.py` writes the files again after a change of a size, `--check` compares them.

With the ring, the locating key of the octave switch (2.4 mm high) no longer reaches the slot in the panel. Hold the body of the switch while you tighten its nut.
