# P167-A Fuzzy Borders: 6 or 13 HP

**Drawing only. Paper, fit, hand and hardware tests are NOT RUN.**

Envelope into F-CV. Each phrase begins on the right notes and falls apart towards its end.

**Try this on both.** Set FUZZ low, patch an envelope into F-CV and ride FUZZ against it.

**Reject it** if the third lead at the top makes the lower end of FUZZ hard to reach.

F-CV sits next to the lever it adds to on Compact, and with the other inputs on Play.

The lamp follows FUZZ. Which note won is seen at UPPER and LOWER only. The marks around ROOT stand in the middle of their zones.

## Compact: 6 HP, 30.0 mm

One column of jacks, the answer below the question. FUZZ stands above ROOT because it moves all the time and the key does not.

Closest pair of grips kROOT / oOUT · 2.22 / 0.1 mm.

Jacks in order: IN, TRIG, F-CV, OUT, UPPER, LOWER. Hanging leads hide no name of a control and 0% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

## Play: 13 HP, 65.64 mm

FUZZ stands right above OUT, with LOWER to its left and UPPER to its right. The three jacks show the decision. Key and scale keep to the other side.

Closest pair of grips iF-CV / iTRIG · 0.93 / 0.1 mm.

Jacks in order: IN, TRIG, F-CV, LOWER, OUT, UPPER. Hanging leads hide no name of a control and 45% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Both carry the same 9 parts

[Circuit](../../C34/P167-A.md) · [Parts](../../C34/P167-A.csv) · [What the review saw](../review.md#p167)

x, y in mm from the top left. Switch states read from top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| sFUZZ | FUZZ | Width of the zone in which chance decides | 0…100% of the gap between two notes | PTL30-10R0-103B2 | 21, 36 | 49.212, 50 |
| kROOT | ROOT | Key of the scale | 12 zones C…B, 10% of a zone as hysteresis | PTV09A-4025F-B104 | 19, 72 | 13, 36 |
| tMINOR | MINOR · MINOR · MAJOR | Major or natural minor | 2 states, read every 1 ms, accepted after 8 equal reads | 2MS1T1B1M2QES-5 | 22.5, 102 | 13, 67 |
| iIN | IN | Pitch to place on the scale | 0…5 V, survives ±12 V | HYCW-PJ301CM-146B | 5.5, 19 | 5.5, 107 |
| iTRIG | TRIG | A rising edge asks for one decision | rises at 1.83 V, falls at 1.33 V | HYCW-PJ301CM-146B | 5.5, 34 | 16.428, 107 |
| oOUT | OUT | The chosen note | 0…5 V, 1 V/oct, 0 V = C | HYCW-PJ301CM-146B | 5.5, 63 | 49.212, 107 |
| oUPPER | UPPER | The note above won | 0/5 V, 2 ms | HYCW-PJ301CM-146B | 5.5, 93 | 60.14, 107 |
| oLOWER | LOWER | The note below won | 0/5 V, 2 ms | HYCW-PJ301CM-146B | 5.5, 109 | 38.284, 107 |
| iF-CV | F-CV | Adds to FUZZ | −5…+5 V, 20% per volt | HYCW-PJ301CM-146B | 5.5, 49 | 27.356, 107 |

## Tightest places

Actual / required, mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iF-CV / neighbour · 0.50 / 0.05 | iIN / neighbour · 0.50 / 0.05 |
| body | iF-CV / oOUT · 0.32 / 0.1 | iIN / support · 0.65 / 0.05 |
| column | iF-CV / oOUT · 14.00 / 13.68 | — |
| drape | iF-CV / kROOT · 2.50 / 0.1 | iTRIG / tMINOR · 30.46 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11 / 0.05 | tMINOR MINOR / tMINOR · 0.11 / 0.05 |
| motion | kROOT / sFUZZ · 11.50 / 0.1 | kROOT / tMINOR · 20.40 / 0.1 |
| plug | iF-CV / oOUT · 4.00 / 0.1 | iF-CV / iTRIG · 0.93 / 0.1 |
| print | white / edge · 0.60 / 0.6 | white / edge · 0.60 / 0.6 |
| reach | kROOT / oOUT · 2.22 / 0.1 | iF-CV / iTRIG · 0.93 / 0.1 |
| screw | oLOWER / M3-2 · 8.50 / 0.05 | iIN / M3-2 · 10.50 / 0.05 |
| sector-edge | numbers / edge · 1.46 / 0.6 | numbers / edge · 3.64 / 0.6 |
| sector-label | numbers / kROOT ROOT · 2.60 / 0.2 | numbers / kROOT ROOT · 2.60 / 0.2 |
| sector-lead | numbers / iF-CV · 2.14 / 0.15 | numbers / iIN · 62.70 / 0.15 |
| sector-screw | numbers / M3-2 · 44.26 / 0.1 | numbers / M3-1 · 41.76 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19 / 0.2 | kROOT.5 / kROOT.6 · 2.19 / 0.2 |
| sector-sweep | numbers / kROOT · 1.73 / 0.15 | numbers / kROOT · 1.73 / 0.15 |
| sector-title | numbers / title · 45.26 / 0.2 | numbers / title · 18.59 / 0.2 |
| span | sFUZZ / kROOT · 53.71 / 0 | sFUZZ / kROOT · 58.45 / 0 |
| strip | M3 / rail · 2.44 / 0 | M3 / rail · 2.48 / 0 |
| support | jack shoulders · 90.00 / 12 | jack shoulders · 54.64 / 12 |
| web | M3-1 / edge · 0.91 / 0.8 | M3-1 / edge · 0.91 / 0.8 |

## Narrower ones that failed

By area alone the parts would need 3 HP. Each trial squeezes the arrangement sideways and keeps parts, letters and hands at full size. It rules out this arrangement, not every other.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | sector-edge · numbers / edge · -4.08 / 0.6 | column · iF-CV / iIN · 0.00 / 13.68 |
| 4 | sector-edge · numbers / edge · -2.21 / 0.6 | column · iF-CV / iIN · 0.00 / 13.68 |
| 5 | sector-edge · numbers / edge · -0.38 / 0.6 | column · iF-CV / iIN · 0.00 / 13.68 |
| 6 | chosen | column · iF-CV / iTRIG · 0.00 / 13.68 |
| 7 | not needed | column · iF-CV / iTRIG · 0.00 / 13.68 |
| 8 | not needed | column · iF-CV / iTRIG · 0.00 / 13.68 |
| 9 | not needed | column · iF-CV / iTRIG · 0.00 / 13.68 |
| 10 | not needed | column · iF-CV / iTRIG · 0.00 / 13.68 |
| 11 | not needed | column · iF-CV / iTRIG · 0.00 / 13.68 |
| 12 | not needed | plug · iF-CV / iTRIG · 0.09 / 0.1 |
