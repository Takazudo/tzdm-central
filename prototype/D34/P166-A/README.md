# P166-A Rounded Stairs: 6 or 11 HP

**Drawing only. Paper, fit, hand and hardware tests are NOT RUN.**

Same LFO, a sequencer clock in CLK. The LFO may do what it likes, OUT only steps on the beat.

**Try this on both.** Patch CLK last. Then change STEPS between two beats and listen for the change on the next one.

**Reject it** if the lead in S-CV has to come out before CLK goes in.

The clock takes the free place under the inputs. Everything a player knows from Core stays where it was.

The numbers beside STEPS count stairs. The lamps show the lever positions, not the stair in play. Watch EDGE for that.

## Compact: 6 HP, 30.0 mm

Both levers stand together at the top, so one hand sets the height and the bend of a stair. The jacks cross over below: inputs left, outputs right.

Closest pair of grips sROUND / sSTEPS · 2.00 / 0.1 mm.

Jacks in order: IN, S-CV, CLK, OUT, EDGE. Hanging leads hide no name of a control and 27% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

## Play: 11 HP, 55.48 mm

STEPS and ROUND stand at the two edges, one for each hand, with OFFSET between them for a third finger. All jacks lie in one row at the foot.

Closest pair of grips iCLK / iS-CV · 1.12 / 0.1 mm.

Jacks in order: IN, S-CV, CLK, OUT, EDGE. Hanging leads hide no name of a control and 45% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Both carry the same 8 parts

[Circuit](../../C34/P166-A.md) · [Parts](../../C34/P166-A.csv) · [What the review saw](../review.md#p166)

x, y in mm from the top left. Switch states read from top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| sSTEPS | STEPS | Number of stairs between −5 and +5 V | 2…16 in 15 zones | PTL30-10R0-103B2 | 19, 35 | 9, 42 |
| sROUND | ROUND | Time in which one stair bends into the next | 0…250 ms | PTL30-10R0-103B2 | 6, 35 turned | 46.48, 42 |
| bOFFSET | OFFSET | Slides the input under the stairs. With nothing in IN it climbs them by hand | −5…+5 V | PTV09A-4225F-B103 | 15, 67 | 28.74, 66 |
| iIN | IN | Voltage to cut into stairs | −5…+5 V, survives ±12 V | HYCW-PJ301CM-146B | 5.5, 81.5 | 5.5, 106 |
| iS-CV | S-CV | Adds to STEPS | −5…+5 V, 3 stairs per volt | HYCW-PJ301CM-146B | 5.5, 95.5 | 16.62, 106 |
| oOUT | OUT | The stairs | −5…+5 V | HYCW-PJ301CM-146B | 24.5, 86 | 38.86, 106 |
| oEDGE | EDGE | One pulse 1 ms after a stair begins | 0/5 V, 2 ms | HYCW-PJ301CM-146B | 24.5, 101 | 49.98, 106 |
| iCLK | CLK | A rising edge lets OUT go to the stair under IN | rises at 1.83 V, falls at 1.33 V | HYCW-PJ301CM-146B | 5.5, 109.5 | 27.74, 106 |

A turned fader has its terminals 1 and 3 swapped, so that up is still more.

## Tightest places

Actual / required, mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.50 / 0.05 | iIN / neighbour · 0.50 / 0.05 |
| body | iCLK / iS-CV · 0.32 / 0.1 | iIN / support · 0.65 / 0.05 |
| centre | bOFFSET / label mask · 1.90 / 0.05 | bOFFSET / label mask · 11.30 / 0.05 |
| column | iCLK / iS-CV · 14.00 / 13.68 | — |
| drape | bOFFSET / iIN · 6.33 / 0.1 | bOFFSET / iCLK · 29.01 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bOFFSET + / bOFFSET OFFSET · 0.67 / 0.05 | bOFFSET + / bOFFSET OFFSET · 0.67 / 0.05 |
| legend | iIN IN / iIN · 0.63 / 0.05 | iS-CV S-CV / iS-CV · 0.60 / 0.05 |
| motion | sROUND / sSTEPS · 6.30 / 0.1 | bOFFSET / sROUND · 10.43 / 0.1 |
| pitch | sROUND / sSTEPS · 13.00 / 9.7 | sROUND / sSTEPS · 37.48 / 9.7 |
| plug | iCLK / iS-CV · 4.00 / 0.1 | iCLK / iS-CV · 1.12 / 0.1 |
| print | white / edge · 0.60 / 0.6 | white / edge · 0.60 / 0.6 |
| reach | sROUND / sSTEPS · 2.00 / 0.1 | iCLK / iS-CV · 1.12 / 0.1 |
| screw | iCLK / M3-2 · 8.00 / 0.05 | iIN / M3-2 · 11.50 / 0.05 |
| sector-edge | numbers / edge · 4.06 / 0.6 | numbers / edge · 12.90 / 0.6 |
| sector-label | numbers / sSTEPS STEPS · 5.31 / 0.2 | numbers / sSTEPS STEPS · 5.31 / 0.2 |
| sector-lead | numbers / iIN · 34.15 / 0.15 | numbers / iS-CV · 47.21 / 0.15 |
| sector-screw | numbers / M3-1 · 14.13 / 0.1 | numbers / M3-1 · 35.62 / 0.1 |
| sector-spacing | sSTEPS.4 / sSTEPS.5 · 0.95 / 0.2 | sSTEPS.4 / sSTEPS.5 · 0.95 / 0.2 |
| sector-sweep | numbers / sSTEPS · 0.55 / 0.15 | numbers / sSTEPS · 0.55 / 0.15 |
| sector-title | numbers / title · 14.73 / 0.2 | numbers / title · 19.13 / 0.2 |
| span | sSTEPS / bOFFSET · 57.58 / 0 | sSTEPS / sROUND · 56.68 / 0 |
| strip | M3 / rail · 2.44 / 0 | M3 / rail · 2.48 / 0 |
| support | jack shoulders · 30.22 / 12 | jack shoulders · 44.48 / 12 |
| web | M3-1 / edge · 0.91 / 0.8 | M3-1 / edge · 0.91 / 0.8 |

## Narrower ones that failed

By area alone the parts would need 4 HP. Each trial squeezes the arrangement sideways and keeps parts, letters and hands at full size. It rules out this arrangement, not every other.

| HP | Compact | Play |
| --- | --- | --- |
| 4 | legend · oEDGE EDGE / iS-CV · -2.81 / 0.05 | column · iCLK / iIN · 0.00 / 13.68 |
| 5 | adjacent · sROUND / neighbour · -0.50 / 0.05 | column · iCLK / iS-CV · 0.00 / 13.68 |
| 6 | chosen | column · iCLK / iS-CV · 0.00 / 13.68 |
| 7 | not needed | column · iCLK / iS-CV · 0.00 / 13.68 |
| 8 | not needed | column · iCLK / iS-CV · 0.00 / 13.68 |
| 9 | not needed | column · iCLK / iS-CV · 0.00 / 13.68 |
| 10 | not needed | adjacent · iIN / neighbour · 0.01 / 0.05 |
