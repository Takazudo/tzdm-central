# Grid Intervals · P010-Core

**Physical hold · Hardware tests NOT RUN**

Lead with Core for a riff that changes key without changing contour. A adds a way to move both axes from one pulse.

## Try this phrase

Drive XCLK fast and YCLK slowly. With RANGE full set ROW1–3 to 0, 2, 4 V and COL1–3 to 1, 3, 5 V. Take SUM to pitch and HOME to a drum. Traverse each row in turn. Expect 0.5, 1.5, 2.5 V in the first row and the same shape one and two volts higher in the next two. Only an arrival at the first cell should strike the drum.

Set RANGE once. Ride ROW2 against COL2 and glance at the two red lamps. They meter their individual offsets. Check XCV for melody and YCV for transposition before listening to the half-sum.

## Compare fronts

Compact saves 4 HP against Play and 4 HP against the earlier 18 HP sketch. The vertical step distinguishes the two adjacent middle tracks. Play trades that cue for a physical gap and explicit axis pairs.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 14 HP · 70.8 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 18 HP · 91.3 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

The melody bank begins 11 mm lower than the row bank. The two outside clocks face the corresponding voltage outputs a little farther out.

Check COL1 and COL2 together. Their calculated grip gap is 0.2 mm against a 0.1 mm minimum.

Connect both outside axis voltages first. Bring the clocks and RESET forward of the four output plugs and keep RESET central. Compact’s closest lower plugs are HOME and SUM. At 16 mm pitch, Ø10 mm bodies leave 6 mm in projection. That spacing alone cannot establish a cable route. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

RANGE occupies the clear strip between level banks. YCLK and YCV pair on the left, XCLK and XCV on the right.

Check RANGE and COL1 together. Their calculated grip gap is 0.7 mm against a 0.1 mm minimum.

Bring the two axis pairs forward of the centre row, then out toward their respective sides. Keep the combined trio central. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Find COL1 from ROW3 with both clocks running. Move only COL1. Reject any shift of YCV, a touched ROW3 or an extra HOME during simultaneous wrapping.

Both arrangements use the same 14 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Shared ceiling | RANGE | Set ceiling for both banks | Shared ceiling |
| Y transposition | ROW1 | Set Y offset 1 | Y transposition |
| Y transposition | ROW2 | Set Y offset 2 | Y transposition |
| Y transposition | ROW3 | Set Y offset 3 | Y transposition |
| X melody | COL1 | Set X melody 1 | X melody |
| X melody | COL2 | Set X melody 2 | X melody |
| X melody | COL3 | Set X melody 3 | X melody |
| Clock axes | XCLK | Advance column | X pair |
| Clock axes | YCLK | Advance row | Y pair |
| Clock axes | RESET | Priority reset while high | Combined movement |
| Grid readout | XCV | Selected column | X pair |
| Grid readout | YCV | Selected row | Y pair |
| Grid readout | SUM | Half of XCV plus YCV | Combined movement |
| Grid readout | HOME | Pulse on arrival at row 1 and column 1 together | Combined movement |

[Signal diagram and timing](../../C02/P010-Core.md) · [Parts for one instrument](../../C02/P010-Core-bom.md) · [Individual parts](../../C02/P010-Core.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sCOL3 / neighbour · 0.2 / 0.05 | sCOL3 / neighbour · 0.95 / 0.05 |
| body | sCOL3 / support · 0.85 / 0.05 | sCOL3 / support · 1.6 / 0.05 |
| column | iRESET / oHOME · 17.0 / 13.68 | iRESET / iYCLK · 19.0 / 13.68 |
| drape | iXCLK / sCOL2 · 10.485341 / 0.1 | iYCLK / sROW1 · 18.255873 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sROW3 ROW3 / sROW2 ROW2 · 3.1492 / 0.05 | sROW3 ROW3 / sROW2 ROW2 · 3.9492 / 0.05 |
| legend | oXCV XCV / oXCV · 0.6044 / 0.05 | oXCV XCV / oXCV · 0.6044 / 0.05 |
| motion | sCOL1 / sCOL2 · 4.5 / 0.1 | sCOL1 / sCOL2 · 5.3 / 0.1 |
| pitch | sCOL1 / sCOL2 · 11.2 / 9.7 | sCOL1 / sCOL2 · 12.0 / 9.7 |
| plug | iRESET / iXCLK · 6.0 / 0.1 | iXCLK / oXCV · 9.0 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sCOL1 / sCOL2 · 0.2 / 0.1 | kRANGE / sCOL1 · 0.7 / 0.1 |
| screw | oYCV / M3-2 · 7.555681 / 0.05 | iRESET / M3-2 · 9.667179 / 0.05 |
| span | sROW2 / sCOL2 · 49.400989 / 0 | sROW2 / sCOL2 · 42.633262 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 48.0 / 12 | jack shoulders · 77.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 7 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 7 | 35.16 | column · iRESET / iXCLK · 0.0 / 13.68 | column · iXCLK / oXCV · 0.0 / 13.68 |
| 8 | 40.3 | column · iRESET / iXCLK · 0.0 / 13.68 | column · iXCLK / oXCV · 0.0 / 13.68 |
| 9 | 45.32 | reach · sCOL1 / sCOL2 · -3.8307 / 0.1 | column · iXCLK / oXCV · 0.0 / 13.68 |
| 10 | 50.5 | reach · sCOL1 / sCOL2 · -3.0113 / 0.1 | reach · kRANGE / sCOL1 · -6.0926 / 0.1 |
| 11 | 55.48 | reach · sCOL1 / sCOL2 · -2.2235 / 0.1 | reach · kRANGE / sCOL1 · -5.2635 / 0.1 |
| 12 | 60.6 | reach · sCOL1 / sCOL2 · -1.4136 / 0.1 | reach · kRANGE / sCOL1 · -4.4111 / 0.1 |
| 13 | 65.64 | reach · sCOL1 / sCOL2 · -0.6163 / 0.1 | reach · kRANGE / sCOL1 · -3.572 / 0.1 |
| 14 | 70.8 | — | reach · kRANGE / sCOL1 · -2.7129 / 0.1 |
| 15 | 75.8 | — | reach · kRANGE / sCOL1 · -1.8805 / 0.1 |
| 16 | 80.9 | — | reach · kRANGE / sCOL1 · -1.0314 / 0.1 |
| 17 | 85.96 | — | reach · kRANGE / sCOL1 · -0.189 / 0.1 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
