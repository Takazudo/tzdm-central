# P207-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the late room interrupt the last early flash without jumping in level? Strike IN over CLK at 120 BPM. Use SIZE halfway, DEC .55. Push EXIT up and compare OUT. Sweep EXITV from −5 to +5 V and patch LATE to a spare fader. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach from EXIT to DEC to hear the splice on an extended tail. Trace the cable path first. Try EXIT with SIZE, EXIT with DEC, EXIT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kSIZE / sEXIT · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up EXIT beside the cable column. Pinch SIZE then DEC on the right and descend to MIX. Play changes the grip sequence. Straddle EXIT with SIZE and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare matched constant fields and a unit impulse. Reject a seam above .01 on equal fields or an unchanged last tap. Reject a shifted first reflection or an early tap in LATE.

[Image assessment](../review.md#p207-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up EXIT beside the cable column. Pinch SIZE then DEC on the right and descend to MIX.

Try EXIT with SIZE, EXIT with DEC, EXIT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kSIZE / sEXIT · 0.25 / 0.1.

Patch top to bottom at left. EXITV → CLK → IN → OUT → LATE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle EXIT with SIZE and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

Try EXIT with SIZE, EXIT with DEC, EXIT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iEXITV · 1.22 / 0.1.

Patch left to right below the hands. IN → CLK → EXITV → OUT → LATE. Drop leads vertically. Vertical leads cover 40.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P207-A.md) · [All 194 fitted instances](../../C42/P207-A.csv) · [BOM](../../C42/P207-A-bom.md)

Parsed circuit digest `55eb17629acc17da1a99d539c9f3fe228a473db8445ebdc021f0baad48d14376`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set quarter | 5.45, 41.5 | 16.52, 108 |
| kSIZE | partkSIZE | SIZE | Scale last tap | 31, 27 | 9.3, 21 |
| sEXIT | partsEXIT | EXIT | Advance splice | 16.25, 33 | 27.74, 46 |
| kDEC | partkDEC | DEC | Late gain | 31, 57 | 46.18, 48 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 86.5 | 38.96, 108 |
| iEXITV | tipEXITV | EXITV | Offset transition | 5.45, 19.0 | 27.74, 108 |
| oLATE | partoLATE | LATE | Weighted late only | 5.45, 109.0 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iEXITV · 22.5 / 13.68 | — |
| drape | iCLK / sEXIT · 3.3 / 0.1 | kMIX / oLATE · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sEXIT EXIT / iIN IN · 1.7344 / 0.05 | oOUT OUT / iEXITV EXITV · 4.5936 / 0.05 |
| legend | iEXITV EXITV / iEXITV · 0.6044 / 0.05 | iEXITV EXITV / iEXITV · 0.6044 / 0.05 |
| motion | kSIZE / sEXIT · 5.4 / 0.1 | kDEC / sEXIT · 9.09 / 0.1 |
| plug | iCLK / sEXIT · 2.45 / 0.1 | iCLK / iEXITV · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSIZE / sEXIT · 0.25 / 0.1 | iCLK / iEXITV · 1.22 / 0.1 |
| screw | oLATE / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sEXIT / kMIX · 22.422007 / 0 | sEXIT / kMIX · 55.209478 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sEXIT · -9.0466 / 0.1 | column · iCLK / iEXITV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sEXIT · -7.1799 / 0.1 | column · iCLK / iEXITV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sEXIT · -5.3498 / 0.1 | column · iCLK / iEXITV · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sEXIT · -3.5199 / 0.1 | column · iCLK / iEXITV · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSIZE / sEXIT · -1.6312 / 0.1 | column · iCLK / iEXITV · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iEXITV · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iEXITV · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDEC / neighbour · -0.5348 / 0.05 |
