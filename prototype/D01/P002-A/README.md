# Split Sentence · P002-A

**Proposed front · Physical hold · Hardware tests NOT RUN**

Keep A for rhythmic interruption. Core gives both hands a turn immediately and cannot turn discarded notes into percussion.

## Play the difference

Patch CV to the bass, HIT to its attack and LOST to a rim sound. Put LOCK halfway and GLIDE low. After RESET, request A at zero and B at 100 and 251 ms. Expect the rim alone on the early B. The later B still plays B1. Repeat with LOCK at zero to hear both answers.

Start with both caps at mid travel. From A3, reach down and right to B1 on Compact. On Play, lift across the GLIDE and LOCK column to B1 at the same height. Use one finger on each knob to compare a slower slide with a missing answer. The red caps show programmed heights even on discarded notes.

**Listen for trouble.** A second win by the owner renews the lock. A mistaken retrigger can make a sensible setting sound like a stuck lane.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 14 HP · 70.8 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 19 HP · 96.12 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** From the middle of A3 move 14 mm right and 15 mm down to the middle of B1. The two time controls sit above the staggered phrases, with LOCK over the answering hand.

**Play.** From the middle of A3 reach 31.72 mm straight right to the middle of B1. Cross between GLIDE above and LOCK below. Find LOST directly under LOCK.

Take the compact trigger pair down at left and LOST at the far right. On Play bring LOST straight down under LOCK and keep the two outside trigger leads apart.

**Selection.** Compact saves 5 HP against Play. The two upper knobs share a sight line and leave the dropped answer easy to find. Play buys a stronger divider for performers prone to grabbing the wrong time control. The earlier width study allowed 18 HP.

**Proposed hand test.** Fit TRIGA, TRIGB and LOST. Centre both caps by eye, then find B1 by feel from A3. Turn LOCK without altering GLIDE. Reject a missed lane, a moved neighbor or B2 after just one rejected B.

## Width and reach ledger

The body area first fits at 7 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 7 | column | iRESET / iTRIGB | 0 / 13.68 |
| 8 | column | iRESET / iTRIGB | 0 / 13.68 |
| 9 | column | iRESET / iTRIGB | 0 / 13.68 |
| 10 | column | iRESET / iTRIGB | 0 / 13.68 |
| 11 | column | iRESET / iTRIGB | 0 / 13.68 |
| 12 | column | iRESET / iTRIGB | 0 / 13.68 |
| 13 | column | iRESET / iTRIGB | 0 / 13.68 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | iTRIGA / neighbour · 0.08 / 0.05 | iTRIGA / neighbour · 1 / 0.05 |
| body | iTRIGA / support · 0.23 / 0.05 | iTRIGA / support · 1.15 / 0.05 |
| drape | oLOST / sB3 · 18.2601 / 0.1 | kLOCK / oLOST · 21 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIGB TRIGB / iTRIGA TRIGA · 1.8546 / 0.05 | iTRIGA TRIGA / iRESET RESET · 5.896 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sA1 / sA2 · 4.6 / 0.1 | sA1 / sA2 · 5.8 / 0.1 |
| pitch | sA1 / sA2 · 11.3 / 9.7 | sA1 / sA2 · 12.5 / 9.7 |
| plug | iRESET / iTRIGB · 0.106 / 0.1 | iRESET / iTRIGA · 4.02 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRESET / iTRIGB · 0.106 / 0.1 | kGLIDE / sA3 · 1.45626 / 0.1 |
| screw | kLOCK / M3-1 · 5.27175 / 0.05 | iTRIGA / M3-2 · 12.5 / 0.05 |
| span | sA3 / sB1 · 57.3949 / 0 | sA3 / sB1 · 60.9954 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 60.64 / 12 | jack shoulders · 84.12 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P002-A.md). Each drawing retains all 15 fitted front assignments. Check the [population](../../C01/P002-A-bom.md) before treating a control as an extra part.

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
| kLOCK | LOCK | Extend exclusive control after a win | kLOCK.panel |
| oLOST | LOST | Pulse for a discarded lock request | oLOST.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
