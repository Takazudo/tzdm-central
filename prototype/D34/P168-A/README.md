# P168-A Rung Gates: 7 or 12 HP

**Drawing only. Paper, fit, hand and hardware tests are NOT RUN.**

Slow LFO into IN and the switch at DOT: one gate walks over the six outputs, a sequencer drawn by a voltage.

**Try this on both.** Flip DOT while an LFO runs, then cross the two levers so that the dot walks backwards.

**Reject it** if DOT sits so near HYST that turning one flips the other.

The switch changes the picture of all six gates at once, so it stands apart from the levers.

The lamps show where TOP and BOTTOM stand. No lamp shows the gates, so use an envelope or a meter to see them.

## Compact: 7 HP, 35.16 mm

The six gates stack in one column with G6 on top, like the ladder in the voltage. The two levers frame it from the side.

Closest pair of grips sBOTTOM / sTOP · 0.50 / 0.1 mm.

Jacks in order: IN, G6, G5, G4, G3, G2, G1. Hanging leads hide no name of a control and 0% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

## Play: 12 HP, 60.6 mm

The gates climb like stairs from G1 to G6. No lead crosses a lower jack or its name, so you can repatch one voice while the others play.

Closest pair of grips kHYST / tDOT · 1.21 / 0.1 mm.

Jacks in order: G1, G2, G3, G4, G5, G6, IN. Hanging leads hide no name of a control and 46% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Both carry the same 11 parts

[Circuit](../../C34/P168-A.md) · [Parts](../../C34/P168-A.csv) · [What the review saw](../review.md#p168)

x, y in mm from the top left. Switch states read from top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| sTOP | TOP | Voltage at which G6 lights | 0…5 V | PTL30-10R0-103B2 | 29, 36 turned | 21, 34 |
| sBOTTOM | BOTTOM | Voltage at which G1 lights | 0…5 V | PTL30-10R0-103B2 | 17.5, 36 | 7, 34 |
| kHYST | HYST | How far a gate must fall below its line before it goes out | 16…229 mV | PTV09A-4025F-B104 | 24, 74 | 50.6, 19 |
| iIN | IN | Voltage that climbs the ladder | 0…5 V, survives ±12 V | HYCW-PJ301CM-146B | 5.5, 19 | 6, 76 |
| oG1 | G1 | Rung 1, at BOTTOM | 0/5 V | HYCW-PJ301CM-146B | 5.5, 108 | 14, 109 |
| oG2 | G2 | Rung 2 | 0/5 V | HYCW-PJ301CM-146B | 5.5, 94 | 22, 95.2 |
| oG3 | G3 | Rung 3 | 0/5 V | HYCW-PJ301CM-146B | 5.5, 80 | 30, 81.4 |
| oG4 | G4 | Rung 4 | 0/5 V | HYCW-PJ301CM-146B | 5.5, 66 | 38, 67.6 |
| oG5 | G5 | Rung 5 | 0/5 V | HYCW-PJ301CM-146B | 5.5, 52 | 46, 53.8 |
| oG6 | G6 | Rung 6, at TOP | 0/5 V | HYCW-PJ301CM-146B | 5.5, 38 | 54, 40 |
| tDOT | DOT · BAR · DOT | Fill the ladder up to the voltage, or light only the last rung | 2 states | 2MS1T1B1M2QES-5 | 24, 104 | 36, 24 |

A turned fader has its terminals 1 and 3 swapped, so that up is still more.

## Tightest places

Actual / required, mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.50 / 0.05 | iIN / neighbour · 1.00 / 0.05 |
| body | oG1 / oG2 · 0.32 / 0.1 | oG1 / oG2 · 0.12 / 0.1 |
| column | oG1 / oG2 · 14.00 / 13.68 | oG1 / oG2 · 13.80 / 13.68 |
| drape | iIN / sBOTTOM · 4.50 / 0.1 | kHYST / oG6 · 10.27 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDOT BAR / tDOT DOT · 0.66 / 0.05 | tDOT BAR / tDOT DOT · 0.66 / 0.05 |
| legend | tDOT BAR / tDOT · 0.17 / 0.05 | tDOT BAR / tDOT · 0.17 / 0.05 |
| motion | sBOTTOM / sTOP · 4.80 / 0.1 | sBOTTOM / sTOP · 7.30 / 0.1 |
| pitch | sBOTTOM / sTOP · 11.50 / 9.7 | sBOTTOM / sTOP · 14.00 / 9.7 |
| plug | oG6 / sBOTTOM · 3.65 / 0.1 | oG1 / oG2 · 5.95 / 0.1 |
| print | white / edge · 0.60 / 0.6 | white / edge · 0.60 / 0.6 |
| reach | sBOTTOM / sTOP · 0.50 / 0.1 | kHYST / tDOT · 1.21 / 0.1 |
| screw | sTOP / M3-1 · 9.25 / 0.05 | kHYST / M3-1 · 4.00 / 0.05 |
| span | sBOTTOM / sTOP · 72.40 / 0 | sBOTTOM / sTOP · 71.44 / 0 |
| strip | M3 / rail · 2.48 / 0 | M3 / rail · 2.50 / 0 |
| support | jack shoulders · 89.00 / 12 | jack shoulders · 79.76 / 12 |
| web | M3-1 / edge · 0.91 / 0.8 | M3-1 / edge · 0.91 / 0.8 |

## Narrower ones that failed

By area alone the parts would need 4 HP. Each trial squeezes the arrangement sideways and keeps parts, letters and hands at full size. It rules out this arrangement, not every other.

| HP | Compact | Play |
| --- | --- | --- |
| 4 | reach · sBOTTOM / sTOP · -4.46 / 0.1 | orientation · sBOTTOM / sTOP · 4.62 / 14 |
| 5 | reach · sBOTTOM / sTOP · -2.82 / 0.1 | orientation · sBOTTOM / sTOP · 5.78 / 14 |
| 6 | reach · sBOTTOM / sTOP · -1.19 / 0.1 | orientation · sBOTTOM / sTOP · 6.93 / 14 |
| 7 | chosen | orientation · sBOTTOM / sTOP · 8.12 / 14 |
| 8 | not needed | orientation · sBOTTOM / sTOP · 9.31 / 14 |
| 9 | not needed | orientation · sBOTTOM / sTOP · 10.47 / 14 |
| 10 | not needed | orientation · sBOTTOM / sTOP · 11.67 / 14 |
| 11 | not needed | orientation · sBOTTOM / sTOP · 12.82 / 14 |
