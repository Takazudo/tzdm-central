# Moving Pass Window · P037-B

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P037-B.md) · [Parts](../../C08/P037-B-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Use a busy loop and patch both edge CVs. Raise LOW past HIGH with two fingers, then reopen while monitoring BAND. Mix REST back in at equal gain. Raise LOCK on a narrow opening, move both sliders, then transpose the frozen window with SHIFT.

Track with LOCK low for at least 1 ms. Capture a narrow opening high. Nudge SHIFT during repeated short holds while moving the two edges toward a wider next opening.

Expect BAND to follow SHIFT during the hold, then jump to the new slider and CV sums on release. Try 100 ms high at room temperature and compare REST at unity.

**Watch the lamps.** LOW and HIGH show lever position. Neither includes edge CV or SHIFT. A moved light previews the release setting even while the sound holds.

**Try to disprove it.** Cable both CVs and LOCK. Cross the sliders during repeated holds. Fail if the gate hides H-CV, either edge creeps or SHIFT also freezes. Hot leakage already threatens interval accuracy.

**Curation.** Hold for drift and current review. This is the only window that can prepare a new opening while transposing the old one.

**Power hold.** Exceeds the 96 mA hot screen. See the [rail budget](../../C08/README.md).

## Choose a panel

Play at 9 HP saves 1 HP against the 10 HP sketch. At equal width, give LOCK its own lane beside the matched edge inputs.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 9 HP · 45.32 mm

A wide crossing above a horizontal pair of shared knobs. LOCK sits between the two edge cables. Pull it down through the gap between IN and BAND before the crossing.

Try together — LOW + HIGH, HIGH + SHIFT.

Drop L-CV left of IN. Drop LOCK between IN and BAND. Drop H-CV between BAND and REST. Read the straight leads from left to right — L-CV, IN, LOCK, BAND, H-CV, REST.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 9 HP · 45.32 mm

Adjacent edge controls beside a vertical shaping column. LOCK has its own socket below SHIFT, outside both edge cords. Trace each aligned edge and CV pair without passing the gate.

Try together — LOW + HIGH, HIGH + SHIFT.

Drop L-CV left of IN. Drop H-CV between IN and BAND. Drop LOCK between BAND and REST. Read the straight leads from left to right — L-CV, IN, H-CV, BAND, LOCK, REST.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iL-CV / neighbour · 1 / 0.05 | sLOW / neighbour · 0.218 / 0.05 |
| body | iL-CV / support · 1.15 / 0.05 | oREST / support · 0.443 / 0.05 |
| centre | bSHIFT / label mask · 4.9 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | iH-CV / oBAND · 19 / 13.68 | iLOCK / oBAND · 27 / 13.68 |
| drape | bSHIFT / iH-CV · 10.095 / 0.1 | bSHIFT / iLOCK · 16.1109 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iH-CV H-CV / iH-CV · 0.6044 / 0.05 | iH-CV H-CV / iH-CV · 0.6044 / 0.05 |
| motion | bSHIFT / kSLOPE · 8 / 0.1 | kSLOPE / sHIGH · 6.987 / 0.1 |
| pitch | sHIGH / sLOW · 22 / 9.7 | sHIGH / sLOW · 13.887 / 9.7 |
| plug | iH-CV / iLOCK · 3 / 0.1 | iH-CV / iL-CV · 3.887 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bSHIFT / kSLOPE · 2 / 0.1 | kSLOPE / sHIGH · 1.837 / 0.1 |
| screw | sHIGH / M3-1 · 7.91785 / 0.05 | iIN / M3-2 · 8.59265 / 0.05 |
| span | sHIGH / bSHIFT · 54.7401 / 0 | sHIGH / bSHIFT · 67.9533 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 38.0789 / 12 | jack shoulders · 45.5753 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 4 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 4 | 20.0 | column | iH-CV / iLOCK · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iH-CV / iLOCK · 0 / 13.68 |
| Compact | 6 | 30.0 | column | iH-CV / iLOCK · 0 / 13.68 |
| Compact | 7 | 35.16 | reach | bSHIFT / kSLOPE · -2.4837 / 0.1 |
| Compact | 8 | 40.3 | reach | bSHIFT / kSLOPE · -0.2153 / 0.1 |
| Play | 4 | 20.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Play | 5 | 25.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Play | 6 | 30.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Play | 7 | 35.16 | reach | kSLOPE / sHIGH · -1.8255 / 0.1 |
| Play | 8 | 40.3 | adjacent | bSHIFT / neighbour · -0.6608 / 0.05 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| iIN | IN | Wideband source | 12.5, 109 | 11.436, 109 | iIN.panel |
| iL-CV | L-CV | Positive raises LOW | 6, 90 | 5.718, 79 | iL-CV.panel |
| iH-CV | H-CV | Positive raises HIGH | 32, 90 | 19.605, 79 | iH-CV.panel |
| oBAND | BAND | Selected bands before subtraction · driver takes SLOPE | 25.5, 109 | 25.323, 109 | oBAND.panel |
| oREST | REST | Dry minus BAND · driver takes REST | 39, 109 | 40.027, 109 | oREST.panel |
| sLOW | LOW | Raise LOW cutoff | 9, 34 | 5.718, 37 | sLOW.panel |
| sHIGH | HIGH | Raise HIGH cutoff | 31, 34 | 19.605, 37 | sHIGH.panel |
| kSLOPE | SLOPE | Interpolate one and two complete windows | 10, 69 | 35.942, 24 | kSLOPE |
| bSHIFT | SHIFT | Transpose both edges even during hold | 30, 69 | 35.942, 55 | bSHIFT.panel |
| iLOCK | LOCK | High freezes both edges. Low tracks both. | 19, 90 | 33.492, 82 | iLOCK.panel |
