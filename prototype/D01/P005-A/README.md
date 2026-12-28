# Voltage Landmarks · P005-A

**Proposed front · Physical hold · Hardware tests NOT RUN**

Choose A for a different answer to the same sweep. Core recalls the same fader in each occupied band on both strokes.

## Play the difference

Feed a slow rising and falling voltage to SCAN. Patch CV to cutoff, STEP to a drum and TOP to an indicator. Pass 1.5 V on the way to 4.5 V and again on the way back. Expect BAND2 going up and BAND4 coming down at the same voltage. The turnaround alone should give no strike. TOP still reports band five.

Set HYST low, centre SHIFT and move FALL from NORM to MIRROR. Give BAND2 and BAND4 very different heights. Compare the red caps as programmed levels. Read the actual high band from TOP.

**Listen for trouble.** Switching FALL can remap the current level without a new STEP. Leave 30 ms for the switch to settle. A brief excursion that returns before capture must preserve the previous direction.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 12 HP · 60.6 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 16 HP · 80.9 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** FALL sits above the lowest band, opposite SHIFT above the upper pair. HYST separates direction from signed offset.

**Play.** Run down the right column from SHIFT through HYST to FALL. The bottom position places the direction switch near TOP without intruding on the fifth slot.

Let the SCAN lead fall below BAND1 and the three red cords fall to its right. On Play leave the approach to FALL clear above TOP. Check the lever with the stiffest plug fitted.

**Selection.** Compact saves 4 HP against Play. Keep the high switch above the low end. It leaves the signed tick in the same glance as BAND4 and BAND5. Play groups all three scan decisions for a single hand. The earlier width study allowed 18 HP.

**Proposed hand test.** With SCAN and all three outputs patched, sweep BAND4 and BAND5 separately while reading the SHIFT tick. Find FALL from SHIFT and test both throws. Reject any touched cap, hidden MIRROR or lost zero.

## Width and reach ledger

The body area first fits at 6 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 6 | column | iSCAN / oCV | 0 / 13.68 |
| 7 | column | iSCAN / oCV | 0 / 13.68 |
| 8 | reach | bSHIFT / kHYST | -4.0346 / 0.1 |
| 9 | reach | bSHIFT / kHYST | -2.2951 / 0.1 |
| 10 | reach | sBAND1 / sBAND2 | -1 / 0.1 |
| 11 | reach | sBAND2 / sBAND3 | -0.0139 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | sBAND1 / neighbour · 0.8 / 0.05 | sBAND1 / neighbour · 0.8 / 0.05 |
| body | sBAND1 / support · 1.45 / 0.05 | sBAND1 / support · 1.45 / 0.05 |
| centre | bSHIFT / label mask · 11.2996 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| drape | iSCAN / sBAND1 · 28.2569 / 0.1 | oTOP / tFALL · 14.5152 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFALL NORM / tFALL FALL · 0.71475 / 0.05 | tFALL NORM / tFALL FALL · 0.71475 / 0.05 |
| legend | tFALL NORM / tFALL · 0.11475 / 0.05 | tFALL NORM / tFALL · 0.11475 / 0.05 |
| motion | sBAND1 / sBAND2 · 5.3 / 0.1 | sBAND1 / sBAND2 · 5.1 / 0.1 |
| pitch | sBAND1 / sBAND2 · 12 / 9.7 | sBAND1 / sBAND2 · 11.8 / 9.7 |
| plug | iSCAN / oCV · 5.533 / 0.1 | iSCAN / oCV · 12.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBAND1 / sBAND2 · 1 / 0.1 | sBAND1 / sBAND2 · 0.8 / 0.1 |
| screw | bSHIFT / M3-1 · 2.8377 / 0.05 | bSHIFT / M3-1 · 9.00236 / 0.05 |
| span | bSHIFT / sBAND5 · 55.0555 / 0 | tFALL / bSHIFT · 47.8 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 46.6 / 12 | jack shoulders · 66.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

Switch names are followed by upper → lower legends, open sense → grounded sense. Confirm this orientation with both throws on a sample.

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P005-A.md). Each drawing retains all 12 fitted front assignments. Check the [population](../../C01/P005-A-bom.md) before treating a control as an extra part.

| ID | Printed name | Function | Fitted instance |
| --- | --- | --- | --- |
| sBAND1 | BAND1 | Set plateau 1 | sBAND1.panel |
| sBAND2 | BAND2 | Set plateau 2 | sBAND2.panel |
| sBAND3 | BAND3 | Set plateau 3 | sBAND3.panel |
| sBAND4 | BAND4 | Set plateau 4 | sBAND4.panel |
| sBAND5 | BAND5 | Set plateau 5 | sBAND5.panel |
| kHYST | HYST | Widen downward threshold separation | kHYST.panel |
| bSHIFT | SHIFT | Move scan voltage before comparison | bSHIFT.panel |
| iSCAN | SCAN | Voltage compared to four thresholds | iSCAN.panel |
| oCV | CV | Addressed plateau | oCV.panel |
| oSTEP | STEP | Pulse on a new occupied band | oSTEP.panel |
| oTOP | TOP | High in highest occupied band | oTOP.panel |
| tFALL | FALL · NORM → MIRROR | Reverse descending lookup | parttFALL |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
