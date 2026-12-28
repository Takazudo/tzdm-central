# Fork Map · P008-B

**Physical hold · Hardware tests NOT RUN**

Choose B to restart another phrase on every arrival at V1. Core can reset silently but has no arrival signal.

## Try this phrase

Patch HOME to a second envelope and LEAP to a short click. Use low PATH for four ordinary steps from V1. Listen for HOME with the fourth HIT. Send RETURN on its own, even while still on V1. Expect another HIT and HOME without LEAP. Compare a silent RESET.

Leave CUT1, CUT3 and CUT4 fixed. Work CUT2 and the glowing V2 together, then cue RETURN from the other hand. The lamp shows the local level even while the return forces V1.

## Compare fronts

Compact saves 7 HP against Play and 3 HP against the earlier 14 HP sketch. The two rightmost ports mark the forced return and its report with a short eye movement. Play moves their sockets to opposite sides.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 11 HP · 55.48 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 18 HP · 91.3 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

RETURN ends the upper request row. HOME ends the staggered lower row. The dial above each fader belongs to the departure.

Check CUT1 and CUT2 together. Their calculated grip gap is 0.715138 mm against a 0.1 mm minimum.

Patch HOME first. Bring the request leads forward of the four lower plugs. Trace the black RETURN lead above and to the left of red HOME. Compact’s closest lower plugs are CV and HIT. At 12.7 mm pitch, Ø10 mm bodies leave 2.7 mm in projection. A Ø4 mm cord would need another 1.3 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

RETURN ends the left stack below RESET. HOME finishes a low output strip beyond the straight row of four stage pairs.

Check CUT1 and CUT2 together. Their calculated grip gap is 1 mm against a 0.1 mm minimum.

Route all requests down the left seam and follow HOME to the opposite corner. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Trace RETURN to HOME with eight plugs fitted and reach across to V1. Reject a mistaken RESET connection, a leap on forced return or duplicate HIT. Test coincident CLK and RETURN inside the proposed 5 µs priority window separately.

Both arrangements use the same 16 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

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
| Requests | PATH | Route request compared with active CUT | Incoming leads |
| Requests | RESET | Priority reset while high | Incoming leads |
| Arrivals | CV | Live destination voltage | Arrival |
| Arrivals | LEAP | Pulse on two-stage advance | Arrival |
| Arrivals | HIT | Pulse per accepted move including forced return | Arrival |
| Requests | RETURN | Jump directly to V1 on rise | Incoming leads |
| Arrivals | HOME | Pulse on arrival at V1 | Arrival |

[Signal diagram and timing](../../C02/P008-B.md) · [Parts for one instrument](../../C02/P008-B-bom.md) · [Individual parts](../../C02/P008-B.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kCUT1 / neighbour · 0.1 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | iCLK / support · 0.45 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / oCV · 16.0 / 13.68 | iCLK / iPATH · 23.0 / 13.68 |
| drape | iRETURN / sV4 · 9.50953 / 0.1 | iPATH / kCUT1 · 7.6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sV3 V3 / iPATH PATH · 2.5588 / 0.05 | sV1 V1 / iRETURN RETURN · 4.0188 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | iRETURN RETURN / iRETURN · 0.279937 / 0.05 |
| motion | sV1 / sV2 · 5.72 / 0.1 | kCUT1 / kCUT2 · 7.0 / 0.1 |
| pitch | sV1 / sV2 · 12.42 / 9.7 | sV1 / sV2 · 19.0 / 9.7 |
| plug | iCLK / iRESET · 2.7 / 0.1 | iPATH / kCUT1 · 7.626862 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCUT1 / kCUT2 · 0.715138 / 0.1 | kCUT1 / kCUT2 · 1.0 / 0.1 |
| screw | kCUT3 / M3-1 · 5.593778 / 0.05 | kCUT4 / M3-1 · 8.009453 / 0.05 |
| span | kCUT1 / sV1 · 43.75 / 0 | kCUT1 / sV1 · 49.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 47.241957 / 12 | jack shoulders · 115.367283 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 7 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 7 | 35.16 | column · iCLK / iRESET · 0.0 / 13.68 | column · oCV / oHIT · 0.0 / 13.68 |
| 8 | 40.3 | column · iCLK / iRESET · 0.0 / 13.68 | column · oCV / oHIT · 0.0 / 13.68 |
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
