# Moving Pass Window · P037-A

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P037-A.md) · [Parts](../../C08/P037-A-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Use a busy loop and patch both edge CVs. Raise LOW past HIGH with two fingers, then reopen while monitoring BAND. Mix REST back in at equal gain. Select OUT to listen to both excluded regions, then PASS to return to the window.

Set ORDER to PASS and turn SLOPE up. Cross LOW and HIGH on a noisy chord, reopen them and change to OUT while listening to BAND.

In OUT, BAND carries half the sum below LOW and above HIGH. Turn SLOPE back as a control experiment. Only PASS should respond. REST remains dry minus the selection.

**Watch the lamps.** LOW and HIGH show lever position. Neither includes edge CV or SHIFT.

**Try to disprove it.** Fit both CV leads and exchange heights. Fail if a knuckle flips ORDER, the wrong outside band vanishes or a switch break produces an unacceptable click.

**Curation.** Keep for cutting the middle out of a chord. Core’s subtraction alone cannot choose the independent outer filters.

## Choose a panel

Compact at 8 HP saves 2 HP against the 10 HP sketch. The wider edge interval leaves room for contrary finger motion. Keep both CV leads below that crossing.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 8 HP · 40.3 mm

A wide crossing above a horizontal pair of shared knobs. PASS and OUT sit between the two strokes. Check both labels before sweeping inward, especially with fingers angled toward each other.

Try together — LOW + HIGH, HIGH + SHIFT.

Drop L-CV between IN and BAND. Drop H-CV between BAND and REST. Read the straight leads from left to right — IN, L-CV, BAND, H-CV, REST.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 9 HP · 45.32 mm

Adjacent edge controls beside a vertical shaping column. ORDER moves below SHIFT. A player changing modes mid-phrase gets an uninterrupted pair and a separate lever hand.

Try together — LOW + HIGH, HIGH + SHIFT.

Drop L-CV left of IN. Drop H-CV between IN and BAND. Read the straight leads from left to right — L-CV, IN, H-CV, BAND, REST.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.5 / 0.05 | sLOW / neighbour · 0.218 / 0.05 |
| body | iIN / support · 0.65 / 0.05 | oREST / support · 0.443 / 0.05 |
| centre | bSHIFT / label mask · 4.9 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | iH-CV / oBAND · 19 / 13.68 | iH-CV / iIN · 30 / 13.68 |
| drape | iL-CV / kSLOPE · 10.006 / 0.1 | iH-CV / tORDER · 9.837 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tORDER PASS / tORDER ORDER · 0.6559 / 0.05 | tORDER PASS / tORDER ORDER · 0.6559 / 0.05 |
| legend | tORDER PASS / tORDER · 0.1362 / 0.05 | tORDER PASS / tORDER · 0.1362 / 0.05 |
| motion | sHIGH / tORDER · 6.25 / 0.1 | kSLOPE / sHIGH · 6.987 / 0.1 |
| pitch | sHIGH / sLOW · 22 / 9.7 | sHIGH / sLOW · 13.887 / 9.7 |
| plug | iIN / oBAND · 4.5 / 0.1 | iH-CV / iL-CV · 3.887 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sHIGH / tORDER · 1 / 0.1 | kSLOPE / sHIGH · 1.837 / 0.1 |
| screw | sHIGH / M3-1 · 7.25 / 0.05 | iIN / M3-2 · 8.59265 / 0.05 |
| span | sHIGH / bSHIFT · 54.7401 / 0 | sHIGH / bSHIFT · 67.9533 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 30.6105 / 12 | jack shoulders · 45.5753 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 4 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 4 | 20.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iIN / oBAND · 0 / 13.68 |
| Compact | 6 | 30.0 | reach | bSHIFT / kSLOPE · -3.1117 / 0.1 |
| Compact | 7 | 35.16 | reach | bSHIFT / kSLOPE · -0.5509 / 0.1 |
| Play | 4 | 20.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Play | 5 | 25.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Play | 6 | 30.0 | column | iH-CV / iL-CV · 0 / 13.68 |
| Play | 7 | 35.16 | reach | kSLOPE / sHIGH · -1.8255 / 0.1 |
| Play | 8 | 40.3 | adjacent | bSHIFT / neighbour · -0.6608 / 0.05 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| iIN | IN | Wideband source | 5.5, 109 | 11.436, 109 | iIN.panel |
| iL-CV | L-CV | Positive raises LOW | 10.5, 90 | 5.718, 79 | iL-CV.panel |
| iH-CV | H-CV | Positive raises HIGH | 28, 90 | 19.605, 79 | iH-CV.panel |
| oBAND | BAND | Selected bands before subtraction · driver takes ORDER | 20, 109 | 25.323, 109 | oBAND.panel |
| oREST | REST | Dry minus BAND · driver takes REST | 34.5, 109 | 40.027, 109 | oREST.panel |
| sLOW | LOW | Raise LOW cutoff | 9, 34 | 5.718, 37 | sLOW.panel |
| sHIGH | HIGH | Raise HIGH cutoff | 31, 34 | 19.605, 37 | sHIGH.panel |
| kSLOPE | SLOPE | Interpolate one and two complete windows. In OUT mode the outer pair bypasses SLOPE. | 10, 69 | 35.942, 24 | kSLOPE |
| bSHIFT | SHIFT | Transpose both edges even during hold | 30, 69 | 35.942, 55 | bSHIFT.panel |
| tORDER | ORDER · PASS → OUT | Pass selects the window. Outer selects half the sum below LOW and above HIGH. | 20, 32 | 35.942, 82 | tORDER |
