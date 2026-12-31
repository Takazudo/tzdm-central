# P170-B Scale Sweep: 7 or 12 HP

**Drawing only. Paper, fit, hand and hardware tests are NOT RUN.**

LFO into F-CV, GLIDE in the middle, MOVE to an envelope on PITCH's oscillator. It speaks only when the slide has landed.

**Try this on both.** Turn GLIDE from short to long between two leaps of SWEEP.

**Reject it** if GLIDE is out of reach while SWEEP is held, or if MOVE is hidden by the lead from PITCH.

GLIDE stands on the way from the lever to the landing pulse at MOVE.

The lamps follow the levers. The note in play is at PITCH. The marks around ROOT stand in the middle of their zones.

## Compact: 7 HP, 35.16 mm

SWEEP and RING stand side by side for two fingers. ROOT and MINOR sit below, out of the way of the stroke.

Closest pair of grips kGLIDE / tMINOR · 0.32 / 0.1 mm.

Jacks in order: IN, F-CV, OUT, PITCH, MOVE. Hanging leads hide no name of a control and 0% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

## Play: 12 HP, 60.6 mm

RING left, SWEEP right, one hand each. Key and scale sit between them, where neither stroke goes.

Closest pair of grips iF-CV / iIN · 2.40 / 0.1 mm.

Jacks in order: IN, F-CV, OUT, PITCH, MOVE. Hanging leads hide no name of a control and 44% of the module name at the foot. A lead that leans sideways can hide more.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Both carry the same 10 parts

[Circuit](../../C34/P170-B.md) · [Parts](../../C34/P170-B.csv) · [What the review saw](../review.md#p170)

x, y in mm from the top left. Switch states read from top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| sSWEEP | SWEEP | Filter note, snapped to the scale | C2…C7 | PTL30-10R0-103B2 | 17.8, 36 | 51.6, 46 |
| sRING | RING | How long the filter rings | Q 1…47 nominal | PTL30-10R0-103B2 | 29.4, 36 turned | 9, 46 |
| kROOT | ROOT | Key of the scale | 12 zones C…B, 10% of a zone as hysteresis | PTV09A-4025F-B104 | 23, 72 | 30.3, 28 |
| tMINOR | MINOR · MINOR · MAJOR | Major or natural minor | 2 states, read every 1 ms, accepted after 8 equal reads | 2MS1T1B1M2QES-5 | 30, 90 | 30.3, 58 |
| iIN | IN | Audio into the filter | ±5 V, survives ±12 V | HYCW-PJ301CM-146B | 5.5, 19 | 5.5, 107 |
| iF-CV | F-CV | Adds to SWEEP before the scale | −5…+5 V, 1 V/oct | HYCW-PJ301CM-146B | 5.5, 38 | 17.9, 107 |
| oOUT | OUT | Band around the note | ±5 V | HYCW-PJ301CM-146B | 5.5, 59 | 30.3, 107 |
| oPITCH | PITCH | The note as a voltage | 0…5 V, 1 V/oct, 0 V = C2 | HYCW-PJ301CM-146B | 5.5, 90 | 42.7, 107 |
| kGLIDE | GLIDE | Time to slide from note to note | 0…500 ms | PTV09A-4025F-B104 | 22.8, 105 | 30.3, 80 |
| oMOVE | MOVE | One pulse on arrival at a new note | 0/5 V, 2 ms | HYCW-PJ301CM-146B | 5.5, 109 | 55.1, 107 |

A turned fader has its terminals 1 and 3 swapped, so that up is still more.

## Tightest places

Actual / required, mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sRING / neighbour · 0.26 / 0.05 | iIN / neighbour · 0.50 / 0.05 |
| body | iF-CV / support · 0.65 / 0.05 | iIN / support · 0.65 / 0.05 |
| column | iF-CV / iIN · 19.00 / 13.68 | — |
| drape | iF-CV / sSWEEP · 4.80 / 0.1 | kGLIDE / oOUT · 16.00 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11 / 0.05 | tMINOR MINOR / tMINOR · 0.11 / 0.05 |
| motion | sRING / sSWEEP · 4.90 / 0.1 | kGLIDE / tMINOR · 11.40 / 0.1 |
| pitch | sRING / sSWEEP · 11.60 / 9.7 | sRING / sSWEEP · 42.60 / 9.7 |
| plug | iF-CV / sSWEEP · 3.95 / 0.1 | iF-CV / iIN · 2.40 / 0.1 |
| print | white / edge · 0.60 / 0.6 | white / edge · 0.60 / 0.6 |
| reach | kGLIDE / tMINOR · 0.32 / 0.1 | iF-CV / iIN · 2.40 / 0.1 |
| screw | oMOVE / M3-2 · 8.50 / 0.05 | iIN / M3-2 · 10.50 / 0.05 |
| sector-edge | numbers / edge · 2.62 / 0.6 | numbers / edge · 18.59 / 0.6 |
| sector-label | numbers / kROOT ROOT · 2.60 / 0.2 | numbers / kROOT ROOT · 2.60 / 0.2 |
| sector-lead | numbers / iF-CV · 6.14 / 0.15 | numbers / iF-CV · 70.91 / 0.15 |
| sector-screw | numbers / M3-2 · 44.64 / 0.1 | numbers / M3-1 · 19.77 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19 / 0.2 | kROOT.5 / kROOT.6 · 2.19 / 0.2 |
| sector-sweep | numbers / kROOT · 1.73 / 0.15 | numbers / kROOT · 1.73 / 0.15 |
| sector-title | numbers / title · 44.87 / 0.2 | numbers / title · 15.48 / 0.2 |
| span | sSWEEP / kROOT · 53.49 / 0 | sSWEEP / sRING · 52.61 / 0 |
| strip | M3 / rail · 2.48 / 0 | M3 / rail · 2.50 / 0 |
| support | jack shoulders · 90.00 / 12 | jack shoulders · 49.60 / 12 |
| web | M3-1 / edge · 0.91 / 0.8 | M3-1 / edge · 0.91 / 0.8 |

## Narrower ones that failed

By area alone the parts would need 4 HP. Each trial squeezes the arrangement sideways and keeps parts, letters and hands at full size. It rules out this arrangement, not every other.

| HP | Compact | Play |
| --- | --- | --- |
| 4 | reach · sRING / sSWEEP · -4.40 / 0.1 | column · iF-CV / iIN · 0.00 / 13.68 |
| 5 | legend · oMOVE MOVE / kGLIDE · -3.85 / 0.05 | column · iF-CV / iIN · 0.00 / 13.68 |
| 6 | legend · oMOVE MOVE / kGLIDE · -1.79 / 0.05 | column · iF-CV / iIN · 0.00 / 13.68 |
| 7 | chosen | column · iF-CV / iIN · 0.00 / 13.68 |
| 8 | not needed | column · iF-CV / iIN · 0.00 / 13.68 |
| 9 | not needed | column · iF-CV / iIN · 0.00 / 13.68 |
| 10 | not needed | adjacent · iIN / neighbour · -0.42 / 0.05 |
| 11 | not needed | adjacent · iIN / neighbour · 0.04 / 0.05 |
