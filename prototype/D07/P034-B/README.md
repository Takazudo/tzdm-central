# P034-B · Difference Tone

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Fix BASE, raise DRIVE and shut LEAK. Take RAW to a scope, DIFF to one channel and SUM to another. Set 4 and 4.2 kHz, then open GAP slightly.

Expect a 200 Hz low tone and an 8.2 kHz upper tone to rise together. Compare at the starting point for at least 35 dB dominance in each branch. Listen for low bleed in SUM.

**Red sliders** · LEAK, DRIVE. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read DRIVE for multiplication and LEAK for the deliberately added high pair. Darkness cannot prove that the carriers cancel.

**For the collection** · Prefer B to Core for splitting the two bands. Keep the high output distinct from LEAK, which adds carriers to DIFF.

[Signal flow and 10 front roles](../../C07/P034-B.md) · [Proposed parts](../../C07/P034-B-bom.md) · [Instance list](../../C07/P034-B.csv) · [Electrical limits](../../C07/engineering.md#p034)

## Compare at equal height

Prefer Compact at 8 HP. DIFF lies between RAW and SUM. Reach in from below for the middle return. It saves 4 HP against Play and 2 HP against the 10 HP sketch. Play offers a different reach. Follow the left column down past RAW and DIFF to SUM. Upper product and high carrier spill have separate jobs.

**Try on both** · With all outputs filled, brace GAP while crossing the TRIM click twice. Ride LEAK against DRIVE. Reject moving GAP or tracing SUM to RAW.

### Compact · 8 HP

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

BASE and GAP sit across the top. Take TRIM from below, between LEAK and DRIVE, with RAW and DIFF leads falling away beneath the pitch CVs.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

Take all leads down the left. Find the right carrier by following GAP straight down to TRIM. LEAK starts higher than DRIVE for a separate left-hand entrance.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Paths and finger pairs](study.json) · [Drawing review](../review.md) · [Comparison index](../README.md)

Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. The straight leads miss the control names. Recheck with bent leads and the lower title in view.

## Limiting pairs

Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). Span is room left inside the 105 mm reach. Feature records the generator threshold.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sDRIVE / neighbour · 0.5000 / 0.05 | iB-CV / neighbour · 1.5000 / 0.05 |
| body | oRAW / support · 1.1500 / 0.05 | iB-CV / support · 1.6500 / 0.05 |
| centre | bTRIM / label mask · 10.0394 / 0.05 | bTRIM / label mask · 8.0000 / 0.05 |
| column | iB-CV / oDIFF · 19.0000 / 13.68 | iB-CV / iG-CV · 23.0000 / 13.68 |
| drape | bTRIM / iB-CV · 9.3008 / 0.1 | iB-CV / kBASE · 9.5000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | bTRIM − / bTRIM TRIM · 1.4678 / 0.05 | bTRIM − / bTRIM TRIM · 1.4678 / 0.05 |
| legend | iB-CV B-CV / iB-CV · 0.6044 / 0.05 | iB-CV B-CV / iB-CV · 0.6044 / 0.05 |
| motion | bTRIM / sDRIVE · 5.9237 / 0.1 | kBASE / kGAP · 11.0000 / 0.1 |
| pitch | sDRIVE / sLEAK · 28.3000 / 9.7 | sDRIVE / sLEAK · 24.0000 / 9.7 |
| plug | oDIFF / oRAW · 4.1500 / 0.1 | iB-CV / kBASE · 9.5973 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | bTRIM / sDRIVE · 0.7737 / 0.1 | kBASE / kGAP · 5.0000 / 0.1 |
| screw | kGAP / M3-1 · 3.0033 / 0.05 | kGAP / M3-1 · 5.0246 / 0.05 |
| span | kGAP / bTRIM · 50.0544 / 0 | sLEAK / sDRIVE · 55.3185 / 0 |
| strip | M3 / rail · 2.5050 / 0 | M3 / rail · 2.4950 / 0 |
| support | jack shoulders · 28.5428 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 4 HP the rectangles first fit by total area, ignoring gaps. A pinch between two moving fingers needs 2 × 14.6 mm plus both 5.55 mm seams at equal height. Dropping TRIM slightly relieves the last part of both strokes. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iB-CV / iG-CV fails column. | 0.0000 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iB-CV / iG-CV fails column. | 0.0000 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kBASE / kGAP fails reach. | -2.8884 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bTRIM / sDRIVE fails reach. | -0.8813 / 0.1 |
