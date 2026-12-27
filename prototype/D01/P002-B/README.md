# Split Sentence · P002-B

**Proposed front · Physical hold · Hardware tests NOT RUN**

Feature B for canon. Core supplies only the winning contour. Keep sustained-chord claims on hold until retention is measured.

## Play the difference

Patch CVA and CVB to separate sustained voices and CV to a gliding third. Set A1 to 4 V and B1 to 2 V. Send a common rising edge to both lanes after RESET. Expect both held pitches, one HIT and WHO high. Move B1 after 5 ms and trigger A alone. CVB should still give 2 V while the shared voice follows A.

Preset A1 and B1 on their red caps. Strike both lanes, then move B1 while holding GLIDE. The cap light follows the edit even though the saved voice should stay put.

**Listen for trouble.** A bright cap cannot confirm a stored voltage. Check both held outputs over a one-second pause, especially when warm.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 16 HP · 80.9 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 21 HP · 106.3 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** Step down from A3 to B1 across the broad central gap. The two saved outputs sit side by side before the shared CV.

**Play.** GLIDE occupies the gap. Each outer trigger meets its own saved output, with shared events and the sliding voice inside.

Drop all eight leads below the row. On Compact follow the two adjacent red lane nuts before CV. On Play fan each outer pair toward its own voice.

**Selection.** Compact saves 5 HP against Play. Keep the adjacent pair of held outputs for quick two-voice patches. Play trades that pairing for a shorter visual trace from each trigger to its saved voice. The earlier width study allowed 18 HP.

**Proposed hand test.** Patch both requests, CVA, CVB and CV. Cross from A3 to B1 by touch and trace the held B lead. Reject a swapped lane or a changed held voice before its next capture.

## Width and reach ledger

The body area first fits at 7 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 7 | column | iRESET / iTRIGA | 0 / 13.68 |
| 8 | column | iRESET / iTRIGB | 0 / 13.68 |
| 9 | column | iRESET / iTRIGB | 0 / 13.68 |
| 10 | column | iRESET / iTRIGB | 0 / 13.68 |
| 11 | column | iRESET / iTRIGB | 0 / 13.68 |
| 12 | column | iRESET / iTRIGB | 0 / 13.68 |
| 13 | column | iRESET / iTRIGB | 0 / 13.68 |
| 14 | column | iRESET / iTRIGB | 0 / 13.68 |
| 15 | column | iRESET / iTRIGB | 0 / 13.68 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | iTRIGA / neighbour · 0.08 / 0.05 | iTRIGA / neighbour · 1 / 0.05 |
| body | iTRIGA / support · 0.23 / 0.05 | iTRIGA / support · 1.15 / 0.05 |
| drape | oWHO / sB3 · 18.2601 / 0.1 | oCVA / sA2 · 26.2508 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIGB TRIGB / iTRIGA TRIGA · 1.8536 / 0.05 | oCVA CVA / iTRIGA TRIGA · 6.5326 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sA1 / sA2 · 4.6 / 0.1 | sA1 / sA2 · 5.8 / 0.1 |
| pitch | sA1 / sA2 · 11.3 / 9.7 | sA1 / sA2 · 12.5 / 9.7 |
| plug | iRESET / iTRIGB · 0.105 / 0.1 | iRESET / oHIT · 3.471 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRESET / iTRIGB · 0.105 / 0.1 | sA1 / sA2 · 1.5 / 0.1 |
| screw | iTRIGA / M3-2 · 12.5 / 0.05 | iTRIGA / M3-2 · 12.5 / 0.05 |
| span | kGLIDE / sB1 · 41.5944 / 0 | sA3 / sB1 · 53.1747 / 0 |
| strip | M3 / rail · 2.485 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 70.74 / 12 | jack shoulders · 94.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P002-B.md). Each drawing retains all 15 fitted front assignments. Check the [population](../../C01/P002-B-bom.md) before treating a control as an extra part.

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
| oCVA | CVA | Hold last accepted A sample | oCVA.panel |
| oCVB | CVB | Hold last accepted B sample | oCVB.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
