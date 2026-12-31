# P210-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sidechain let consonants through a wall while bass still leaks? Feed a sustained full-band source to IN and irregular accents to SIDE. ROOM .4 and DEC .5. Raise POROS while watching OUT. Close POR with −5 V and compare WALL to OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Move POROS between ROOM and DEC for a short keyed spill. Trace the cable path first. Try POROS with ROOM, POROS with DEC, POROS with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sPOROS · 0.3 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up POROS beside the cable column. Pinch ROOM then DEC on the right and descend to MIX. Play changes the grip sequence. Straddle POROS with ROOM and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a changed low command during a key or audio at OUT with SIDE alone. Reject loss of WALL when the wall closes or low content in the rejected branch.

[Image assessment](../review.md#p210-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up POROS beside the cable column. Pinch ROOM then DEC on the right and descend to MIX.

Try POROS with ROOM, POROS with DEC, POROS with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sPOROS · 0.3 / 0.1.

Patch top to bottom at left. SIDE → IN → POR → OUT → WALL. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle POROS with ROOM and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

Try POROS with ROOM, POROS with DEC, POROS with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iSIDE · 1.22 / 0.1.

Patch left to right below the hands. IN → SIDE → POR → OUT → WALL. Drop leads vertically. Vertical leads cover 44.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P210-A.md) · [All 191 fitted instances](../../C42/P210-A.csv) · [BOM](../../C42/P210-A-bom.md)

Parsed circuit digest `2fe74dd4cf7fd21aedb12d8a1872513479b4259fd7c6a34b8650b0ba6c330146`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iSIDE | tipSIDE | SIDE | Open wall with peak | 5.45, 19.0 | 16.52, 108 |
| kROOM | partkROOM | ROOM | Bank spacing | 31, 20 | 9.3, 21 |
| sPOROS | partsPOROS | POROS | Admit highs | 16.25, 40 | 27.74, 54 |
| kDEC | partkDEC | DEC | Low feedback | 31, 57 | 46.18, 37 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 86.5 | 38.96, 108 |
| iPOR | tipPOR | POR | Offset aperture | 5.45, 64.0 | 27.74, 108 |
| oWALL | partoWALL | WALL | Blocked high residual | 5.45, 109.0 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iPOR · 22.5 / 13.68 | — |
| drape | iIN / sPOROS · 3.3 / 0.1 | kMIX / oWALL · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPOROS POROS / iPOR POR · 1.7788 / 0.05 | oWALL WALL / oOUT OUT · 4.71 / 0.05 |
| legend | iSIDE SIDE / iSIDE · 0.6572 / 0.05 | oWALL WALL / oWALL · 0.6116 / 0.05 |
| motion | kDEC / sPOROS · 5.503451 / 0.1 | kDEC / sPOROS · 9.172853 / 0.1 |
| plug | iIN / sPOROS · 2.45 / 0.1 | iIN / iSIDE · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sPOROS · 0.3 / 0.1 | iIN / iSIDE · 1.22 / 0.1 |
| screw | kROOM / M3-1 · 5.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPOROS / kMIX · 29.299108 / 0 | sPOROS / kROOM · 53.346383 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPOROS · -8.772691 / 0.1 | column · iIN / iPOR · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPOROS · -6.973622 / 0.1 | column · iIN / iPOR · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPOROS · -5.183957 / 0.1 | column · iIN / iSIDE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPOROS · -3.381318 / 0.1 | column · iIN / iSIDE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDEC / sPOROS · -1.512756 / 0.1 | column · iIN / iSIDE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iSIDE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSIDE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDEC / neighbour · -0.5348 / 0.05 |
