# Voltage Landmarks · P005-B

**Proposed front · Physical hold · Hardware tests NOT RUN**

Prefer B for syncopation. Core sounds every settled transition and can add hits between beats.

## Play the difference

Feed 1.5 V to SCAN and pulse CLOCK. Move to 4.5 V between beats. Expect BAND2 until the next rising edge, then BAND5, TOP and one STEP accent. Hold CLOCK high, lower SCAN and slide BAND5. The current level should still move. A falling edge alone must leave the address unchanged.

Set HYST low and centre SHIFT. Ride BAND4 and BAND5 separately while waiting for the next clock. The red cap shows a live level. The sampled band address can remain unchanged.

**Listen for trouble.** A moving input close to the edge can choose either neighbor. Keep SCAN steady for at least 50 µs on each side when comparing addresses.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 12 HP · 60.6 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 16 HP · 80.9 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** The two black inputs sit together below the low bands. Keep the clock near the scanner while trimming the upper two levels from above.

**Play.** Follow the full band row to a separate signed control at right. HYST stays below it. The wider input pitch helps repatch the clock without touching SCAN.

Both leads enter from the bottom left and hang below the playing row. Send the three red leads toward the right so a clock change can be made from the left.

**Selection.** Compact saves 4 HP against Play. Keep the compact input pair and the short diagonal from SHIFT to BAND5. Play offers more plug space for a frequently changed timing source. The earlier width study allowed 18 HP.

**Proposed hand test.** Fit CLOCK beside SCAN and patch STEP. Cross the upper faders with SHIFT at its click. Reject a hidden zero, a touched HYST or a fresh address on a falling edge.

## Width and reach ledger

The body area first fits at 6 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 6 | column | iCLOCK / iSCAN | 0 / 13.68 |
| 7 | column | iCLOCK / iSCAN | 0 / 13.68 |
| 8 | column | iCLOCK / iSCAN | 0 / 13.68 |
| 9 | column | iCLOCK / iSCAN | 0 / 13.68 |
| 10 | reach | sBAND1 / sBAND2 | -1 / 0.1 |
| 11 | reach | sBAND2 / sBAND3 | -0.0139 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | sBAND1 / neighbour · 0.8 / 0.05 | sBAND1 / neighbour · 0.8 / 0.05 |
| body | sBAND1 / support · 1.45 / 0.05 | sBAND1 / support · 1.45 / 0.05 |
| centre | bSHIFT / label mask · 11.2996 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| drape | oCV / sBAND3 · 28.25 / 0.1 | kHYST / oTOP · 22.1361 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sBAND1 / sBAND2 · 5.3 / 0.1 | sBAND1 / sBAND2 · 5.1 / 0.1 |
| pitch | sBAND1 / sBAND2 · 12 / 9.7 | sBAND1 / sBAND2 · 11.8 / 9.7 |
| plug | iCLOCK / iSCAN · 1.65 / 0.1 | iCLOCK / iSCAN · 6.725 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBAND1 / sBAND2 · 1 / 0.1 | sBAND1 / sBAND2 · 0.8 / 0.1 |
| screw | bSHIFT / M3-1 · 5.75211 / 0.05 | iSCAN / M3-2 · 15.5 / 0.05 |
| span | bSHIFT / sBAND5 · 53.716 / 0 | bSHIFT / sBAND5 · 69.2324 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 46.6 / 12 | jack shoulders · 66.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P005-B.md). Each drawing retains all 12 fitted front assignments. Check the [population](../../C01/P005-B-bom.md) before treating a control as an extra part.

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
| iCLOCK | CLOCK | Sample all four band decisions together | iCLOCK.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
