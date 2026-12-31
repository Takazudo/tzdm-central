# P209-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I swell into a future strike without moving the dry attack when I disarm? Raise ARM before a knock on IN. WAIT 200 ms, TAIL .4. Lift RISE at OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Bring RISE toward the TAIL grip while leaving WAIT fixed. Trace the cable path first. Try RISE with WAIT, RISE with TAIL, RISE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kTAIL / sRISE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up RISE beside the cable column. Pinch WAIT then TAIL on the right and descend to MIX. Play changes the grip sequence. Straddle RISE with WAIT and TAIL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject an advanced dry edge on disarm or a pre-echo that starts before the prefix was recorded.

[Image assessment](../review.md#p209-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up RISE beside the cable column. Pinch WAIT then TAIL on the right and descend to MIX.

Try RISE with WAIT, RISE with TAIL, RISE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kTAIL / sRISE · 0.25 / 0.1.

Patch top to bottom at left. IN → ARM → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle RISE with WAIT and TAIL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try RISE with WAIT, RISE with TAIL, RISE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sRISE · 1.45 / 0.1.

Patch left to right below the hands. IN → ARM → OUT. Drop leads vertically. Vertical leads cover 24.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P209-Core.md) · [All 175 fitted instances](../../C42/P209-Core.csv) · [BOM](../../C42/P209-Core-bom.md)

Parsed circuit digest `5f98c32a3159abe03d8abcbd719ae4fb5d0a8b7fae9c79961d661354fba1ad39`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iARM | tipARM | ARM | Arm next strike | 5.45, 64.0 | 25.25, 108 |
| kWAIT | partkWAIT | WAIT | Set lookahead | 31, 32 | 9.3, 21 |
| sRISE | partsRISE | RISE | Stretch reverse rise | 16.25, 62 | 25.25, 67 |
| kTAIL | partkTAIL | TAIL | Echo gain | 31, 68 | 41.2, 34 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kMIX / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iARM / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iARM / iIN · 45.0 / 13.68 | — |
| drape | iARM / sRISE · 3.3 / 0.1 | iARM / sRISE · 18.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sRISE RISE / kTAIL TAIL · 8.9864 / 0.05 | sRISE RISE / kMIX MIX · 10.6748 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTAIL / sRISE · 5.4 / 0.1 | kMIX / sRISE · 6.6 / 0.1 |
| plug | iARM / sRISE · 2.45 / 0.1 | iARM / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTAIL / sRISE · 0.25 / 0.1 | kMIX / sRISE · 1.45 / 0.1 |
| screw | oOUT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sRISE / kMIX · 50.707966 / 0 | sRISE / kWAIT · 41.707307 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTAIL / sRISE · -9.0466 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTAIL / sRISE · -7.1799 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTAIL / sRISE · -5.3498 / 0.1 | reach · kMIX / sRISE · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTAIL / sRISE · -3.5199 / 0.1 | reach · kMIX / sRISE · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTAIL / sRISE · -1.6312 / 0.1 | reach · kMIX / sRISE · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kMIX / sRISE · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kMIX / neighbour · -0.6539 / 0.05 |
