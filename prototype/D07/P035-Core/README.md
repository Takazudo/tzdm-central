# P035-Core · Reversing FM Voice

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Select DC once. Feed a ±5 V, 1 Hz triangle to MOD, raise INDEX and watch FULL beside SIGN. Turn BIAS through the click and open BACK into REV.

SIGN should go high once per reverse interval. Follow FULL through each turn and listen for REV to fall quiet in forward travel. Reject chatter or an abrupt phase step.

**Red sliders** · INDEX, BACK. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read INDEX for the panel contribution to sensitivity and BACK for reverse gain. Look at SIGN for direction, even with BACK dark.

**AC** · DC above, AC below. Verify the open and grounded positions on a sample.

**For the collection** · Keep Core for continuous reversals with a separate gated voice. B is for sustaining a particular modulation value.

[Signal flow and 12 front roles](../../C07/P035-Core.md) · [Proposed parts](../../C07/P035-Core-bom.md) · [Instance list](../../C07/P035-Core.csv) · [Electrical limits](../../C07/engineering.md#p035)

## Compare at equal height

Prefer Compact at 9 HP. Use the gap below the stepped pitch pair to find BIAS. The rightmost red nut follows BACK. It saves 5 HP against Play and 1 HP against the 10 HP sketch. Play offers a different reach. BIAS sits off the right of INDEX. The lowest two sockets are REV and SIGN, in that order.

**Try on both** · Patch MOD, I-CV at 5 V and SIGN. Hold INDEX high, turn BIAS through centre and bring up BACK. Reject brushing AC or changing TUNE.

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
| adjacent | kFREQ / neighbour · 0.4000 / 0.05 | iI-CV / neighbour · 1.5000 / 0.05 |
| body | iPITCH / support · 0.6500 / 0.05 | iI-CV / support · 1.6500 / 0.05 |
| centre | bBIAS / label mask · 11.2996 / 0.05 | bBIAS / label mask · 11.2996 / 0.05 |
| column | iI-CV / oREV · 19.0000 / 13.68 | iI-CV / iMOD · 18.4000 / 13.68 |
| drape | iPITCH / sINDEX · 14.3017 / 0.1 | iPITCH / kFREQ · 10.5000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | tAC DC / tAC AC · 0.7141 / 0.05 | tAC DC / tAC AC · 0.7141 / 0.05 |
| legend | tAC DC / tAC · 0.1461 / 0.05 | tAC DC / tAC · 0.1461 / 0.05 |
| motion | bBIAS / sBACK · 6.3100 / 0.1 | bTUNE / tAC · 7.7076 / 0.1 |
| pitch | sBACK / sINDEX · 31.3200 / 9.7 | sBACK / sINDEX · 38.0000 / 9.7 |
| plug | iI-CV / iMOD · 1.4400 / 0.1 | iI-CV / iMOD · 8.4000 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | bTUNE / kFREQ · 0.6944 / 0.1 | bTUNE / tAC · 1.6076 / 0.1 |
| screw | tAC / M3-1 · 3.3000 / 0.05 | oSIGN / M3-2 · 7.5000 / 0.05 |
| span | sINDEX / bBIAS · 82.4324 / 0 | bBIAS / sBACK · 57.7606 / 0 |
| strip | M3 / rail · 2.4750 / 0 | M3 / rail · 2.5150 / 0 |
| support | jack shoulders · 34.3360 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 4 HP the rectangles first fit by total area, ignoring gaps. Keep the switch throw outside both the TUNE pinch and INDEX travel. A signed grip between moving faders also needs two 14.6 mm gaps when level. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iI-CV / iMOD fails column. | 0.0000 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iI-CV / iMOD fails column. | 0.0000 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iI-CV / iMOD fails column. | 0.0000 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iI-CV / iMOD fails column. | 0.0000 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -0.9584 / 0.1 |
