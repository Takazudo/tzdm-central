# Fork Map · P008-Core

**Physical hold · Hardware tests NOT RUN**

Start here when the route should respond to a separate modulation line. A makes the tuned notes themselves part of the decision.

## Try this phrase

Set CUT1–4 to 2.5 V and tune four recognisably different levels. Patch CV to pitch, HIT to an envelope and LEAP to a second percussion voice. From RESET at V1, present PATH values 1, 4, 4, 1 V on successive clocks. Expect V2, V4, V2, V3 with two middle percussion hits.

Hold PATH just below CUT2 and move V2 under the sounding note. Turn CUT2 below PATH before the edge to skip V3. The red lamps show live levels, so follow the output to identify the active stage.

## Compare fronts

Compact saves 7 HP against Play and 3 HP against the earlier 14 HP sketch. Vertical ownership survives the 14 mm dial stagger. Use the straight Play row to test whether the alternating heights slow a four-stage edit.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 11 HP · 55.48 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 18 HP · 91.3 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

Higher odd dials and lower even dials leave room for a pinch. Every CUT remains directly above the V it leaves.

Check CUT1 and CUT2 together. Their calculated grip gap is 0.715138 mm against a 0.1 mm minimum.

Take the three output leads down first. Let CLK hang left and bring RESET and PATH forward of the output plugs. Compact’s closest lower plugs are CV and HIT. At 12.7 mm pitch, Ø10 mm bodies leave 2.7 mm in projection. A Ø4 mm cord would need another 1.3 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

All four thresholds line up at one height on 19 mm centres. The vertical input stack takes PATH first.

Check CUT1 and CUT2 together. Their calculated grip gap is 1 mm against a 0.1 mm minimum.

Route the PATH lead down the seam and collect HIT and LEAP below the bank. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Reach down the second column while turning its dial. Reject any disturbance of CUT1 or CUT3 or a double HIT. Settle PATH and CUT2 at least 0.5 ms either side of CLK and repeat away from comparator ambiguity.

Both arrangements use the same 14 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Departure 1 | CUT1 | Decision threshold while departing stage 1 | Departure 1 |
| Departure 2 | CUT2 | Decision threshold while departing stage 2 | Departure 2 |
| Departure 3 | CUT3 | Decision threshold while departing stage 3 | Departure 3 |
| Departure 4 | CUT4 | Decision threshold while departing stage 4 | Departure 4 |
| Departure 1 | V1 | Level for stage 1 | Departure 1 |
| Departure 2 | V2 | Level for stage 2 | Departure 2 |
| Departure 3 | V3 | Level for stage 3 | Departure 3 |
| Departure 4 | V4 | Level for stage 4 | Departure 4 |
| Requests | CLK | Judge the present route | Incoming leads |
| Branch source | PATH | Route request compared with active CUT | Incoming leads |
| Requests | RESET | Priority reset while high | Incoming leads |
| Arrivals | CV | Live destination voltage | Arrival |
| Arrivals | LEAP | Pulse on two-stage advance | Arrival |
| Arrivals | HIT | Pulse per accepted clocked move | Arrival |

[Signal diagram and timing](../../C02/P008-Core.md) · [Parts for one instrument](../../C02/P008-Core-bom.md) · [Individual parts](../../C02/P008-Core.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kCUT1 / neighbour · 0.1 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | iCLK / support · 0.45 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / oCV · 16.0 / 13.68 | iCLK / iPATH · 23.0 / 13.68 |
| drape | iPATH / sV3 · 9.560484 / 0.1 | iPATH / kCUT1 · 7.6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sV3 V3 / iPATH PATH · 2.5588 / 0.05 | kCUT1 CUT1 / iCLK CLK · 6.812 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sV1 / sV2 · 5.72 / 0.1 | kCUT1 / kCUT2 · 7.0 / 0.1 |
| pitch | sV1 / sV2 · 12.42 / 9.7 | sV1 / sV2 · 19.0 / 9.7 |
| plug | iCLK / iRESET · 2.7 / 0.1 | iPATH / kCUT1 · 7.626862 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCUT1 / kCUT2 · 0.715138 / 0.1 | kCUT1 / kCUT2 · 1.0 / 0.1 |
| screw | kCUT3 / M3-1 · 5.593778 / 0.05 | kCUT4 / M3-1 · 8.009453 / 0.05 |
| span | kCUT1 / sV1 · 43.75 / 0 | kCUT1 / sV1 · 49.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 35.553657 / 12 | jack shoulders · 115.367283 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 6 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 6 | 30.0 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT1 / kCUT2 · -11.7569 / 0.1 |
| 7 | 35.16 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT3 / kCUT4 · -10.6831 / 0.1 |
| 8 | 40.3 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT2 / kCUT3 · -9.6134 / 0.1 |
| 9 | 45.32 | adjacent · kCUT1 / neighbour · -1.5665 / 0.05 | reach · kCUT1 / kCUT2 · -8.5687 / 0.1 |
| 10 | 50.5 | adjacent · kCUT1 / neighbour · -0.7168 / 0.05 | reach · kCUT1 / kCUT2 · -7.4907 / 0.1 |
| 11 | 55.48 | — | reach · kCUT3 / kCUT4 · -6.4544 / 0.1 |
| 12 | 60.6 | — | reach · kCUT2 / kCUT3 · -5.3889 / 0.1 |
| 13 | 65.64 | — | reach · kCUT1 / kCUT2 · -4.34 / 0.1 |
| 14 | 70.8 | — | reach · kCUT1 / kCUT2 · -3.2662 / 0.1 |
| 15 | 75.8 | — | reach · kCUT3 / kCUT4 · -2.2257 / 0.1 |
| 16 | 80.9 | — | reach · kCUT1 / kCUT2 · -1.1643 / 0.1 |
| 17 | 85.96 | — | reach · kCUT1 / kCUT2 · -0.1113 / 0.1 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
