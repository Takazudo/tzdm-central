# Moving Vocal Tract · P038-A

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P038-A.md) · [Parts](../../C08/P038-A-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Feed a 4 V peak saw. Move BREATH toward air, tune the three bands, then move SIZE through its click with SCALE patched and F3 untouched. Hold SIZE, SCALE and F3 steady. Raise NASAL as F2 crosses 1.59 kHz. Listen for the F3 band on HIGH to stay unchanged even when F2 is higher.

Set BREATH toward air. Keep SCALE and F3 steady with SIZE at its click. Raise NASAL while sweeping F2 through 1.59 kHz. Then steer WIDTH and SIZE together.

The middle feed should dip near the fixed notch while HIGH, the F3 band, stays unchanged with SIZE fixed. Translate the vowel away from that frequency to hear the dip lose its effect.

**Watch the lamps.** F1, F2, F3 and WIDTH indicate position, independent of SCALE and SIZE. NASAL follows positive excursions of the blended excitation, so it can dim at the notch.

**Try to disprove it.** With SCALE patched, trade NASAL against F2. Fail if WIDTH moves too, a bridge mismatch makes a boost or HIGH changes from NASAL alone.

**Curation.** Hold for current and notch matching. Keep the experiment for a stationary hollow spot that Core’s three moving peaks cannot provide.

**Power hold.** Exceeds the 96 mA hot screen. Also exceeds 120 mA. See the [rail budget](../../C08/README.md).

## Choose a panel

Compact at 12 HP saves 2 HP against the 14 HP sketch. The lower start distinguishes WIDTH without requiring a reach up past its cap to find SIZE.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 12 HP · 60.6 mm

A three-peak row with a lowered bandwidth lane above SIZE. Two lower lanes separate timbre from pitch. Read NASAL inside WIDTH and set it before the joint sweep.

Try together — F2 + NASAL, WIDTH + SIZE, F2 + F3.

Read the straight leads from left to right — IN, SCALE, VOICE, HIGH.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 15 HP · 75.8 mm

A high pitch bank opposite a SIZE dial over a low WIDTH stroke. NASAL is the higher outside stroke beyond WIDTH. Reach from F2 across to that outside lever with the free hand.

Try together — F2 + NASAL, WIDTH + SIZE, F2 + F3.

Read the straight leads from left to right — IN, SCALE, VOICE, HIGH.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sF1 / neighbour · 0.5 / 0.05 | sNASAL / neighbour · 0.3 / 0.05 |
| body | iIN / support · 1.15 / 0.05 | sNASAL / support · 0.95 / 0.05 |
| centre | bSIZE / label mask · 3.9 / 0.05 | bSIZE / label mask · 11.2996 / 0.05 |
| drape | bSIZE / oHIGH · 20.257 / 0.1 | oHIGH / sWIDTH · 18.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSIZE − / bSIZE SIZE · 1.8386 / 0.05 | bSIZE − / bSIZE SIZE · 1.8386 / 0.05 |
| legend | oVOICE VOICE / oVOICE · 0.6044 / 0.05 | oVOICE VOICE / oVOICE · 0.6044 / 0.05 |
| motion | sF1 / sF2 · 4.8 / 0.1 | sNASAL / sWIDTH · 5.3 / 0.1 |
| pitch | sF1 / sF2 · 11.5 / 9.7 | sNASAL / sWIDTH · 12 / 9.7 |
| plug | iIN / iSCALE · 2 / 0.1 | iIN / iSCALE · 3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sF1 / sF2 · 0.5 / 0.1 | bSIZE / sNASAL · 0.283859 / 0.1 |
| screw | iIN / M3-2 · 9.5 / 0.05 | iIN / M3-2 · 9.66718 / 0.05 |
| span | sWIDTH / bSIZE · 55.5878 / 0 | sWIDTH / bSIZE · 44.7168 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 48 / 12 | jack shoulders · 42 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 6 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 6 | 30.0 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 7 | 35.16 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 8 | 40.3 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 9 | 45.32 | column | iIN / iSCALE · 0 / 13.68 |
| Compact | 10 | 50.5 | reach | sF1 / sF2 · -1.4167 / 0.1 |
| Compact | 11 | 55.48 | reach | sF2 / sF3 · -0.4717 / 0.1 |
| Play | 6 | 30.0 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 7 | 35.16 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 8 | 40.3 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 9 | 45.32 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 10 | 50.5 | column | iIN / iSCALE · 0 / 13.68 |
| Play | 11 | 55.48 | reach | bSIZE / sNASAL · -3.20569 / 0.1 |
| Play | 12 | 60.6 | reach | bSIZE / sNASAL · -2.34109 / 0.1 |
| Play | 13 | 65.64 | reach | bSIZE / sNASAL · -1.47918 / 0.1 |
| Play | 14 | 70.8 | reach | bSIZE / sNASAL · -0.587511 / 0.1 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| kBREATH | BREATH | Turn toward filtered noise from external saw | 12, 70 | 32, 78 | kBREATH |
| bSIZE | SIZE | Shift all peaks together. Positive raises frequencies. | 50, 77 | 56, 23 | bSIZE.panel |
| sF1 | F1 | Raise peak 1 without changing the other two | 6, 34 | 8, 37 | sF1.panel |
| sF2 | F2 | Raise peak 2 without changing the other two | 17.5, 34 | 23, 37 | sF2.panel |
| sF3 | F3 | Raise peak 3 without changing the other two | 29, 34 | 38, 37 | sF3.panel |
| sWIDTH | WIDTH | Increase damping and broaden all bands | 54, 43 | 58, 68 | sWIDTH.panel |
| iIN | IN | Saw or external noise | 6, 108 | 16, 109 | iIN.panel |
| iSCALE | SCALE | External transpose | 18, 108 | 29, 109 | iSCALE.panel |
| oVOICE | VOICE | Three-band mean · driver takes VOICE | 42, 108 | 45, 109 | oVOICE.panel |
| oHIGH | HIGH | B3 alone · driver takes B3 | 54, 108 | 58, 109 | oHIGH.panel |
| sNASAL | NASAL | Fade the F2 excitation into the 1.59 kHz notch | 41, 43 | 70, 43 | sNASAL |
