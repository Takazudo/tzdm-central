# P032-B · Rotating Sine Pair

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Tune TURN to 500 Hz with ANGLE central. Feed a 700 Hz sine into FOLLOW and listen to PROD. Start with MOVE at zero, then widen a slow sweep with DEPTH.

Look for 200 and 1200 Hz at PROD. Unplug FOLLOW and expect the product to fall away while TURN continues. Residual carrier can mask the lower sideband.

**Red sliders** · ANGLE, DEPTH. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read ANGLE for the resting blend and DEPTH for available travel. Neither shows instantaneous phase or endpoint dwell.

**For the collection** · Select B over Core to hear a separate ring product. Keep the four red outputs together even if the extra tap costs width.

[Signal flow and 11 front roles](../../C07/P032-B.md) · [Proposed parts](../../C07/P032-B-bom.md) · [Instance list](../../C07/P032-B.csv) · [Electrical limits](../../C07/engineering.md#p032)

## Compare at equal height

Prefer Compact at 9 HP. FOLLOW terminates the input row. Read PROD at the far right below it, past the three phase taps. It saves 2 HP against Play and 3 HP against the 12 HP sketch. Play offers a different reach. Trace the offset FOLLOW name down through the phase taps to the last red nut, PROD.

**Try on both** · With FOLLOW, MOVE and every output filled, park a finger on ANGLE and sweep DEPTH. Trace PROD without unplugging TURN. Reject any forced change in ANGLE.

### Compact · 9 HP

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

Pitch sits above the arc. Feed MOVE from below the tracks and take the outputs out under it. Find ANGLE from the left seam and DEPTH from the right.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

Run pitch and modulation down the left alongside the three phase taps. Follow the level tuning row down to ANGLE, then reach lower on the right for DEPTH.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Paths and finger pairs](study.json) · [Drawing review](../review.md) · [Comparison index](../README.md)

Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. The straight leads miss the control names. Recheck with bent leads and the lower title in view.

## Limiting pairs

Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). Span is room left inside the 105 mm reach. Feature records the generator threshold.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bTUNE / neighbour · 0.2000 / 0.05 | bTUNE / neighbour · 0.4800 / 0.05 |
| body | oPROD / support · 0.4700 / 0.05 | iFOLLOW / oSIN · 1.6530 / 0.1 |
| centre | bTUNE / label mask · 11.2996 / 0.05 | bTUNE / label mask · 11.2996 / 0.05 |
| column | iFOLLOW / oPROD · 20.0000 / 13.68 | iFOLLOW / oSIN · 15.3330 / 13.68 |
| drape | iFOLLOW / sDEPTH · 16.6308 / 0.1 | iPITCH / kFREQ · 8.5000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iMOVE MOVE / iMOVE · 0.6044 / 0.05 | iPITCH PITCH / iPITCH · 0.6716 / 0.05 |
| motion | bTUNE / sDEPTH · 9.5286 / 0.1 | bTUNE / kFREQ · 8.0000 / 0.1 |
| pitch | sANGLE / sDEPTH · 31.3200 / 9.7 | sANGLE / sDEPTH · 22.0000 / 9.7 |
| plug | iMOVE / iPITCH · 0.9600 / 0.1 | iFOLLOW / oSIN · 5.3330 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | iMOVE / iPITCH · 0.9600 / 0.1 | bTUNE / kFREQ · 2.0000 / 0.1 |
| screw | bTUNE / M3-1 · 2.0000 / 0.05 | bTUNE / M3-1 · 6.0000 / 0.05 |
| span | sANGLE / sDEPTH · 61.2828 / 0 | sANGLE / sDEPTH · 50.8313 / 0 |
| strip | M3 / rail · 2.4750 / 0 | M3 / rail · 2.4750 / 0 |
| support | jack shoulders · 34.9813 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 4 HP the rectangles first fit by total area, ignoring gaps. Keeping the phase taps in a single row protects their order and lets MOVE hang between names. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iFOLLOW / iMOVE fails column. | 0.0000 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iFOLLOW / iMOVE fails column. | 0.0000 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iFOLLOW / iMOVE fails column. | 0.0000 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iFOLLOW / iMOVE fails column. | 0.0000 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bTUNE / neighbour fails adjacent. | -0.8191 / 0.05 |
