# Voltage Canon · P003-Core

**Proposed front · Physical hold · Hardware tests NOT RUN**

Start with Core for four distinct delays and a freely weighted fifth contour. A only earns its return control when the accent should come round again.

## Play the difference

Send Q1 through Q4 to four filter inputs and SUM to a fifth. Turn LEVEL and all four weights fully up. Hold CLEAR for 5 ms and release with CLK low. Clock in 4, 0, 0 and 0 V. Expect one brightening to travel from left to right and about 1 V on SUM each tick. After tick four only Q4 holds the accent.

For a separate crossfade, clear again and clock in 4, 0, 0 and 2 V. Pause after tick four with Q1 at 2 V and Q4 at 4 V. Leave LEVEL and TAP1 full. Lower TAP4 fully before you start. Monitor SUM alone on the fifth filter. Sweep TAP1 down as TAP4 rises, then reverse. Expect SUM to move from about 0.5 V to 1 V and back. The two red lamps follow their weighted voltages while the individual Q outputs hold their values.

**Listen for trouble.** An early copy could put the accent in two voices at once. Pause with a populated tap and check for droop separately.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 10 HP · 50.5 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 15 HP · 75.8 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** Trace each slot down past the offset source row to its own Q. The lone upper knob controls the resulting mean.

**Play.** Send the source into the left column and follow a continuous run of four outputs under the longer crossfade. SUM hangs below Q1 and Q2.

On Compact patch Q1–4 first, then let IN, CLK, CLEAR and SUM drop between the lower names. On Play lead the source bundle down the left edge and fan each Q downward.

**Selection.** Compact saves 5 HP against Play. Prefer the short span for a one-hand crossfade. Play separates the clock from the Q row for frequent repatching. The earlier width study allowed 12 HP.

**Proposed hand test.** Fit all Q leads and SUM. Run TAP1 and TAP4 to opposite ends twice. Reject a cable touching either cap or any change to Q4 caused by moving its weight.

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
| screw | kLEVEL / M3-1 · 9.61641 / 0.05 | oSUM / M3-2 · 23.8036 / 0.05 |
| span | kLEVEL / sTAP4 · 51.9932 / 0 | kLEVEL / sTAP4 · 42.9592 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 45.0824 / 12 | jack shoulders · 87.6926 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P003-Core.md). Each drawing retains all 13 fitted front assignments. Check the [population](../../C01/P003-Core-bom.md) before treating a control as an extra part.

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

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
