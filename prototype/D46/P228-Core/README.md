# P228-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I throw a narrow moving colour while keeping the rest of a chord steady? Feed a broadband burst to IN. Set LO 400 Hz and HI 2 kHz. Gate THROW while raising SEND, then cross the frequency controls. Monitor OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try SEND with LO, SEND with HI, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLO / sSEND · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up SEND beside the cable column. Pinch LO then HI on the right and descend to MIX. Play changes the grip sequence. Straddle SEND with LO and HI. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject discontinuous inversion on crossed boundaries, a vanished remainder or a tail with SEND always zero.

[Image assessment](../review.md#p228-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SEND beside the cable column. Pinch LO then HI on the right and descend to MIX.

Try SEND with LO, SEND with HI, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLO / sSEND · 0.25 / 0.1.

Patch top to bottom at left. THROW → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle SEND with LO and HI. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SEND with LO, SEND with HI, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sSEND · 1.884902 / 0.1.

Patch left to right below the hands. IN → THROW → OUT. Drop leads vertically. Vertical leads cover 24.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P228-Core.md) · [All 175 fitted instances](../../C46/P228-Core.csv) · [BOM](../../C46/P228-Core-bom.md)

Parsed circuit digest `afaa185d5f115900ee507ee5e00b581fec098b797c6cd13eeeedaa85d8800959`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iTHROW | tipTHROW | THROW | Launch band | 5.45, 19.0 | 25.25, 108 |
| kLO | partkLO | LO | First pole | 31, 20 | 9.3, 21 |
| kHI | partkHI | HI | Second pole | 31, 57 | 41.2, 24 |
| sSEND | partsSEND | SEND | Band weight | 16.25, 34 | 25.25, 57 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 96 | 41.2, 76 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kHI / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iTHROW · 45.0 / 13.68 | — |
| drape | iTHROW / sSEND · 3.3 / 0.1 | kMIX / oOUT · 21.249031 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSEND SEND / iIN IN · 1.124 / 0.05 | sSEND SEND / kMIX MIX · 9.9308 / 0.05 |
| legend | iTHROW THROW / iTHROW · 0.6116 / 0.05 | iTHROW THROW / iTHROW · 0.6116 / 0.05 |
| motion | kLO / sSEND · 5.4 / 0.1 | kMIX / sSEND · 7.034902 / 0.1 |
| plug | iTHROW / sSEND · 2.45 / 0.1 | iIN / iTHROW · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLO / sSEND · 0.25 / 0.1 | kMIX / sSEND · 1.884902 / 0.1 |
| screw | kLO / M3-1 · 5.0 / 0.05 | kHI / M3-1 · 9.0 / 0.05 |
| span | sSEND / kMIX · 26.354434 / 0 | sSEND / kLO · 51.325378 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -9.0466 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -7.1799 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -5.3498 / 0.1 | reach · kMIX / sSEND · -5.758758 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -3.5199 / 0.1 | reach · kMIX / sSEND · -4.309715 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLO / sSEND · -1.6312 / 0.1 | reach · kMIX / sSEND · -2.778928 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kHI / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kHI / neighbour · -0.6539 / 0.05 |
