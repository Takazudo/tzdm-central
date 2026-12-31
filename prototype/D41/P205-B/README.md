# P205-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single thrown attack lose brightness in countable stages and finish exactly? Arm THROW, then send two unequal attacks to IN. TIME 120 ms, LIFE three, BITE halfway. Monitor OUT wet. Select TAIL and raise FADE while preparing another THROW. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Release LIFE toward MIX after choosing the colour loss with BITE. Trace the cable path first. Try LIFE with TIME, LIFE with BITE, LIFE with MIX, TAIL with LIFE, FADE with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is kFADE / sLIFE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up LIFE beside the cable column. Pinch TIME then BITE on the right and descend to MIX. Play changes the grip sequence. Straddle LIFE with TIME and BITE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject any second capture without another THROW or any nonzero generation after LIFE × TIME + 80 ms. Reject insertion during TAIL or a hard cut when FADE is long.

[Image assessment](../review.md#p205-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up LIFE beside the cable column. Pinch TIME then BITE on the right and descend to MIX.

Try LIFE with TIME, LIFE with BITE, LIFE with MIX, TAIL with LIFE, FADE with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is kFADE / sLIFE · 0.25 / 0.1.

Patch top to bottom at left. IN → THROW → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle LIFE with TIME and BITE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try LIFE with TIME, LIFE with BITE, LIFE with MIX, TAIL with LIFE, FADE with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBITE / sLIFE · 2.454793 / 0.1.

Patch left to right below the hands. IN → THROW → OUT. Drop leads vertically. Vertical leads cover 19.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P205-B.md) · [All 183 fitted instances](../../C41/P205-B.csv) · [BOM](../../C41/P205-B-bom.md)

Parsed circuit digest `967bddca103ecc802a88e310bb37dba9763da1c596a938abbdf58aabd6ff629f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iTHROW | tipTHROW | THROW | Arm next onset | 5.45, 64.0 | 25.25, 108 |
| kTIME | partkTIME | TIME | Set stage delay | 31, 19 | 9.3, 21 |
| sLIFE | partsLIFE | LIFE | Count responses | 16.25, 87 | 25.25, 45 |
| kBITE | partkBITE | BITE | Lower successive cutoff | 31, 40 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| tTAIL | swTAIL.panel | TAIL · CUT · TAIL | Choose rearm | 31, 61 | 9.3, 48 |
| kFADE | partkFADE | FADE | Lengthen retirement | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBITE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iTHROW · 45.0 / 13.68 | — |
| drape | iIN / sLIFE · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tTAIL CUT / tTAIL TAIL · 0.7461 / 0.05 | tTAIL CUT / tTAIL TAIL · 0.7461 / 0.05 |
| legend | tTAIL CUT / tTAIL · 0.12465 / 0.05 | tTAIL CUT / tTAIL · 0.12465 / 0.05 |
| motion | kFADE / sLIFE · 5.4 / 0.1 | kBITE / sLIFE · 7.604793 / 0.1 |
| plug | oOUT / sLIFE · 4.385875 / 0.1 | iIN / iTHROW · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFADE / sLIFE · 0.25 / 0.1 | kBITE / sLIFE · 2.454793 / 0.1 |
| screw | kTIME / M3-1 · 4.0 / 0.05 | kBITE / M3-1 · 9.0 / 0.05 |
| span | sLIFE / kTIME · 20.453415 / 0 | sLIFE / kMIX · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sLIFE · -9.0466 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sLIFE · -7.1799 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sLIFE · -5.3498 / 0.1 | reach · kBITE / sLIFE · -4.732231 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sLIFE · -3.5199 / 0.1 | adjacent · kBITE / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFADE / sLIFE · -1.6312 / 0.1 | adjacent · kBITE / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBITE / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBITE / neighbour · -0.6539 / 0.05 |
