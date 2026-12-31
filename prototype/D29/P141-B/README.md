# P141-B · 7 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core, with a bass sequence of whole semitones to ROOT. The door pattern moves with the bass. Turn SHIFT past the click for a higher answer. Keep the doors. Turn SHIFT up by a fifth for the second half, then return to the centre click.

Build Compact first at 7 HP. It saves 8 HP. Take Play if this move is the centre of the set. The octave lies like a keyboard, black keys behind the white ones. Two or three fingers of each hand rest on it.

## Try to reject the choice

Return SHIFT to its click without looking. Reject if the hand touches a lever.

[What the images show](../review.md#p141-b) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 7 HP · 35.16 × 128.5 mm

The octave stands upright like a piano roll. White keys left, black keys beside them, low notes at the bottom.

Try C with G, E with AS, SHIFT with C. Closest two grips in mm: tA / tB · 0.1 / 0.1.

MOVE → OUT → ROOT → IN. Cables hang straight down. They cover no control name and 18 % of the module name at the foot.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

The octave lies like a keyboard, black keys behind the white ones. Two or three fingers of each hand rest on it.

Try C with G, E with AS, SHIFT with C. Closest two grips in mm: tA / tB · 2.1 / 0.1.

IN → ROOT → OUT → MOVE. Cables hang straight down. They cover no control name and 17 % of the module name at the foot.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P141-B.md) · [All 195 fitted parts](../../C29/P141-B.csv) · [BOM](../../C29/P141-B-bom.md)

Circuit digest `99191d2de6d32e54393f62f6db304b127f7e942621518b0cc7eb077f5ed12de6`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| tC | fronttC.panel | C · ON · OFF | Door for C in every octave | 4.7, 112.0 | 4.6, 67 |
| tCS | fronttCS.panel | C# · ON · OFF | Door for C# in every octave | 13.85, 104.25 | 10.15, 43 |
| tD | fronttD.panel | D · ON · OFF | Door for D in every octave | 4.7, 96.5 | 15.7, 67 |
| tDS | fronttDS.panel | D# · ON · OFF | Door for D# in every octave | 13.85, 88.75 | 21.25, 43 |
| tE | fronttE.panel | E · ON · OFF | Door for E in every octave | 4.7, 81.0 | 26.8, 67 |
| tF | fronttF.panel | F · ON · OFF | Door for F in every octave | 4.7, 65.5 | 37.9, 67 |
| tFS | fronttFS.panel | F# · ON · OFF | Door for F# in every octave | 13.85, 57.75 | 43.45, 43 |
| tG | fronttG.panel | G · ON · OFF | Door for G in every octave | 4.7, 50.0 | 49.0, 67 |
| tGS | fronttGS.panel | G# · ON · OFF | Door for G# in every octave | 13.85, 42.25 | 54.55, 43 |
| tA | fronttA.panel | A · ON · OFF | Door for A in every octave | 4.7, 34.5 | 60.1, 67 |
| tAS | fronttAS.panel | A# · ON · OFF | Door for A# in every octave | 13.85, 26.75 | 65.65, 43 |
| tB | fronttB.panel | B · ON · OFF | Door for B in every octave | 4.7, 19.0 | 71.2, 67 |
| iIN | jackIN | IN | Voltage that chooses the note | 30.06, 99.4 | 11.0, 104 |
| oOUT | jackOUT | OUT | The chosen note | 30.06, 71.8 | 46.867, 104 |
| oMOVE | jackMOVE | MOVE | One pulse when OUT has reached another note | 30.06, 57.8 | 64.8, 104 |
| iROOT | jackROOT | ROOT | Transpose after the choice, in whole semitones | 30.06, 85.6 | 28.933, 104 |
| bSHIFT | dialSHIFT | SHIFT | Transpose after the choice, in whole semitones | 26.06, 15.4 | 37.9, 20 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bSHIFT / neighbour · 0.1 / 0.05 | tB / neighbour · 0.1 / 0.05 |
| body | iIN / iROOT · 0.12 / 0.1 | tB / support · 1.25 / 0.05 |
| centre | bSHIFT / label mask · 10.711289 / 0.05 | bSHIFT / label mask · 11.299587 / 0.05 |
| column | iIN / iROOT · 13.8 / 13.68 | — |
| drape | iIN / tCS · 9.71 / 0.1 | iROOT / tE · 27.367236 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tG ON / tG G · 0.67075 / 0.05 | tG ON / tG G · 0.67075 / 0.05 |
| legend | tA ON / tA · 0.11475 / 0.05 | tA ON / tA · 0.11475 / 0.05 |
| motion | tA / tB · 6.3 / 0.1 | tA / tB · 8.3 / 0.1 |
| plug | iIN / iROOT · 3.8 / 0.1 | iIN / iROOT · 7.933 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | tA / tB · 0.1 / 0.1 | tA / tB · 2.1 / 0.1 |
| screw | bSHIFT / M3-1 · 0.4 / 0.05 | iIN / M3-2 · 13.540177 / 0.05 |
| span | bSHIFT / tC · 2.939775 / 0 | bSHIFT / tC · 44.759399 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 41.6 / 12 | jack shoulders · 53.8 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | adjacent · bSHIFT / neighbour · -5.1436 / 0.05 | — |
| 4 | 20.0 mm | adjacent · bSHIFT / neighbour · -3.8237 / 0.05 | — |
| 5 | 25.0 mm | adjacent · bSHIFT / neighbour · -2.5296 / 0.05 | — |
| 6 | 30.0 mm | adjacent · bSHIFT / neighbour · -1.2355 / 0.05 | — |
| 9 | 45.32 mm | — | reach · tA / tG · -2.3635 / 0.1 |
| 10 | 50.5 mm | — | reach · tA / tG · -1.6049 / 0.1 |
| 11 | 55.48 mm | — | adjacent · tB / neighbour · -1.1331 / 0.05 |
| 12 | 60.6 mm | — | adjacent · tB / neighbour · -0.8224 / 0.05 |
| 13 | 65.64 mm | — | adjacent · tB / neighbour · -0.5166 / 0.05 |
| 14 | 70.8 mm | — | adjacent · tB / neighbour · -0.2034 / 0.05 |
