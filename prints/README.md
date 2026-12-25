# Printed parts

Rings for the switches and a clear rod for the CLIP lamp. Print them at home. **None has been printed or tried yet.**

## Rings for toggles and the octave switch

Rings that fill the gap between a switch body and the rear of the panel. Without one, the nut in front pulls the switch towards the panel and strains its solder joints.

| File | For | Goes over | Outside | Start with |
| --- | --- | --- | --- | --- |
| `toggle-ring-*.stl` | Dailywell 2MS toggles in tzdm-ab, tzdm-ar, tzdm-osc and tzdm-sel-v, one each | Thread of 4.83 mm | 8.0 mm | 1.4 mm |
| `octave-ring-*.stl` | Octave switch SRBV160803 in tzdm-osc, one | Thread of 9.0 mm | 13.6 mm | 2.5 mm |

- **Use the thickest ring with which the panel still lies flat on the jacks.** The parts differ a little: by their drawings the gap at a toggle is 0.96 to 1.76 mm.
- Print them flat, solid, with layers of 0.1 or 0.2 mm. No support is needed.
- The switch may already be soldered. The ring goes over its thread from the front, before the panel.
- Leave out the 14 mm washer of the octave switch, so that its nut gets enough thread.

Sizes come from the drawings of the makers.

`python3 prints/rings.py` writes the files again after a change of a size, `--check` compares them.

With the ring, the locating key of the octave switch (2.4 mm high) no longer reaches the slot in the panel. Hold the body of the switch while you tighten its nut.

## Clear rod for the CLIP lamp

`lamp-rod-*.stl`, one for tzdm-mix4 and one for tzdm-mix5. JLCPCB places a small red LED on the board, and the rod carries its light to the front of the panel.

- **It holds without glue.** The rod stands on the board over the LED. Its foot of 4.5 mm is wider than the panel hole of 3.4 mm, so the panel keeps it in place. The tip of 3.0 mm stands about 1 mm out of the panel.
- **Print it in clear PETG, standing on its wide end, solid.** No support: the pocket over the LED is 2.8 mm wide, so its ceiling is a short bridge. Thicker layers and slow printing usually give clearer PETG.
- **Start with 9.8 mm.** Take the longest one with which the panel still lies flat on the jacks. 10.0 mm is the nominal distance, 9.6 mm is for parts that sit a little low.
- Put it on the board before the panel, with the pocket down.
- Light also leaves through the side of the rod. If other parts glow, paint the side black, not the two ends.

`python3 prints/lamp_rod.py` writes the files again after a change of a size, `--check` compares them.
