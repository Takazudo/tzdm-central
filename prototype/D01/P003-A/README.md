# Voltage Canon · P003-A

**Proposed front · Physical hold · Hardware tests NOT RUN**

Keep A for a repeating ghost on a dry source. Core gives one pass and has no recirculation to trim.

## Play the difference

Set LEVEL and all four weights high. Hold CLEAR for 5 ms and release with CLK low. Clock a single 4 V accent followed by zeros into IN at 50 Hz with RETURN full. Listen to Q1 as modulation and compare SUM. Expect about 2.04 V on Q1 at tick 5 and 1.04 V at tick 9. Pull TAP4 down. Its contribution to SUM should vanish while the return from Q4 continues.

Repeat the accent with RETURN halfway. Expect a quieter first repeat of about 1.02 V and faster decay. At 50 Hz the repeats still arrive every four clocks (80 ms) at either setting. Keep one hand on RETURN and change LEVEL with the other. LEVEL changes SUM alone. The red lamps show each tap’s contribution before LEVEL.

**Listen for trouble.** Sustained input can pin the write summer at its upper limit. Listen for decay with the source at zero before interpreting a long plateau as feedback.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 10 HP · 50.5 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 15 HP · 75.8 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** RETURN sits over the new write at TAP1. LEVEL sits over the old end. Use the whole width to separate those two grips.

**Play.** RETURN moves above its source at Q4. LEVEL moves over the SUM side. The left column now takes all three input leads.

Use the staggered bottom rows for Compact so no plug hangs across the first tap. On Play feed the left rail of inputs downward and leave the right corner free for RETURN.

**Selection.** Compact saves 5 HP against Play. Choose the short reach from RETURN to the first echo. Play makes the source of feedback more obvious when tracing a complicated patch. The earlier width study allowed 12 HP.

**Proposed hand test.** With all five outputs patched, fade opposite end taps and raise RETURN without moving LEVEL. Reject if a weight changes the dry memory or the echo grows each lap.

## Width and reach ledger

The body area first fits at 6 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 6 | column | iCLEAR / iCLK | 0 / 13.68 |
| 7 | column | iCLEAR / iCLK | 0 / 13.68 |
| 8 | column | iCLEAR / iCLK | 0 / 13.68 |
| 9 | reach | sTAP1 / sTAP2 | -0.7245 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | sTAP4 / neighbour · 0.15 / 0.05 | iCLEAR / neighbour · 1 / 0.05 |
| body | iIN / support · 0.65 / 0.05 | iCLEAR / support · 1.15 / 0.05 |
| column | iCLEAR / oQ2 · 22 / 13.68 | oQ1 / oSUM · 19 / 13.68 |
| drape | iIN / sTAP1 · 10.9408 / 0.1 | oQ1 / sTAP1 · 12.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTAP3 TAP3 / iCLEAR CLEAR · 3.626 / 0.05 | sTAP1 TAP1 / iCLEAR CLEAR · 5.4088 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iCLEAR CLEAR / iCLEAR · 0.568762 / 0.05 |
| motion | sTAP1 / sTAP2 · 4.75 / 0.1 | sTAP1 / sTAP2 · 7.3 / 0.1 |
| pitch | sTAP1 / sTAP2 · 11.45 / 9.7 | sTAP1 / sTAP2 · 14 / 9.7 |
| plug | iCLEAR / iCLK · 1.166 / 0.1 | oQ1 / oQ2 · 4 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sTAP1 / sTAP2 · 0.45 / 0.1 | sTAP1 / sTAP2 · 3 / 0.1 |
| screw | kLEVEL / M3-1 · 3.05753 / 0.05 | kRETURN / M3-1 · 3.05753 / 0.05 |
| span | sTAP1 / sTAP4 · 59.0634 / 0 | sTAP1 / sTAP4 · 53.0938 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 45.0824 / 12 | jack shoulders · 87.6926 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P003-A.md). Each drawing retains all 14 fitted front assignments. Check the [population](../../C01/P003-A-bom.md) before treating a control as an extra part.

| ID | Printed name | Function | Fitted instance |
| --- | --- | --- | --- |
| sTAP1 | TAP1 | Weight the copy at Q1 | partsTAP1 |
| sTAP2 | TAP2 | Weight the copy at Q2 | partsTAP2 |
| sTAP3 | TAP3 | Weight the copy at Q3 | partsTAP3 |
| sTAP4 | TAP4 | Weight the copy at Q4 | partsTAP4 |
| kLEVEL | LEVEL | Scale the four-way mean | partkLEVEL |
| iIN | IN | Source for the first memory | iIN.panel |
| iCLK | CLK | Start one timed advance | iCLK.panel |
| iCLEAR | CLEAR | Discharge both banks, even during freeze | iCLEAR.panel |
| oQ1 | Q1 | Buffered memory 1 | oQ1.panel |
| oQ2 | Q2 | Buffered memory 2 | oQ2.panel |
| oQ3 | Q3 | Buffered memory 3 | oQ3.panel |
| oQ4 | Q4 | Buffered memory 4 | oQ4.panel |
| oSUM | SUM | Mean after tap weights and master level | oSUM.panel |
| kRETURN | RETURN | Feed Q4 back to the write summer | partkRETURN |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
