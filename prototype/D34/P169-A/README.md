# P169-A Decibel Steps: 6 or 11 HP

**Drawing only. Paper, fit, hand and hardware tests are NOT RUN.**

Bass note into IN, FADE at 0 and the switch at ZERO. The level still jumps, but the jump lands where the wave crosses 0 V.

**Try this on both.** With a bass drone, flip ZERO between two throws of GAIN.

**Reject it** if the lead in MOVE lies over the switch.

ZERO is set once per sound, so it stands next to FADE, which it replaces for low notes.

The numbers around STEP are decibels. The lamp shows the lever, not the rung the ladder has reached. MOVE tells about every rung.

## Compact: 6 HP, 30.0 mm

Follow the signal down the left side. The three controls stand in the order of use: how loud, how high a rung, how long.

Closest pair of grips kFADE / oOUT · 1.13 / 0.1 mm.

Jacks in order: IN, G-CV, OUT, MOVE. Hanging leads hide no name of a control and 0% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

## Play: 11 HP, 55.48 mm

GAIN has the right edge to itself for wide throws. STEP and FADE belong to the other hand, and no lead comes near them.

Closest pair of grips kFADE / tZERO · 4.50 / 0.1 mm.

Jacks in order: IN, G-CV, OUT, MOVE. Hanging leads hide no name of a control and 35% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Both carry the same 8 parts

[Circuit](../../C34/P169-A.md) · [Parts](../../C34/P169-A.csv) · [What the review saw](../review.md#p169)

x, y in mm from the top left. Switch states read from top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | Audio or slow voltage | ±5 V nominal, ±10 V before clipping | HYCW-PJ301CM-146B | 5.5, 19 | 5.5, 107 |
| iG-CV | G-CV | Adds to GAIN | −5…+5 V, 12 dB per volt | HYCW-PJ301CM-146B | 5.5, 41 | 20.327, 107 |
| sGAIN | GAIN | Level that the ladder walks to | 0…−60 dB, silence at the bottom | PTL30-10R0-103B2 | 21, 36 | 46.48, 44 |
| kSTEP | STEP | Height of one rung | 12 zones 1…12 dB | PTV09A-4025F-B104 | 19, 68 | 14, 32 |
| kFADE | FADE | Time for one rung | 0…200 ms | PTV09A-4025F-B104 | 20.5, 90 | 26, 70 |
| oOUT | OUT | IN at the present rung | ±10 V | HYCW-PJ301CM-146B | 5.5, 88 | 35.153, 107 |
| oMOVE | MOVE | One pulse when a rung is left | 0/5 V, 2 ms | HYCW-PJ301CM-146B | 5.5, 109 | 49.98, 107 |
| tZERO | ZERO · NOW · ZERO | Leave a rung at once, or when IN crosses 0 V | 2 states, read every 1 ms | 2MS1T1B1M2QES-5 | 21, 109 | 8, 72 |

## Tightest places

Actual / required, mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iG-CV / neighbour · 0.50 / 0.05 | iIN / neighbour · 0.50 / 0.05 |
| body | iG-CV / support · 0.65 / 0.05 | iIN / support · 0.65 / 0.05 |
| column | oMOVE / oOUT · 21.00 / 13.68 | — |
| drape | iG-CV / kSTEP · 2.50 / 0.1 | iIN / tZERO · 25.40 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tZERO NOW / tZERO ZERO · 0.67 / 0.05 | tZERO NOW / tZERO ZERO · 0.67 / 0.05 |
| legend | tZERO NOW / tZERO · 0.10 / 0.05 | tZERO NOW / tZERO · 0.10 / 0.05 |
| motion | kSTEP / sGAIN · 7.52 / 0.1 | kFADE / tZERO · 10.60 / 0.1 |
| plug | kFADE / oOUT · 4.13 / 0.1 | iG-CV / oOUT · 4.83 / 0.1 |
| print | white / edge · 0.60 / 0.6 | white / edge · 0.60 / 0.6 |
| reach | kFADE / oOUT · 1.13 / 0.1 | kFADE / tZERO · 4.50 / 0.1 |
| screw | oMOVE / M3-2 · 8.50 / 0.05 | iIN / M3-2 · 10.50 / 0.05 |
| sector-edge | numbers / edge · 0.91 / 0.6 | numbers / edge · 4.71 / 0.6 |
| sector-label | numbers / sGAIN GAIN · 0.75 / 0.2 | numbers / kSTEP STEP · 3.01 / 0.2 |
| sector-lead | numbers / iG-CV · 2.21 / 0.15 | numbers / iG-CV · 66.73 / 0.15 |
| sector-screw | numbers / M3-2 · 48.29 / 0.1 | numbers / M3-1 · 30.62 / 0.1 |
| sector-spacing | kSTEP.11 / kSTEP.12 · 1.45 / 0.2 | kSTEP.11 / kSTEP.12 · 1.45 / 0.2 |
| sector-sweep | numbers / kSTEP · 1.25 / 0.15 | numbers / kSTEP · 1.25 / 0.15 |
| sector-title | numbers / title · 49.31 / 0.2 | numbers / title · 14.59 / 0.2 |
| span | sGAIN / kSTEP · 57.71 / 0 | sGAIN / kSTEP · 62.60 / 0 |
| strip | M3 / rail · 2.44 / 0 | M3 / rail · 2.48 / 0 |
| support | jack shoulders · 90.00 / 12 | jack shoulders · 44.48 / 12 |
| web | M3-1 / edge · 0.91 / 0.8 | M3-1 / edge · 0.91 / 0.8 |

## Narrower ones that failed

By area alone the parts would need 3 HP. Each trial squeezes the arrangement sideways and keeps parts, letters and hands at full size. It rules out this arrangement, not every other.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | reach · kFADE / oOUT · -6.29 / 0.1 | column · iG-CV / iIN · 0.00 / 13.68 |
| 4 | reach · kFADE / oOUT · -3.80 / 0.1 | column · iG-CV / iIN · 0.00 / 13.68 |
| 5 | sector-edge · numbers / edge · -0.92 / 0.6 | column · iG-CV / iIN · 0.00 / 13.68 |
| 6 | chosen | column · iG-CV / iIN · 0.00 / 13.68 |
| 7 | not needed | column · iG-CV / iIN · 0.00 / 13.68 |
| 8 | not needed | adjacent · iIN / neighbour · -1.00 / 0.05 |
| 9 | not needed | adjacent · iIN / neighbour · -0.51 / 0.05 |
| 10 | not needed | adjacent · iIN / neighbour · 0.01 / 0.05 |
