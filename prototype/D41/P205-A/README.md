# P205-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single thrown attack lose brightness in countable stages and finish exactly? Arm THROW, then send two unequal attacks to IN. TIME 120 ms, LIFE three, BITE halfway. Monitor OUT wet. Set LIFECV to +5 V before the strike and use END to advance a gate. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Release LIFE toward MIX after choosing the colour loss with BITE. Trace the cable path first. Try LIFE with TIME, LIFE with BITE, LIFE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sLIFE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up LIFE beside the cable column. Pinch TIME then BITE on the right and descend to MIX. Play changes the grip sequence. Straddle LIFE with TIME and BITE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject any second capture without another THROW or any nonzero generation after LIFE × TIME + 80 ms. Reject a moving deadline if CV drops mid-chain or an early END.

[Image assessment](../review.md#p205-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up LIFE beside the cable column. Pinch TIME then BITE on the right and descend to MIX.

Try LIFE with TIME, LIFE with BITE, LIFE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sLIFE · 0.25 / 0.1.

Patch top to bottom at left. LIFECV → THROW → IN → OUT → END. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle LIFE with TIME and BITE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try LIFE with TIME, LIFE with BITE, LIFE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iTHROW · 1.22 / 0.1.

Patch left to right below the hands. IN → THROW → LIFECV → OUT → END. Drop leads vertically. Vertical leads cover 42.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P205-A.md) · [All 195 fitted instances](../../C41/P205-A.csv) · [BOM](../../C41/P205-A-bom.md)

Parsed circuit digest `b98f069d48ee947befc336d75ab1f2be4ae4771c4e45deb10c994ce3023ce6a1`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 55 | 5.3, 108 |
| iTHROW | tipTHROW | THROW | Arm next onset | 5.45, 33 | 16.52, 108 |
| kTIME | partkTIME | TIME | Set stage delay | 31, 20 | 9.3, 21 |
| sLIFE | partsLIFE | LIFE | Count responses | 16.25, 87 | 27.74, 45 |
| kBITE | partkBITE | BITE | Lower successive cutoff | 31, 57 | 46.18, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 86 | 38.96, 108 |
| iLIFECV | tipLIFECV | LIFECV | Offset count | 5.45, 19 | 27.74, 108 |
| oEND | partoEND | END | Signal expiry | 5.45, 109 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBITE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iLIFECV / iTHROW · 0.32 / 0.1 | iIN / support · 0.45 / 0.05 |
| column | iLIFECV / iTHROW · 14.0 / 13.68 | — |
| drape | iIN / sLIFE · 3.3 / 0.1 | kMIX / oEND · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLIFE LIFE / oEND END · 3.786 / 0.05 | iTHROW THROW / iLIFECV LIFECV · 1.5432 / 0.05 |
| legend | iLIFECV LIFECV / iLIFECV · 0.6044 / 0.05 | iLIFECV LIFECV / iLIFECV · 0.6044 / 0.05 |
| motion | kMIX / sLIFE · 5.4 / 0.1 | kBITE / sLIFE · 9.965696 / 0.1 |
| plug | oOUT / sLIFE · 2.45 / 0.1 | iIN / iTHROW · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kMIX / sLIFE · 0.25 / 0.1 | iIN / iTHROW · 1.22 / 0.1 |
| screw | kTIME / M3-1 · 5.0 / 0.05 | kBITE / M3-1 · 9.0 / 0.05 |
| span | sLIFE / kTIME · 21.437897 / 0 | sLIFE / kMIX · 54.279234 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sLIFE · -9.0466 / 0.1 | column · iIN / iLIFECV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sLIFE · -7.1799 / 0.1 | column · iIN / iLIFECV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sLIFE · -5.3498 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sLIFE · -3.5199 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kMIX / sLIFE · -1.6312 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iTHROW · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iTHROW · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBITE / neighbour · -0.5348 / 0.05 |
