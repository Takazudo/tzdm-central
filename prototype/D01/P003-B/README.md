# Voltage Canon · P003-B

**Proposed front · Physical hold · Hardware tests NOT RUN**

Keep B for a pedal under a moving duet. Core shifts every voice on each tick. Hold long-duration claims until both stores are measured.

## Play the difference

Clock in 1, 2, 3 and 4 V after CLEAR. Raise FREEZE for the next two clocks carrying 5 and 0 V. Send Q3 and Q4 to sustained voices. They should keep 2 and 1 V. Lower the gate, wait, then clock 3 V. Listen for the THAW accent only on that copy. Read Q1–4 as 3, 0, 5 and 2 V.

Set LEVEL high and use an external gate to hold the back pair. Watch TAP3 and TAP4 while sweeping TAP1 against TAP4. Their lamps reflect weighted levels even during a hold.

**Listen for trouble.** A held note can drift in warmth. Compare the back pair at the start and end of a one-second pause before crediting a sustained chord.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 12 HP · 60.6 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 16 HP · 80.9 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** FREEZE sits above the rear taps. THAW ends the Q row. Its name shifts 1 mm to the right to clear the falling SUM lead.

**Play.** The gate ends the left input stack. Find THAW across the width, below and just outside Q4, with SUM isolated below the first two voices.

Patch the Q row and THAW before threading the upper row down between their names. On Play gather the four inputs at left and run THAW straight down at right.

**Selection.** Compact saves 4 HP against Play. Keep the closer freeze and release connections for a short two-hand patch. Play has more margin between weighted voices and separates the state ports. The earlier width study allowed 14 HP.

**Proposed hand test.** Patch all ten jacks. Ride both outside weights, identify THAW beside Q4 and release FREEZE between clocks. Reject a hidden THAW name, coupled caps or an early accent.

## Width and reach ledger

The body area first fits at 6 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 6 | column | iCLEAR / iCLK | 0 / 13.68 |
| 7 | column | iCLEAR / iCLK | 0 / 13.68 |
| 8 | column | iCLEAR / iCLK | 0 / 13.68 |
| 9 | column | iCLEAR / iCLK | 0 / 13.68 |
| 10 | column | iCLEAR / iCLK | 0 / 13.68 |
| 11 | reach | sTAP2 / sTAP3 | -0.8269 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.5 / 0.05 | oTHAW / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.65 / 0.05 | oTHAW / support · 0.35 / 0.05 |
| column | iCLEAR / oQ2 · 22 / 13.68 | oQ1 / oSUM · 19 / 13.68 |
| drape | iIN / sTAP1 · 10.9408 / 0.1 | oQ1 / sTAP1 · 12.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iFREEZE FREEZE / iCLEAR CLEAR · 1.7956 / 0.05 | sTAP1 TAP1 / iCLEAR CLEAR · 5.4088 / 0.05 |
| legend | oTHAW THAW / oTHAW · 0.6116 / 0.05 | iFREEZE FREEZE / iFREEZE · 0.262323 / 0.05 |
| motion | sTAP2 / sTAP3 · 4.412 / 0.1 | sTAP1 / sTAP2 · 7.3 / 0.1 |
| pitch | sTAP2 / sTAP3 · 11.112 / 9.7 | sTAP1 / sTAP2 · 14 / 9.7 |
| plug | iCLEAR / iCLK · 0.9 / 0.1 | oQ1 / oQ2 · 4 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sTAP2 / sTAP3 · 0.112 / 0.1 | sTAP1 / sTAP2 · 3 / 0.1 |
| screw | oQ1 / M3-2 · 10.5179 / 0.05 | iFREEZE / M3-2 · 12.5 / 0.05 |
| span | kLEVEL / sTAP4 · 53.9232 / 0 | kLEVEL / sTAP4 · 42.9592 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 54.123 / 12 | jack shoulders · 106.104 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P003-B.md). Each drawing retains all 15 fitted front assignments. Check the [population](../../C01/P003-B-bom.md) before treating a control as an extra part.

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
| iFREEZE | FREEZE | Preserve Q3 and Q4 while high | iFREEZE.panel |
| oTHAW | THAW | Pulse on first resumed transfer | oTHAW.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
