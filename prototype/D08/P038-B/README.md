# Moving Vocal Tract · P038-B

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P038-B.md) · [Parts](../../C08/P038-B-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Feed a 4 V peak saw. Move BREATH toward air, tune the three bands, then move SIZE through its click with SCALE patched and F3 untouched. Hold WHISP during a sustained vowel. Release it to bring the previous BREATH mix back.

Start near the saw end of BREATH. Hold a vowel and give WHISP a 100 ms high gate. Release, then repeat as WIDTH narrows and SIZE passes its click.

Listen for the pitched source to fade to air at the same resonances and the preset blend to return on release. Compare shorter gates for partial fades.

**Watch the lamps.** F1, F2, F3 and WIDTH indicate position, independent of SCALE and SIZE.

**Try to disprove it.** Patch SCALE and WHISP. Fail if the gate cord covers SIZE, F3 shifts under a finger or a pitched whistle persists in the air.

**Curation.** Hold for power and feedthrough. Choose for repeatable consonants that return to the previous blend without turning BREATH as Core requires.

**Power hold.** Exceeds the 96 mA hot screen. Also exceeds 120 mA. See the [rail budget](../../C08/README.md).

## Choose a panel

Compact at 10 HP saves 2 HP against the 12 HP sketch. The lower start distinguishes WIDTH without requiring a reach up past its cap to find SIZE.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 10 HP · 50.5 mm

A three-peak row with a lowered bandwidth lane above SIZE. WHISP stands above the middle of the patch row. Bring the cord down between SCALE and VOICE.

Try together — WIDTH + SIZE, F2 + F3.

Drop WHISP between SCALE and VOICE. Read the straight leads from left to right — IN, SCALE, WHISP, VOICE, HIGH.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 13 HP · 65.64 mm

A high pitch bank opposite a SIZE dial over a low WIDTH stroke. Find WHISP on the far left under F1, away from the SIZE and WIDTH hand. Follow its cord to the left of IN.

Try together — WIDTH + SIZE, F2 + F3.

Drop WHISP left of IN. Read the straight leads from left to right — WHISP, IN, SCALE, VOICE, HIGH.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sF1 / neighbour · 0.5 / 0.05 | bSIZE / neighbour · 0.64 / 0.05 |
| body | iIN / support · 1.15 / 0.05 | iIN / support · 2.77 / 0.05 |
| centre | bSIZE / label mask · 3.9 / 0.05 | bSIZE / label mask · 11.2996 / 0.05 |
| column | iSCALE / iWHISP · 20 / 13.68 | iIN / iWHISP · 31 / 13.68 |
| drape | bSIZE / iWHISP · 7.60107 / 0.1 | iWHISP / kBREATH · 11 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSIZE − / bSIZE SIZE · 1.8386 / 0.05 | bSIZE − / bSIZE SIZE · 1.8386 / 0.05 |
| legend | oVOICE VOICE / oVOICE · 0.6044 / 0.05 | oVOICE VOICE / oVOICE · 0.6044 / 0.05 |
| motion | sF1 / sF2 · 4.8 / 0.1 | sF1 / sF2 · 8.3 / 0.1 |
| pitch | sF1 / sF2 · 11.5 / 9.7 | sF1 / sF2 · 15 / 9.7 |
| plug | iIN / iSCALE · 2 / 0.1 | iIN / iSCALE · 3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sF1 / sF2 · 0.5 / 0.1 | iIN / iSCALE · 3 / 0.1 |
| screw | iIN / M3-2 · 9.5 / 0.05 | bSIZE / M3-1 · 8 / 0.05 |
| span | sWIDTH / bSIZE · 55.5878 / 0 | sWIDTH / bSIZE · 44.7168 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 38 / 12 | jack shoulders · 57.1402 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 5 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 5 | 25.0 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 6 | 30.0 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 7 | 35.16 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 8 | 40.3 | orientation | sF3 / sWIDTH · 11.9703 / 14 |
| Compact | 9 | 45.32 | reach | sF2 / sF3 · -0.6797 / 0.1 |
| Play | 5 | 25.0 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 6 | 30.0 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 7 | 35.16 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 8 | 40.3 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 9 | 45.32 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 10 | 50.5 | orientation | sF1 / sF2 · 11.5402 / 14 |
| Play | 11 | 55.48 | orientation | sF2 / sF3 · 12.6782 / 14 |
| Play | 12 | 60.6 | orientation | sF1 / sF2 · 13.8483 / 14 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| kBREATH | BREATH | Turn toward filtered noise from external saw | 12, 70 | 32, 78 | kBREATH |
| bSIZE | SIZE | Shift all peaks together. Positive raises frequencies. | 40, 77 | 56, 23 | bSIZE.panel |
| sF1 | F1 | Raise peak 1 without changing the other two | 6, 34 | 8, 37 | sF1.panel |
| sF2 | F2 | Raise peak 2 without changing the other two | 17.5, 34 | 23, 37 | sF2.panel |
| sF3 | F3 | Raise peak 3 without changing the other two | 29, 34 | 38, 37 | sF3.panel |
| sWIDTH | WIDTH | Increase damping and broaden all bands | 44, 43 | 58, 68 | sWIDTH.panel |
| iIN | IN | Saw or external noise | 6, 108 | 16, 109 | iIN.panel |
| iSCALE | SCALE | External transpose | 18, 108 | 29, 109 | iSCALE.panel |
| oVOICE | VOICE | Three-band mean · driver takes VOICE | 32, 108 | 45, 109 | oVOICE.panel |
| oHIGH | HIGH | B3 alone · driver takes B3 | 44, 108 | 58, 109 | oHIGH.panel |
| iWHISP | WHISP | High fades to full air, low restores BREATH | 25, 88 | 10, 78 | iWHISP.panel |
