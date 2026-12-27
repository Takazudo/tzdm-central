# P035-B · Reversing FM Voice

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Set DC and full INDEX. With MOD at −4 V, wait for SIGN high and raise FREEZE to 5 V for one second. Move MOD to +4 V, turn FREQ slightly and release FREEZE.

The triangle should keep running backwards with adjustable pitch until release. Look for a clean return to forward travel. A warm hold can drift across the boundary.

**Red sliders** · INDEX, BACK. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read INDEX for the panel contribution to sensitivity and BACK for reverse gain. Look at SIGN for direction, even with BACK dark.

**AC** · DC above, AC below. Verify the open and grounded positions on a sample.

**For the collection** · Choose B to sustain a reverse interval while changing pitch. Core suffices for moving sweeps. Keep long holds conditional on measured droop.

[Signal flow and 13 front roles](../../C07/P035-B.md) · [Proposed parts](../../C07/P035-B-bom.md) · [Instance list](../../C07/P035-B.csv) · [Electrical limits](../../C07/engineering.md#p035)

## Compare at equal height

Prefer Compact at 9 HP. FREEZE ends the input row below BACK. Take REV from the red socket just inside it. It saves 5 HP against Play and 5 HP against the 14 HP sketch. Play offers a different reach. Find FREEZE as the fourth socket down, the last input before FULL. The coupling lever stays high on the other side.

**Try on both** · Patch MOD, I-CV at 5 V, SIGN and FREEZE. Hold INDEX up and sweep BIAS through its click without touching AC. Trace the gate lead while turning BACK.

### Compact · 9 HP

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

Choose coupling at the top right. Come down from tuning to BIAS between INDEX and BACK. Take MOD and I-CV down past the middle SIGN lead with REV at the right.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

All cables hang left. The upper row separates AC from the lower BIAS grip. Start with INDEX, pivot right to BIAS and drop the other hand onto BACK.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Paths and finger pairs](study.json) · [Drawing review](../review.md) · [Comparison index](../README.md)

Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. The straight leads miss the control names. Recheck with bent leads and the lower title in view.

## Limiting pairs

Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). Span is room left inside the 105 mm reach. Feature records the generator threshold.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kFREQ / neighbour · 0.4000 / 0.05 | iFREEZE / neighbour · 1.5000 / 0.05 |
| body | iFREEZE / support · 0.6500 / 0.05 | iFREEZE / iI-CV · 1.6530 / 0.1 |
| centre | bBIAS / label mask · 11.2996 / 0.05 | bBIAS / label mask · 11.2996 / 0.05 |
| column | iFREEZE / oREV · 19.0000 / 13.68 | iFREEZE / iI-CV · 15.3330 / 13.68 |
| drape | iFREEZE / sBACK · 14.3017 / 0.1 | iPITCH / kFREQ · 10.5000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | tAC DC / tAC AC · 0.7141 / 0.05 | tAC DC / tAC AC · 0.7141 / 0.05 |
| legend | tAC DC / tAC · 0.1461 / 0.05 | tAC DC / tAC · 0.1461 / 0.05 |
| motion | bBIAS / sBACK · 6.3100 / 0.1 | bTUNE / tAC · 7.7076 / 0.1 |
| pitch | sBACK / sINDEX · 31.3200 / 9.7 | sBACK / sINDEX · 38.0000 / 9.7 |
| plug | iFREEZE / iI-CV · 1.4400 / 0.1 | iFREEZE / iI-CV · 5.3330 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | bTUNE / kFREQ · 0.6944 / 0.1 | bTUNE / tAC · 1.6076 / 0.1 |
| screw | tAC / M3-1 · 3.3000 / 0.05 | oSIGN / M3-2 · 7.5000 / 0.05 |
| span | sINDEX / bBIAS · 82.4324 / 0 | bBIAS / sBACK · 57.7606 / 0 |
| strip | M3 / rail · 2.4750 / 0 | M3 / rail · 2.5150 / 0 |
| support | jack shoulders · 34.3360 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 5 HP the rectangles first fit by total area, ignoring gaps. Keep the switch throw outside both the TUNE pinch and INDEX travel. A signed grip between moving faders also needs two 14.6 mm gaps when level. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iFREEZE / iI-CV fails column. | 0.0000 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iFREEZE / iI-CV fails column. | 0.0000 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iFREEZE / iI-CV fails column. | 0.0000 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -0.9584 / 0.1 |
