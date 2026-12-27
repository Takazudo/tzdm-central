# Grid Intervals · P010-A

**Physical hold · Hardware tests NOT RUN**

Keep A to give a drummer a dedicated diagonal accent. Two ordinary clocks can move both axes on Core but cannot identify who requested that move.

## Try this phrase

Set full RANGE with rows 0, 2, 4 V and columns 1, 3, 5 V. From reset, pulse DIAG twice for 2.5 then 4.5 V at SUM. Send DIAG with both clocks in the same 5 µs window. Expect one return to 0.5 V with HOME and MOVE. Repeat with only XCLK and YCLK for silence at MOVE.

Hold ROW3 as a landmark and reach for COL1. Follow each lamp as an offset meter. Use MOVE for the diagonal accent and check the two axis outputs after a wrap.

## Compare fronts

Compact saves 4 HP against Play and 4 HP against the earlier 18 HP sketch. Separate request and report tiers retain the distinction at nine cables. Play keeps an entire socket pair under each axis.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 14 HP · 70.8 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 18 HP · 91.3 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

DIAG joins the timing tier next to RESET. MOVE centres the five outputs below the lowered melody bank.

Check COL1 and COL2 together. Their calculated grip gap is 0.2 mm against a 0.1 mm minimum.

Start at MOVE and patch the other four outputs. Bring all four incoming leads forward of the five plugs, keeping DIAG identifiable beside RESET. Compact’s closest lower plugs are HOME and MOVE. At 12 mm pitch, Ø10 mm bodies leave 2 mm in projection. A Ø4 mm cord would need another 2 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The axis pairs stand above a common row with DIAG left of SUM and MOVE to its right. RANGE divides the banks.

Check RANGE and COL1 together. Their calculated grip gap is 0.7 mm against a 0.1 mm minimum.

Patch the five lower sockets first. Bring each upper axis pair forward of the lower plugs and out to its side. Keep the diagonal loop below SUM. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Patch all nine ports. Trace DIAG to MOVE, then nudge COL1 alone near the wrap. Reject a disturbed ROW3, two advances or a MOVE pulse on coincident ordinary clocks.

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
| Clock axes | XCLK | Advance column | X pair |
| Clock axes | YCLK | Advance row | Y pair |
| Clock axes | RESET | Priority reset while high | Combined movement |
| Grid readout | XCV | Selected column | X pair |
| Grid readout | YCV | Selected row | Y pair |
| Grid readout | SUM | Half of XCV plus YCV | Combined movement |
| Grid readout | HOME | Pulse on arrival at row 1 and column 1 together | Combined movement |
| Clock axes | DIAG | Advance both axes once | Combined movement |
| Grid readout | MOVE | Pulse once on accepted DIAG | Combined movement |

[Signal diagram and timing](../../C02/P010-A.md) · [Parts for one instrument](../../C02/P010-A-bom.md) · [Individual parts](../../C02/P010-A.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sCOL3 / neighbour · 0.2 / 0.05 | sCOL3 / neighbour · 0.95 / 0.05 |
| body | sCOL3 / support · 0.85 / 0.05 | sCOL3 / support · 1.6 / 0.05 |
| column | iDIAG / oMOVE · 17.0 / 13.68 | iDIAG / oYCV · 19.0 / 13.68 |
| drape | iXCLK / sCOL2 · 10.272802 / 0.1 | iYCLK / sROW1 · 18.255873 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sROW3 ROW3 / sROW2 ROW2 · 3.1492 / 0.05 | sROW3 ROW3 / sROW2 ROW2 · 3.9492 / 0.05 |
| legend | oMOVE MOVE / oMOVE · 0.6044 / 0.05 | oMOVE MOVE / oMOVE · 0.6044 / 0.05 |
| motion | sCOL1 / sCOL2 · 4.5 / 0.1 | sCOL1 / sCOL2 · 5.3 / 0.1 |
| pitch | sCOL1 / sCOL2 · 11.2 / 9.7 | sCOL1 / sCOL2 · 12.0 / 9.7 |
| plug | iDIAG / iRESET · 2.0 / 0.1 | iDIAG / iRESET · 3.325 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sCOL1 / sCOL2 · 0.2 / 0.1 | kRANGE / sCOL1 · 0.7 / 0.1 |
| screw | oYCV / M3-2 · 7.555681 / 0.05 | iRESET / M3-2 · 10.947803 / 0.05 |
| span | sROW2 / sCOL2 · 49.400989 / 0 | iDIAG / sCOL1 · 24.524922 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 48.0 / 12 | jack shoulders · 77.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 8 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 8 | 40.3 | column · iDIAG / iRESET · 0.0 / 13.68 | column · iDIAG / iRESET · 0.0 / 13.68 |
| 9 | 45.32 | column · iDIAG / iRESET · 0.0 / 13.68 | column · iDIAG / iRESET · 0.0 / 13.68 |
| 10 | 50.5 | column · iDIAG / iRESET · 0.0 / 13.68 | column · iDIAG / iRESET · 0.0 / 13.68 |
| 11 | 55.48 | column · iDIAG / iRESET · 0.0 / 13.68 | column · iDIAG / iRESET · 0.0 / 13.68 |
| 12 | 60.6 | reach · sCOL1 / sCOL2 · -1.4136 / 0.1 | column · iDIAG / iRESET · 0.0 / 13.68 |
| 13 | 65.64 | reach · sCOL1 / sCOL2 · -0.6163 / 0.1 | reach · kRANGE / sCOL1 · -3.572 / 0.1 |
| 14 | 70.8 | — | reach · kRANGE / sCOL1 · -2.7129 / 0.1 |
| 15 | 75.8 | — | reach · kRANGE / sCOL1 · -1.8805 / 0.1 |
| 16 | 80.9 | — | reach · kRANGE / sCOL1 · -1.0314 / 0.1 |
| 17 | 85.96 | — | reach · kRANGE / sCOL1 · -0.189 / 0.1 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
