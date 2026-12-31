# P207-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the late room interrupt the last early flash without jumping in level? Strike IN over CLK at 120 BPM. Use SIZE halfway, DEC .55. Push EXIT up and compare OUT. Select FREE and lengthen FADE. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach from EXIT to DEC to hear the splice on an extended tail. Trace the cable path first. Try EXIT with SIZE, EXIT with DEC, EXIT with MIX, FADE with EXIT, SYNC with EXIT. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sEXIT · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up EXIT beside the cable column. Pinch SIZE then DEC on the right and descend to MIX. Play changes the grip sequence. Straddle EXIT with SIZE and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare matched constant fields and a unit impulse. Reject a seam above .01 on equal fields or an unchanged last tap. Reject tempo following in FREE or a narrower transition at longer FADE.

[Image assessment](../review.md#p207-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up EXIT beside the cable column. Pinch SIZE then DEC on the right and descend to MIX.

Try EXIT with SIZE, EXIT with DEC, EXIT with MIX, FADE with EXIT, SYNC with EXIT. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sEXIT · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle EXIT with SIZE and DEC. Ride the stroke with a thumb and reach right for MIX above the leads.

Try EXIT with SIZE, EXIT with DEC, EXIT with MIX, FADE with EXIT, SYNC with EXIT. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sEXIT · 1.45 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 17.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P207-B.md) · [All 183 fitted instances](../../C42/P207-B.csv) · [BOM](../../C42/P207-B-bom.md)

Parsed circuit digest `ce84b0b98bb0038a37f69177f12f8be793af6a4d040ca1a42d8706d7bf5899a5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set quarter | 5.45, 40 | 25.25, 108 |
| kSIZE | partkSIZE | SIZE | Scale last tap | 31, 19 | 9.3, 21 |
| sEXIT | partsEXIT | EXIT | Advance splice | 16.25, 44 | 25.25, 46 |
| kDEC | partkDEC | DEC | Late gain | 31, 40 | 41.2, 48 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109 | 45.2, 108 |
| kFADE | partkFADE | FADE | Widen transition | 31, 61 | 9.3, 48 |
| tSYNC | swSYNC.panel | SYNC · SYNC · FREE | Select time base | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 21.0 / 13.68 | — |
| drape | iCLK / sEXIT · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSYNC SYNC / tSYNC SYNC · 0.64475 / 0.05 | tSYNC SYNC / tSYNC SYNC · 0.64475 / 0.05 |
| legend | tSYNC SYNC / tSYNC · 0.11475 / 0.05 | tSYNC SYNC / tSYNC · 0.11475 / 0.05 |
| motion | kDEC / sEXIT · 5.4 / 0.1 | kDEC / sEXIT · 6.6 / 0.1 |
| plug | iCLK / sEXIT · 2.45 / 0.1 | iCLK / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sEXIT · 0.25 / 0.1 | kDEC / sEXIT · 1.45 / 0.1 |
| screw | kSIZE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sEXIT / kMIX · 29.299108 / 0 | tSYNC / sEXIT · 53.992108 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sEXIT · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sEXIT · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sEXIT · -5.3498 / 0.1 | reach · kDEC / sEXIT · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sEXIT · -3.5199 / 0.1 | reach · kDEC / sEXIT · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDEC / sEXIT · -1.6312 / 0.1 | reach · kDEC / sEXIT · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kDEC / sEXIT · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDEC / neighbour · -0.6539 / 0.05 |
