# Harmonic Extractor · P036-A

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P036-A.md) · [Parts](../../C08/P036-A-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Patch EVEN and ODD into separate monitor channels. Send a 200 Hz cosine at 5 V peak, isolate H3 in OUT and move DRIVE below centre without disturbing H2. Start FREE, switch to AUTO and lower the sine to 4 V peak for a sustained note.

Mark 5 V peak on IN and centre DRIVE by level. Start FREE. Hold H3 up, flip MATCH to AUTO and sustain a softer 4 V peak note.

Compare the returning 200 Hz component on ODD after six seconds in each state. AUTO should reduce the change. Leave ROOT down to hear the correction in OUT.

**Watch the lamps.** ROOT, H2 and H3 follow positive wiper excursions including DC. A glowing H2 can reflect a constant offset. Keep DC away from speakers.

**Try to disprove it.** With EVEN and ODD filled, lower H2 and turn DRIVE while keeping H3 still. Fail if AUTO is hidden or the first note after a rest clips as the loop settles.

**Curation.** Reserve for sustained lines with uneven level. Prefer Core for a short attack where the two slow sensors retain the last note.

## Choose a panel

Compact at 8 HP saves 6 HP against the 14 HP sketch. The bank stays on a 14.1 mm pitch with all three audio tracks upright. With H3 down, DRIVE sits just below its cap with no intervening socket.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 8 HP · 40.3 mm

Three equal drawbars over a lower drive station. MATCH below ROOT lets the left hand arm AUTO while the right trims DRIVE under H3.

Try together — H2 + H3, H3 + DRIVE.

Drop IN between OUT and EVEN. Drop D-CV between EVEN and ODD. Read the straight leads from left to right — OUT, IN, EVEN, D-CV, ODD.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 10 HP · 50.5 mm

Three lower drawbars with DRIVE above the right shoulder. Read FREE above AUTO on the right. Toggle with the same hand that sets DRIVE, leaving two fingers on H2 and H3.

Try together — H2 + H3, H3 + DRIVE.

Drop IN between OUT and EVEN. Drop D-CV between EVEN and ODD. Read the straight leads from left to right — OUT, IN, EVEN, D-CV, ODD.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sROOT / neighbour · 0.5 / 0.05 | kDRIVE / neighbour · 0.5 / 0.05 |
| body | oOUT / support · 1.15 / 0.05 | kDRIVE / sH3 · 0.9 / 0.1 |
| column | iD-CV / oEVEN · 19 / 13.68 | iD-CV / oEVEN · 23 / 13.68 |
| drape | iD-CV / kDRIVE · 10.095 / 0.1 | iD-CV / sH2 · 13.8207 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMATCH FREE / tMATCH MATCH · 0.7405 / 0.05 | tMATCH FREE / tMATCH MATCH · 0.7405 / 0.05 |
| legend | tMATCH AUTO / tMATCH · 0.1499 / 0.05 | tMATCH AUTO / tMATCH · 0.1499 / 0.05 |
| motion | sH2 / sH3 · 7.4 / 0.1 | sH3 / tMATCH · 6.05 / 0.1 |
| pitch | sH2 / sH3 · 14.1 / 9.7 | sH2 / sH3 · 14.1 / 9.7 |
| plug | iD-CV / iIN · 4 / 0.1 | oEVEN / oOUT · 2.5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRIVE / tMATCH · 2.5 / 0.1 | sH3 / tMATCH · 0.8 / 0.1 |
| screw | sH3 / M3-1 · 7.25 / 0.05 | kDRIVE / M3-1 · 2.5 / 0.05 |
| span | sH3 / kDRIVE · 53.9148 / 0 | sH3 / kDRIVE · 57.758 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 28.4682 / 12 | jack shoulders · 30.4795 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 4 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 4 | 20.0 | column | iD-CV / iIN · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iD-CV / iIN · 0 / 13.68 |
| Compact | 6 | 30.0 | orientation | sH2 / sH3 · 10.4963 / 14 |
| Compact | 7 | 35.16 | orientation | sH2 / sH3 · 12.3016 / 14 |
| Play | 4 | 20.0 | column | iD-CV / iIN · 0 / 13.68 |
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
| iIN | IN | Sine, mark 5 V peak at unity | 13, 90 | 12, 85 | iIN.panel |
| iD-CV | D-CV | Positive opens drive | 27, 90 | 25, 85 | iD-CV.panel |
| oOUT | OUT | Scaled sum of partials · driver takes OUT | 6, 109 | 6, 108 | oOUT.panel |
| oEVEN | EVEN | E direct, including DC · driver takes E | 20.1, 109 | 18.5, 108 | oEVEN.panel |
| oODD | ODD | O direct, including leakage · driver takes O | 34.2, 109 | 32, 108 | oODD.panel |
| tMATCH | MATCH · FREE → AUTO | Free holds the correction at zero. Auto returns the filtered error to gain. | 9, 70 | 45, 55 | tMATCH |
