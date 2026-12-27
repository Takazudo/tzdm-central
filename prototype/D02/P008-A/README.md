# Fork Map · P008-A

**Physical hold · Hardware tests NOT RUN**

Keep A for melodies that can escape their own loop. A single V2 edit can retune a note and change its successor.

## Try this phrase

Select CV on SELF with BIAS at its centre click. Each departure compares the selected internal voltage V1–4 plus BIAS with its own CUT. Set V1 below CUT1 to arrive at V2. Set CUT2 to 2.5 V and V2 to 2 V, then advance to V3. Repeat from reset with V2 at 3 V to hear V4 with LEAP. Select EXT with PATH low and verify that BIAS no longer decides the exit.

Move V2 with one finger and turn BIAS positive with the other. Check CUT2 immediately above V2. Its red slider lamp tracks the note, so use LEAP to hear the decision and the signed centre mark to find nominal zero.

## Compare fronts

Compact saves 7 HP against Play and 2 HP against the earlier 16 HP sketch. A distinct side control preserves signed steering while the main bank stays aligned. Play buys a level dial row and isolates the input cords.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 14 HP · 70.8 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 21 HP · 106.3 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

A right-hand column reserves SELF and the only signed dial. The staggered four CUTs still face their own four levels.

Check CUT1 and CUT2 together. Their calculated grip gap is 0.715138 mm against a 0.1 mm minimum.

The extra side width lets all six sockets share one bottom row with the three inputs first. The Compact sockets share a single tier. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The thresholds share a horizontal line, leaving the source selector and bias adjustment beside the last stage.

Check CUT1 and CUT2 together. Their calculated grip gap is 1 mm against a 0.1 mm minimum.

Bring PATH down the left stack and route LEAP beneath the BIAS side. Keep the adjustment clear of returning loops. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

With all leads hanging, reach to the right-hand click while riding V2. Reject if V4 follows the pinch, either sign disappears or SELF moves. Measure the residual bias at the detent before judging marginal forks.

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
| Decision and result | CLK | Judge the present route | Incoming leads |
| Decision and result | PATH | Route request compared with active CUT | Incoming leads |
| Decision and result | RESET | Priority reset while high | Incoming leads |
| Decision and result | CV | Live destination voltage | Arrival |
| Decision and result | LEAP | Pulse on two-stage advance | Arrival |
| Decision and result | HIT | Pulse per accepted clocked move | Arrival |
| Branch source | SELF · EXT / CV | Compare PATH / pre-edge CV plus signed bias | Branch source |
| Branch source | BIAS | Add signed voltage in SELF only, centre tick at nominal zero | Branch source |

[Signal diagram and timing](../../C02/P008-A.md) · [Parts for one instrument](../../C02/P008-A-bom.md) · [Individual parts](../../C02/P008-A.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bBIAS / neighbour · 0.1 / 0.05 | bBIAS / neighbour · 0.1 / 0.05 |
| body | kCUT1 / kCUT2 · 0.72 / 0.1 | iCLK / support · 0.55 / 0.05 |
| centre | bBIAS / label mask · 11.299587 / 0.05 | bBIAS / label mask · 11.299587 / 0.05 |
| column | — | iCLK / iPATH · 23.0 / 13.68 |
| drape | bBIAS / oLEAP · 20.052214 / 0.1 | iPATH / kCUT1 · 7.6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSELF EXT / tSELF SELF · 0.7285 / 0.05 | tSELF EXT / tSELF SELF · 0.7285 / 0.05 |
| legend | tSELF EXT / tSELF · 0.1725 / 0.05 | tSELF EXT / tSELF · 0.1725 / 0.05 |
| motion | sV1 / sV2 · 5.72 / 0.1 | bBIAS / sV4 · 6.85 / 0.1 |
| pitch | sV1 / sV2 · 12.42 / 9.7 | sV1 / sV2 · 19.0 / 9.7 |
| plug | iCLK / iRESET · 1.5 / 0.1 | iPATH / kCUT1 · 7.626862 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCUT1 / kCUT2 · 0.715138 / 0.1 | kCUT1 / kCUT2 · 1.0 / 0.1 |
| screw | iCLK / M3-2 · 9.5 / 0.05 | kCUT4 / M3-1 · 13.37377 / 0.05 |
| span | kCUT1 / sV1 · 43.75 / 0 | bBIAS / sV2 · 43.41102 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 57.5 / 12 | jack shoulders · 125.863458 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 7 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 7 | 35.16 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT2 / kCUT3 · -11.7156 / 0.1 |
| 8 | 40.3 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT1 / kCUT2 · -10.7968 / 0.1 |
| 9 | 45.32 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT1 / kCUT2 · -9.8996 / 0.1 |
| 10 | 50.5 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT1 / kCUT2 · -8.9737 / 0.1 |
| 11 | 55.48 | column · iCLK / iRESET · 0.0 / 13.68 | reach · kCUT1 / kCUT2 · -8.0836 / 0.1 |
| 12 | 60.6 | reach · bBIAS / sV4 · -1.37 / 0.1 | reach · kCUT1 / kCUT2 · -7.1684 / 0.1 |
| 13 | 65.64 | adjacent · bBIAS / neighbour · -0.5632 / 0.05 | reach · kCUT3 / kCUT4 · -6.2676 / 0.1 |
| 14 | 70.8 | — | reach · kCUT2 / kCUT3 · -5.3453 / 0.1 |
| 15 | 75.8 | — | reach · kCUT2 / kCUT3 · -4.4516 / 0.1 |
| 16 | 80.9 | — | reach · kCUT1 / kCUT2 · -3.54 / 0.1 |
| 17 | 85.96 | — | reach · kCUT2 / kCUT3 · -2.6356 / 0.1 |
| 18 | 91.3 | — | reach · kCUT1 / kCUT2 · -1.6811 / 0.1 |
| 19 | 96.12 | — | reach · kCUT1 / kCUT2 · -0.8196 / 0.1 |
| 20 | 101.3 | — | adjacent · bBIAS / neighbour · -0.328 / 0.05 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
