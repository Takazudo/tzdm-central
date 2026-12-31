# P217-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a keyed upper-band grit leave the bottom of a note intact? Send a bass-rich note to IN and a short audio key to KEY. SPLIT 900 Hz, SAG .3. Lift ASH on OUT. Select KEEP and move CLEAN from zero. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try ASH with SPLIT, ASH with SAG, ASH with MIX, KEEP with ASH, CLEAN with ASH. Release the grip to read the marks. Closest simultaneous clearance in mm is kSAG / sASH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up ASH beside the cable column. Pinch SPLIT then SAG on the right and descend to MIX. Play changes the grip sequence. Straddle ASH with SPLIT and SAG. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a nonzero difference at ASH zero, any isolated KEY at OUT or a changed DC bass reference. Reject diminished low reference at CLEAN zero or missing high recovery at unity.

[Image assessment](../review.md#p217-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up ASH beside the cable column. Pinch SPLIT then SAG on the right and descend to MIX.

Try ASH with SPLIT, ASH with SAG, ASH with MIX, KEEP with ASH, CLEAN with ASH. Release the grip to read the marks. Closest simultaneous clearance in mm is kSAG / sASH · 0.25 / 0.1.

Patch top to bottom at left. KEY → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle ASH with SPLIT and SAG. Ride the stroke with a thumb and reach right for MIX above the leads.

Try ASH with SPLIT, ASH with SAG, ASH with MIX, KEEP with ASH, CLEAN with ASH. Release the grip to read the marks. Closest simultaneous clearance in mm is kCLEAN / sASH · 3.233161 / 0.1.

Patch left to right below the hands. IN → KEY → OUT. Drop leads vertically. Vertical leads cover 18.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P217-B.md) · [All 182 fitted instances](../../C44/P217-B.csv) · [BOM](../../C44/P217-B-bom.md)

Parsed circuit digest `c12e40b2bd30d44cca4da8d3751fc469dae83b37526bb2813aa7d9894fff6f96`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iKEY | tipKEY | KEY | Drive curvature | 5.45, 19.0 | 25.25, 108 |
| kSPLIT | partkSPLIT | SPLIT | Separate high | 31, 19 | 9.3, 21 |
| sASH | partsASH | ASH | Increase residual | 16.25, 34 | 25.25, 53 |
| kSAG | partkSAG | SAG | Drop grit | 31, 40 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| tKEEP | swKEEP.panel | KEEP · FULL · KEEP | Choose high reference | 31, 61 | 9.3, 48 |
| kCLEAN | partkCLEAN | CLEAN | Restore high | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCLEAN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iKEY · 45.0 / 13.68 | — |
| drape | iKEY / sASH · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tKEEP FULL / tKEEP KEEP · 0.7725 / 0.05 | tKEEP FULL / tKEEP KEEP · 0.7725 / 0.05 |
| legend | tKEEP FULL / tKEEP · 0.12465 / 0.05 | tKEEP FULL / tKEEP · 0.12465 / 0.05 |
| motion | kSAG / sASH · 5.4 / 0.1 | kCLEAN / sASH · 8.383161 / 0.1 |
| plug | iKEY / sASH · 2.45 / 0.1 | iIN / iKEY · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSAG / sASH · 0.25 / 0.1 | kCLEAN / sASH · 3.233161 / 0.1 |
| screw | kSPLIT / M3-1 · 4.0 / 0.05 | kSAG / M3-1 · 9.0 / 0.05 |
| span | sASH / kMIX · 19.468573 / 0 | sASH / kSPLIT · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sASH · -9.0466 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sASH · -7.1799 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sASH · -5.3498 / 0.1 | adjacent · kCLEAN / neighbour · -4.396 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sASH · -3.5199 / 0.1 | adjacent · kCLEAN / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSAG / sASH · -1.6312 / 0.1 | adjacent · kCLEAN / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kCLEAN / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCLEAN / neighbour · -0.6539 / 0.05 |
