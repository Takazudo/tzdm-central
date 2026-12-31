# P141-A · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core, with a clocked gate to HOLD. The LFO runs on under a held note, and the doors for the next bar can be set in silence before the gate falls. Raise HOLD, set the next chord on the levers, then let HOLD fall on the downbeat.

Build Compact first at 6 HP. It saves 9 HP. Take Play if this move is the centre of the set. The octave lies like a keyboard, black keys behind the white ones. Two or three fingers of each hand rest on it.

## Try to reject the choice

Set four levers with all cables patched while HOLD is high. Reject if a cable has to be moved aside.

[What the images show](../review.md#p141-a) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

The octave stands upright like a piano roll. White keys left, black keys beside them, low notes at the bottom.

Try C with G, E with AS. Closest two grips in mm: tA / tB · 0.1 / 0.1.

MOVE → OUT → HOLD → IN. Cables hang straight down. They cover no control name and 22 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

The octave lies like a keyboard, black keys behind the white ones. Two or three fingers of each hand rest on it.

Try C with G, E with AS. Closest two grips in mm: tA / tB · 2.1 / 0.1.

IN → HOLD → OUT → MOVE. Cables hang straight down. They cover no control name and 18 % of the module name at the foot.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P141-A.md) · [All 180 fitted parts](../../C29/P141-A.csv) · [BOM](../../C29/P141-A-bom.md)

Circuit digest `7f5fe9cfd5d100cee2e479b51ef6741f4db0f7b36e41f8eda326a52ec26ca894`. Positions are x, y in mm. States read up, then down.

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
| iIN | jackIN | IN | Voltage that chooses the note | 24.9, 99.4 | 11.0, 104 |
| oOUT | jackOUT | OUT | The chosen note | 24.9, 71.8 | 46.867, 104 |
| oMOVE | jackMOVE | MOVE | One pulse when OUT has reached another note | 24.9, 57.8 | 64.8, 104 |
| iHOLD | jackHOLD | HOLD | Freeze the note while high | 24.9, 85.6 | 28.933, 104 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iHOLD / neighbour · 0.1 / 0.05 | tB / neighbour · 0.1 / 0.05 |
| body | iHOLD / iIN · 0.12 / 0.1 | tB / support · 1.25 / 0.05 |
| column | iHOLD / iIN · 13.8 / 13.68 | — |
| drape | iHOLD / tCS · 4.55 / 0.1 | iHOLD / tE · 27.367236 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tG ON / tG G · 0.67075 / 0.05 | tG ON / tG G · 0.67075 / 0.05 |
| legend | tA ON / tA · 0.11475 / 0.05 | tA ON / tA · 0.11475 / 0.05 |
| motion | tA / tB · 6.3 / 0.1 | tA / tB · 8.3 / 0.1 |
| plug | iHOLD / iIN · 3.8 / 0.1 | iHOLD / iIN · 7.933 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | tA / tB · 0.1 / 0.1 | tA / tB · 2.1 / 0.1 |
| screw | tC / M3-2 · 2.8 / 0.05 | iIN / M3-2 · 13.540177 / 0.05 |
| span | tC / tG · 36.6 / 0 | tE / tAS · 55.669659 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 41.6 / 12 | jack shoulders · 53.8 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | reach · tA / tAS · -4.259222 / 0.1 | — |
| 4 | 20.0 mm | reach · tA / tAS · -2.7524 / 0.1 | — |
| 5 | 25.0 mm | reach · iHOLD / tDS · -1.9 / 0.1 | — |
| 9 | 45.32 mm | — | reach · tA / tG · -2.3635 / 0.1 |
| 10 | 50.5 mm | — | reach · tA / tG · -1.6049 / 0.1 |
| 11 | 55.48 mm | — | adjacent · tB / neighbour · -1.1331 / 0.05 |
| 12 | 60.6 mm | — | adjacent · tB / neighbour · -0.8224 / 0.05 |
| 13 | 65.64 mm | — | adjacent · tB / neighbour · -0.5166 / 0.05 |
| 14 | 70.8 mm | — | adjacent · tB / neighbour · -0.2034 / 0.05 |
