# Voltage Terraces · P039-Core

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P039-Core.md) · [Parts](../../C08/P039-Core-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Patch all three outputs and S-CV. Set DRIVE fully up. Run a ±2 V slow triangle, move BIAS through zero with STEP low, then widen the gaps.

Turn DRIVE fully clockwise and set BLEND wet. Hold STEP low while moving BIAS through the click. Re-centre electrically, then spread STEP.

Look for five plateaux on a slow ±2 V triangle, then fewer crossings as the walls spread. Add ERROR to STAIR at equal gain to recover IN. BLEND changes MIX alone.

**Watch the lamps.** STEP reports span setting only. BLEND senses positive audio and DC at its wiper. It can light at the dry end or go dark at a negative held level.

**Try to disprove it.** Fit S-CV and all three output leads. Fail if the BIAS pinch touches a plug or a wall chatters repeatedly. Avoid interpreting transitions inside the ±180 mV static guard.

**Curation.** Keep as the straight-code reference on current hold. Unlike B it follows detail between clock edges.

**Power hold.** Exceeds the 96 mA hot screen. See the [rail budget](../../C08/README.md).

## Choose a panel

Compact at 8 HP saves 2 HP against the 10 HP sketch. BIAS sits under STEP, away from the MIX lead. The hand changing the threshold can approach on a single side.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 8 HP · 40.3 mm

A threshold lane over BIAS, opposite the wet lever and DRIVE. BIAS falls straight under STEP. Hold the slider from above and turn from below, well above MIX.

Try together — STEP + BIAS, STEP + BLEND.

Drop S-CV between STAIR and ERROR. Drop IN between ERROR and MIX. Read the straight leads from left to right — STAIR, S-CV, ERROR, IN, MIX.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 11 HP · 55.48 mm

Two outside strokes around a centre stack of DRIVE and BIAS. The central column puts DRIVE above BIAS. Reach sideways from STEP to the click, leaving BLEND to the other hand.

Try together — STEP + BIAS, STEP + BLEND.

Drop S-CV left of STAIR. Drop IN between STAIR and ERROR. Read the straight leads from left to right — S-CV, STAIR, IN, ERROR, MIX.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | bBIAS / neighbour · 1 / 0.05 | oMIX / neighbour · 0.48 / 0.05 |
| body | oSTAIR / support · 1.15 / 0.05 | oMIX / support · 0.63 / 0.05 |
| centre | bBIAS / label mask · 4.9 / 0.05 | bBIAS / label mask · 10 / 0.05 |
| column | iIN / oERROR · 19 / 13.68 | iIN / oERROR · 27 / 13.68 |
| drape | bBIAS / iS-CV · 10.2132 / 0.1 | iS-CV / sSTEP · 18.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 |
| legend | iS-CV S-CV / iS-CV · 0.6044 / 0.05 | iS-CV S-CV / iS-CV · 0.6044 / 0.05 |
| motion | bBIAS / kDRIVE · 8 / 0.1 | bBIAS / sSTEP · 8.65 / 0.1 |
| pitch | sBLEND / sSTEP · 22 / 9.7 | sBLEND / sSTEP · 39 / 9.7 |
| plug | iIN / iS-CV · 4 / 0.1 | oERROR / oMIX · 7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bBIAS / kDRIVE · 2 / 0.1 | bBIAS / sSTEP · 3.5 / 0.1 |
| screw | sBLEND / M3-1 · 7.25 / 0.05 | oSTAIR / M3-2 · 10.2893 / 0.05 |
| span | sSTEP / bBIAS · 54.7401 / 0 | sSTEP / sBLEND · 55.4899 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.3196 / 12 | jack shoulders · 49.93 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 4 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 4 | 20.0 | column | iIN / iS-CV · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iIN / iS-CV · 0 / 13.68 |
| Compact | 6 | 30.0 | reach | bBIAS / kDRIVE · -3.1117 / 0.1 |
| Compact | 7 | 35.16 | reach | bBIAS / kDRIVE · -0.5509 / 0.1 |
| Play | 4 | 20.0 | column | iIN / iS-CV · 0 / 13.68 |
| Play | 5 | 25.0 | column | iIN / iS-CV · 0 / 13.68 |
| Play | 6 | 30.0 | column | oERROR / oMIX · 0 / 13.68 |
| Play | 7 | 35.16 | reach | bBIAS / sSTEP · -3.0926 / 0.1 |
| Play | 8 | 40.3 | reach | bBIAS / sSTEP · -1.425 / 0.1 |
| Play | 9 | 45.32 | adjacent | oMIX / neighbour · -0.5235 / 0.05 |
| Play | 10 | 50.5 | adjacent | oMIX / neighbour · -0.0119 / 0.05 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| sSTEP | STEP | Increase the span, leaving DAC heights fixed | 9, 34 | 8, 40 | sSTEP.panel |
| sBLEND | BLEND | Interpolate original input and selected staircase | 31, 34 | 47, 40 | sBLEND |
| kDRIVE | DRIVE | Set amplitude presented to the thresholds | 30, 69 | 26, 21 | kDRIVE |
| bBIAS | BIAS | Offset only the comparator signal | 10, 69 | 26, 48 | bBIAS.panel |
| iIN | IN | Triangle or audio | 27, 90 | 26, 81 | iIN.panel |
| iS-CV | S-CV | Positive spreads the boundaries | 13, 90 | 8, 81 | iS-CV.panel |
| oSTAIR | STAIR | Selected voltage code · driver takes linear | 6, 109 | 15, 108 | oSTAIR.panel |
| oERROR | ERROR | IN minus STAIR · driver takes ERROR | 20, 109 | 33, 108 | oERROR.panel |
| oMIX | MIX | Buffered BLEND · driver takes BLEND | 34, 109 | 50, 108 | oMIX.panel |
