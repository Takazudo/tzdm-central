# Split Sentence · P002-Core

**Proposed front · Physical hold · Hardware tests NOT RUN**

Choose Core for call and response with a single moving voice. B adds held lines that this patch would leave unused.

## Play the difference

Take CV to a bass voice and HIT to its envelope. After RESET, pulse TRIGA, TRIGB, TRIGB, TRIGA and then both from a split trigger, spacing attacks by 100 ms. Expect A1, B1, B2, A2 and A3, with five attacks. WHO should be high at the tie. B1 should answer on the next B request.

Leave GLIDE low. Touch A3 and B1 together, then trade phrases by feel. Read the red faders as preset heights. Use WHO on an external indicator to see which lane owns CV.

**Listen for trouble.** Skew beyond the 100 µs arbitration window makes two events. Use the split trigger for the tie, then separate the edges deliberately.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 14 HP · 70.8 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 19 HP · 96.12 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** The answering triplet starts 15 mm lower. Follow the drop after A3 and leave GLIDE above the break.

**Play.** GLIDE divides two level rows on one horizon. Each trigger enters below the outside of its own phrase, leaving the response knob between the hands.

Compact collects both trigger cords on the left. Play splits them to opposite ends. Let every cable exit below the phrase to leave the A3 to B1 crossing free.

**Selection.** Compact saves 5 HP against Play. Keep the dropped answer for a tactile lane change without an intervening knob. Play suits a player who rides the glide on every exchange. The earlier width study allowed 18 HP.

**Proposed hand test.** With both trigger plugs fitted, find B1 immediately after A3 without looking. Reject a wrong first touch or an accidental glide change during the exchange.

## Width and reach ledger

The body area first fits at 7 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 7 | column | iRESET / iTRIGB | 0 / 13.68 |
| 8 | column | iRESET / iTRIGB | 0 / 13.68 |
| 9 | column | iRESET / iTRIGB | 0 / 13.68 |
| 10 | column | iRESET / iTRIGB | 0 / 13.68 |
| 11 | column | iRESET / iTRIGB | 0 / 13.68 |
| 12 | orientation | sA3 / sB1 | 11.983 / 14 |
| 13 | orientation | sA3 / sB1 | 12.9796 / 14 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | sA1 / neighbour · 0.3 / 0.05 | iTRIGA / neighbour · 1 / 0.05 |
| body | sA1 / support · 0.95 / 0.05 | iTRIGA / support · 1.15 / 0.05 |
| drape | oWHO / sB3 · 18.2508 / 0.1 | iTRIGA / sA1 · 26.2713 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIGB TRIGB / iTRIGA TRIGA · 3.5076 / 0.05 | iTRIGA TRIGA / iRESET RESET · 8.7 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sA1 / sA2 · 4.6 / 0.1 | sA1 / sA2 · 5.8 / 0.1 |
| pitch | sA1 / sA2 · 11.3 / 9.7 | sA1 / sA2 · 12.5 / 9.7 |
| plug | iRESET / iTRIGB · 1.76 / 0.1 | iRESET / iTRIGA · 6.824 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sA1 / sA2 · 0.3 / 0.1 | kGLIDE / sA3 · 1.36 / 0.1 |
| screw | iTRIGA / M3-2 · 12.5 / 0.05 | iTRIGA / M3-2 · 12.5 / 0.05 |
| span | kGLIDE / sB1 · 42.3577 / 0 | sA3 / sB1 · 60.9954 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 58.8 / 12 | jack shoulders · 84.12 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P002-Core.md). Each drawing retains all 13 fitted front assignments. Check the [population](../../C01/P002-Core-bom.md) before treating a control as an extra part.

| ID | Printed name | Function | Fitted instance |
| --- | --- | --- | --- |
| kGLIDE | GLIDE | Lengthen the shared rise and fall | partkGLIDE |
| sA1 | A1 | Set phrase A position 1 | sA1.panel |
| sA2 | A2 | Set phrase A position 2 | sA2.panel |
| sA3 | A3 | Set phrase A position 3 | sA3.panel |
| sB1 | B1 | Set phrase B position 1 | sB1.panel |
| sB2 | B2 | Set phrase B position 2 | sB2.panel |
| sB3 | B3 | Set phrase B position 3 | sB3.panel |
| iTRIGA | TRIGA | Request next A voltage | iTRIGA.panel |
| iTRIGB | TRIGB | Request next B voltage | iTRIGB.panel |
| iRESET | RESET | Clear sequence and inhibit clocks while high | iRESET.panel |
| oCV | CV | Winner through shared slew | oCV.panel |
| oHIT | HIT | One pulse per winning window | oHIT.panel |
| oWHO | WHO | High while A owns shared output | oWHO.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
