# P207-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the late room interrupt the last early flash without jumping in level? Strike IN over CLK at 120 BPM. Use SIZE halfway, DEC .55. Push EXIT up and compare OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try EXIT with SIZE, EXIT with DEC, EXIT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sEXIT · 0.3 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up EXIT beside the cable column. Pinch SIZE then DEC on the right and descend to MIX. Play changes the grip sequence. Straddle EXIT with SIZE and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare matched constant fields and a unit impulse. Reject a seam above .01 on equal fields or an unchanged last tap.

[Image assessment](../review.md#p207-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up EXIT beside the cable column. Pinch SIZE then DEC on the right and descend to MIX.

Try EXIT with SIZE, EXIT with DEC, EXIT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sEXIT · 0.3 / 0.1.

Patch top to bottom at left. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle EXIT with SIZE and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

Try EXIT with SIZE, EXIT with DEC, EXIT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sEXIT · 3.233161 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 24.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P207-Core.md) · [All 175 fitted instances](../../C42/P207-Core.csv) · [BOM](../../C42/P207-Core-bom.md)

Parsed circuit digest `2b813767b4723e59d426856ce248728e948e2c227f1805e639a576dce1043a66`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set quarter | 5.45, 64.0 | 25.25, 108 |
| kSIZE | partkSIZE | SIZE | Scale last tap | 31, 20 | 9.3, 21 |
| sEXIT | partsEXIT | EXIT | Advance splice | 16.25, 78 | 25.25, 53 |
| kDEC | partkDEC | DEC | Late gain | 31, 57 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 96 | 41.2, 76 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 45.0 / 13.68 | — |
| drape | iCLK / sEXIT · 3.3 / 0.1 | kMIX / oOUT · 21.249031 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sEXIT EXIT / oOUT OUT · 1.7316 / 0.05 | sEXIT EXIT / kMIX MIX · 10.5584 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kMIX / sEXIT · 5.654166 / 0.1 | kMIX / sEXIT · 8.383161 / 0.1 |
| plug | iCLK / sEXIT · 2.45 / 0.1 | iCLK / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sEXIT · 0.3 / 0.1 | kMIX / sEXIT · 3.233161 / 0.1 |
| screw | kSIZE / M3-1 · 5.0 / 0.05 | kDEC / M3-1 · 9.0 / 0.05 |
| span | sEXIT / kSIZE · 30.279688 / 0 | sEXIT / kSIZE · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sEXIT · -8.392458 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sEXIT · -6.680386 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sEXIT · -4.94549 / 0.1 | adjacent · kDEC / neighbour · -4.396 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sEXIT · -3.180764 / 0.1 | adjacent · kDEC / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kMIX / sEXIT · -1.340649 / 0.1 | adjacent · kDEC / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDEC / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDEC / neighbour · -0.6539 / 0.05 |
