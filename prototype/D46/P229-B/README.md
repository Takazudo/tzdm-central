# P229-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I widen a sequence of stereo positions without moving its pulse count? Feed IN and quarter edges to STEP. Set COUNT five and SLEW 10 ms. Increase ARC over one revolution while monitoring L and R. Select BACK and raise SKIP to two. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Bracket ARC with COUNT and SLEW before taking the next step. Trace the cable path first. Try ARC with COUNT, ARC with SLEW, ARC with MIX, BOUNCE with ARC, SKIP with ARC. Release the grip to read the marks. Closest simultaneous clearance in mm is kSLEW / sARC · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up ARC beside the cable column. Pinch COUNT then SLEW on the right and descend to MIX. Play changes the grip sequence. Straddle ARC with COUNT and SLEW. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject gain-square sum outside 1±.001 at a dwell or an early wrap after reducing COUNT. Reject a repeated endpoint with unit steps or an index outside COUNT after a stride.

[Image assessment](../review.md#p229-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up ARC beside the cable column. Pinch COUNT then SLEW on the right and descend to MIX.

Try ARC with COUNT, ARC with SLEW, ARC with MIX, BOUNCE with ARC, SKIP with ARC. Release the grip to read the marks. Closest simultaneous clearance in mm is kSLEW / sARC · 0.25 / 0.1.

Patch top to bottom at left. STEP → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle ARC with COUNT and SLEW. Ride the stroke with a thumb and reach right for MIX above the leads.

Try ARC with COUNT, ARC with SLEW, ARC with MIX, BOUNCE with ARC, SKIP with ARC. Release the grip to read the marks. Closest simultaneous clearance in mm is kSLEW / sARC · 1.45 / 0.1.

Patch left to right below the hands. IN → STEP → L → R. Drop leads vertically. Vertical leads cover 40.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P229-B.md) · [All 192 fitted instances](../../C46/P229-B.csv) · [BOM](../../C46/P229-B-bom.md)

Parsed circuit digest `f405a8db5179acdd0d4188b7aec90bded03f721c2fd61103d9b6a0898a30e22d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49.0 | 5.3, 108 |
| iSTEP | tipSTEP | STEP | Advance position | 5.45, 19.0 | 18.6, 108 |
| kCOUNT | partkCOUNT | COUNT | Positions | 31, 19 | 9.3, 21 |
| sARC | partsARC | ARC | Spread | 16.25, 46 | 25.25, 44 |
| kSLEW | partkSLEW | SLEW | Angular travel | 31, 40 | 41.2, 47 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79.0 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 45.2, 108 |
| tBOUNCE | swBOUNCE.panel | BOUNCE · WRAP · BACK | Traversal | 31, 61 | 9.3, 48 |
| kSKIP | partkSKIP | SKIP | Stride | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCOUNT / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iSTEP · 30.0 / 13.68 | — |
| drape | iIN / sARC · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBOUNCE WRAP / tBOUNCE BOUNCE · 0.6299 / 0.05 | tBOUNCE WRAP / tBOUNCE BOUNCE · 0.6299 / 0.05 |
| legend | tBOUNCE WRAP / tBOUNCE · 0.10485 / 0.05 | tBOUNCE WRAP / tBOUNCE · 0.10485 / 0.05 |
| motion | kSLEW / sARC · 5.4 / 0.1 | kSLEW / sARC · 6.6 / 0.1 |
| plug | iIN / sARC · 2.45 / 0.1 | iIN / iSTEP · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSLEW / sARC · 0.25 / 0.1 | kSLEW / sARC · 1.45 / 0.1 |
| screw | kCOUNT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sARC / kMIX · 31.259746 / 0 | sARC / kMIX · 54.182041 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSLEW / sARC · -7.1799 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSLEW / sARC · -5.3498 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSLEW / sARC · -3.5199 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSLEW / sARC · -1.6312 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kSLEW / sARC · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCOUNT / neighbour · -0.6539 / 0.05 |
