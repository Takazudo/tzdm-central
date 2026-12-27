# P032-Core · Rotating Sine Pair

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Set FREQ and TUNE once. Compare SIN and COS on a scope, then compare TURN with SIN. Centre ANGLE, patch a slow ±5 V triangle to MOVE and raise DEPTH.

COS should lead SIN by a quarter cycle. TURN should sweep toward both without obvious pumping. Check midpoint level within 1 dB of the endpoints before attributing a pulse to phase.

**Red sliders** · ANGLE, DEPTH. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read ANGLE for the resting blend and DEPTH for available travel. Neither shows instantaneous phase or endpoint dwell.

**For the collection** · Choose Core to animate a reference while keeping two fixed phases. B adds a product that needs a second source.

[Signal flow and 9 front roles](../../C07/P032-Core.md) · [Proposed parts](../../C07/P032-Core-bom.md) · [Instance list](../../C07/P032-Core.csv) · [Electrical limits](../../C07/engineering.md#p032)

## Compare at equal height

Prefer Compact at 7 HP. The step down from FREQ to TUNE repeats in the two tracks. TURN sits at the end of the three red nuts. It saves 4 HP against Play and 3 HP against the 10 HP sketch. Play offers a different reach. The first two phase taps precede TURN in the column. A 19 mm drop picks out the excursion hand.

**Try on both** · Fill MOVE and all outputs. Hold ANGLE halfway while pushing DEPTH to both ends. Reject cable drag or a change in the resting position.

### Compact · 7 HP

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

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
| body | oSIN / support · 0.6500 / 0.05 | iMOVE / support · 1.6500 / 0.05 |
| centre | bTUNE / label mask · 11.2996 / 0.05 | bTUNE / label mask · 11.2996 / 0.05 |
| column | iMOVE / oCOS · 20.0000 / 13.68 | iMOVE / iPITCH · 23.0000 / 13.68 |
| drape | iMOVE / sDEPTH · 10.7519 / 0.1 | iPITCH / kFREQ · 8.5000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iMOVE MOVE / iMOVE · 0.6044 / 0.05 | iPITCH PITCH / iPITCH · 0.6716 / 0.05 |
| motion | bTUNE / kFREQ · 6.5714 / 0.1 | bTUNE / kFREQ · 8.0000 / 0.1 |
| pitch | sANGLE / sDEPTH · 21.1600 / 9.7 | sANGLE / sDEPTH · 22.0000 / 9.7 |
| plug | oCOS / oSIN · 2.0800 / 0.1 | iPITCH / kFREQ · 8.7294 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | bTUNE / kFREQ · 0.5714 / 0.1 | bTUNE / kFREQ · 2.0000 / 0.1 |
| screw | oSIN / M3-2 · 7.5000 / 0.05 | bTUNE / M3-1 · 6.0000 / 0.05 |
| span | sANGLE / sDEPTH · 62.8100 / 0 | sANGLE / sDEPTH · 50.8313 / 0 |
| strip | M3 / rail · 2.4750 / 0 | M3 / rail · 2.4750 / 0 |
| support | jack shoulders · 27.1826 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 4 HP the rectangles first fit by total area, ignoring gaps. Keeping the phase taps in a single row protects their order and lets MOVE hang between names. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iMOVE / iPITCH fails column. | 0.0000 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iMOVE / iPITCH fails column. | 0.0000 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -1.6140 / 0.1 |
