# Grid Intervals · P010-B

**Physical hold · Hardware tests NOT RUN**

Choose B for a repeating accent mask. Unlike A’s short diagonal cue, HIGH can sustain a sound until another move.

## Try this phrase

Use full RANGE, rows 0, 2, 4 V and columns 1, 3, 5 V. Set LIMIT to 3 V. Clock onto row two, column three for 3.5 V at SUM. Raise LIMIT to 4 V while HIGH holds the voice. The next X step wraps to 1.5 V and closes it.

Set RANGE first. Ride ROW2 against LIMIT and watch the local lamp while monitoring HIGH. RANGE changes both banks and leaves the absolute comparison setting alone.

## Compare fronts

Compact saves 4 HP against Play and 4 HP against the earlier 18 HP sketch. Separate top dials keep the threshold hand away from HIGH. Play gives a broader tactile break between the two banks.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 14 HP · 70.8 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 18 HP · 91.3 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

RANGE and LIMIT sit above the staggered banks. HIGH sits in the middle of the lower row between HOME and SUM.

Check COL1 and COL2 together. Their calculated grip gap is 0.2 mm against a 0.1 mm minimum.

Fit HIGH first. Take RESET down to its left and XCLK near XCV, with all three upper leads forward of the lower plugs. Compact’s closest lower plugs are HIGH and SUM. At 12 mm pitch, Ø10 mm bodies leave 2 mm in projection. A Ø4 mm cord would need another 2 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

RANGE and LIMIT form a vertical divider, with LIMIT nearer the HIGH lead. Each axis has a separate socket pair.

Check RANGE and COL1 together. Their calculated grip gap is 0.7 mm against a 0.1 mm minimum.

Fan the four combined connections down below the two dial grips. Bring the axis pairs forward of those plugs and outward. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Patch HIGH and SUM, drive the axes at different rates and find COL1 from ROW3. Reject a moved neighbour or a gate transition caused by a threshold sweep alone. Repeat clear of equality to separate comparator error from a false update.

Both arrangements use the same 16 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Shared ceiling | RANGE | Set ceiling for both banks | Shared ceiling |
| Y transposition | ROW1 | Set Y offset 1 | Y transposition |
| Y transposition | ROW2 | Set Y offset 2 | Y transposition |
| Y transposition | ROW3 | Set Y offset 3 | Y transposition |
| X melody | COL1 | Set X melody 1 | X melody |
| X melody | COL2 | Set X melody 2 | X melody |
| X melody | COL3 | Set X melody 3 | X melody |
| X axis | XCLK | Advance column | X pair |
| Y axis | YCLK | Advance row | Y pair |
| Origin | RESET | Priority reset while high | Combined movement |
| Grid readout | XCV | Selected column | X pair |
| Grid readout | YCV | Selected row | Y pair |
| Grid readout | SUM | Half of XCV plus YCV | Combined movement |
| Grid readout | HOME | Pulse on arrival at row 1 and column 1 together | Combined movement |
| Gate threshold | LIMIT | Sample SUM against this threshold on moves | Gate threshold |
| Grid readout | HIGH | SUM above LIMIT at last move | Combined movement |

[Signal diagram and timing](../../C02/P010-B.md) · [Parts for one instrument](../../C02/P010-B-bom.md) · [Individual parts](../../C02/P010-B.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sCOL3 / neighbour · 0.2 / 0.05 | sCOL3 / neighbour · 0.95 / 0.05 |
| body | sCOL3 / support · 0.85 / 0.05 | sCOL3 / support · 1.6 / 0.05 |
| column | iRESET / oHIGH · 17.0 / 13.68 | iRESET / iYCLK · 19.0 / 13.68 |
| drape | iXCLK / sCOL2 · 10.272802 / 0.1 | iYCLK / sROW1 · 18.255873 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sROW3 ROW3 / sROW2 ROW2 · 3.1492 / 0.05 | sROW3 ROW3 / sROW2 ROW2 · 3.9492 / 0.05 |
| legend | oXCV XCV / oXCV · 0.6044 / 0.05 | oXCV XCV / oXCV · 0.6044 / 0.05 |
| motion | sCOL1 / sCOL2 · 4.5 / 0.1 | sCOL1 / sCOL2 · 5.3 / 0.1 |
| pitch | sCOL1 / sCOL2 · 11.2 / 9.7 | sCOL1 / sCOL2 · 12.0 / 9.7 |
| plug | iRESET / iYCLK · 2.0 / 0.1 | iXCLK / oXCV · 9.0 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sCOL1 / sCOL2 · 0.2 / 0.1 | kRANGE / sCOL1 · 0.7 / 0.1 |
| screw | kLIMIT / M3-1 · 3.277213 / 0.05 | iRESET / M3-2 · 9.667179 / 0.05 |
| span | kLIMIT / sROW2 · 44.302615 / 0 | sROW2 / sCOL2 · 42.633262 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 48.0 / 12 | jack shoulders · 77.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 8 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 8 | 40.3 | column · iRESET / iYCLK · 0.0 / 13.68 | column · iRESET / oSUM · 0.0 / 13.68 |
| 9 | 45.32 | column · iRESET / iYCLK · 0.0 / 13.68 | column · iXCLK / oXCV · 0.0 / 13.68 |
| 10 | 50.5 | column · iRESET / iYCLK · 0.0 / 13.68 | reach · kRANGE / sCOL1 · -6.0926 / 0.1 |
| 11 | 55.48 | column · iRESET / iYCLK · 0.0 / 13.68 | reach · kRANGE / sCOL1 · -5.2635 / 0.1 |
| 12 | 60.6 | reach · sCOL1 / sCOL2 · -1.4136 / 0.1 | reach · kRANGE / sCOL1 · -4.4111 / 0.1 |
| 13 | 65.64 | reach · sCOL1 / sCOL2 · -0.6163 / 0.1 | reach · kRANGE / sCOL1 · -3.572 / 0.1 |
| 14 | 70.8 | — | reach · kRANGE / sCOL1 · -2.7129 / 0.1 |
| 15 | 75.8 | — | reach · kRANGE / sCOL1 · -1.8805 / 0.1 |
| 16 | 80.9 | — | reach · kRANGE / sCOL1 · -1.0314 / 0.1 |
| 17 | 85.96 | — | reach · kRANGE / sCOL1 · -0.189 / 0.1 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
