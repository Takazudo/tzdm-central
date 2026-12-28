# Harmonic Extractor · P036-B

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P036-B.md) · [Parts](../../C08/P036-B-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Leave X empty. With D-CV at zero and DRIVE at unity, feed a 200 Hz cosine at 5 V peak. Check 400 Hz on EVEN and 600 Hz on ODD. Keep both taps wired, ROOT and H3 down and H2 up. Reduce the driven 200 Hz voice to 2 V peak before connecting X. Patch a 310 Hz cosine at 4 V peak to X. Listen for 110 and 510 Hz on EVEN, then swap H2 for H3 and turn DRIVE down. Unplug X before restoring the first voice to 5 V peak.

For the H2 to H3 move, lower the driven first voice to 2 V peak before connecting X. Keep D-CV at zero. Send 4 V peak into X and use your free hand to ease DRIVE down. Playing both voices at 5 V and 4 V peak could demand 19.375 V internally on ODD, even with its jack empty.

At 2 V and 4 V peak expect 110 and 510 Hz on EVEN at 0.8 V peak each before reducing DRIVE. The ideal ODD magnitude stays within 5.35 V. Keep the driven voice at or below 2 V peak while grounding X to hear the remaining linear term on ODD. Unplug X at the same reduced level to restore the local product.

**Watch the lamps.** ROOT, H2 and H3 follow positive wiper excursions including DC. A glowing H2 can reflect a constant offset. Keep DC away from speakers.

**Try to disprove it.** Keep both taps wired. Reject if changing X tugs H2 during the H3 and DRIVE move or if the cross term saturates ODD.

**Curation.** Keep for two-player intervals. Core has no way to replace just one factor. Check DC and headroom before comparing levels.

## Choose a panel

Compact at 8 HP saves 2 HP against the 10 HP sketch. The bank stays on a 14.1 mm pitch with all three audio tracks upright. With H3 down, DRIVE sits just below its cap with no intervening socket.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 8 HP · 40.3 mm

Three equal drawbars over a lower drive station. The extra factor ends the input row. Trace EVEN just right of H2 and ODD directly below H3.

Try together — H2 + H3, H3 + DRIVE.

Drop IN left of OUT. Drop D-CV between OUT and EVEN. Drop X between EVEN and ODD. Read the straight leads from left to right — IN, OUT, D-CV, EVEN, X, ODD.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 10 HP · 50.5 mm

Three lower drawbars with DRIVE above the right shoulder. The X cord descends outside ODD from a separate shoulder below DRIVE. Try a live replacement from the right.

Try together — H2 + H3, H3 + DRIVE.

Drop IN between OUT and EVEN. Drop D-CV between EVEN and ODD. Drop X right of ODD. Read the straight leads from left to right — OUT, IN, EVEN, D-CV, ODD, X.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sROOT / neighbour · 0.5 / 0.05 | iX / neighbour · 0.5 / 0.05 |
| body | iIN / support · 1.15 / 0.05 | iX / support · 0.65 / 0.05 |
| column | iD-CV / oEVEN · 19 / 13.68 | iD-CV / oEVEN · 23 / 13.68 |
| drape | iX / kDRIVE · 10.2132 / 0.1 | iX / sH3 · 3.3 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kDRIVE DRIVE / iD-CV D-CV · 4.726 / 0.05 | oOUT OUT / oEVEN EVEN · 6.3032 / 0.05 |
| legend | iD-CV D-CV / iD-CV · 0.6044 / 0.05 | iD-CV D-CV / iD-CV · 0.6044 / 0.05 |
| motion | sH2 / sH3 · 7.4 / 0.1 | sH2 / sH3 · 7.4 / 0.1 |
| pitch | sH2 / sH3 · 14.1 / 9.7 | sH2 / sH3 · 14.1 / 9.7 |
| plug | iD-CV / iIN · 1 / 0.1 | iX / sH3 · 2.45 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iD-CV / iIN · 1 / 0.1 | iX / sH3 · 0.3 / 0.1 |
| screw | sH3 / M3-1 · 7.25 / 0.05 | kDRIVE / M3-1 · 2.5 / 0.05 |
| span | sH3 / kDRIVE · 53.9148 / 0 | sH3 / kDRIVE · 57.758 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 33.8378 / 12 | jack shoulders · 60.3075 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 5 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 5 | 25.0 | column | iD-CV / iIN · 0 / 13.68 |
| Compact | 6 | 30.0 | column | iD-CV / iIN · 0 / 13.68 |
| Compact | 7 | 35.16 | orientation | sH2 / sH3 · 12.3016 / 14 |
| Play | 5 | 25.0 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 6 | 30.0 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 7 | 35.16 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 8 | 40.3 | orientation | sH2 / sH3 · 11.2521 / 14 |
| Play | 9 | 45.32 | orientation | sH2 / sH3 · 12.6537 / 14 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| sROOT | ROOT | Raise x in OUT only | 6, 34 | 6, 49 | sROOT |
| sH2 | H2 | Raise E in OUT only | 20.1, 34 | 20.1, 49 | sH2 |
| sH3 | H3 | Raise O in OUT only | 34.2, 34 | 34.2, 49 | sH3 |
| kDRIVE | DRIVE | Raise amplitude to trade cancellation for root leakage | 25, 69 | 41, 17.5 | kDRIVE.panel |
| iIN | IN | Sine, mark 5 V peak at unity | 6, 90 | 12, 85 | iIN.panel |
| iD-CV | D-CV | Positive opens drive | 17, 90 | 25, 85 | iD-CV.panel |
| oOUT | OUT | Scaled sum of partials · driver takes OUT | 11.5, 109 | 6, 108 | oOUT.panel |
| oEVEN | EVEN | E direct, including DC · driver takes E | 22.5, 109 | 18.5, 108 | oEVEN.panel |
| oODD | ODD | O direct, including leakage · driver takes O | 34, 109 | 32, 108 | oODD.panel |
| iX | X | Replace the second factor only. A grounded plug kills both products. | 28, 90 | 45, 62 | iX.panel |
