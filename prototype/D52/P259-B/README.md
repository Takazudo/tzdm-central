# P259-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I teach a family of single cycles and recall one without overwriting the sounding shape? Patch periodic audio to IN, SIZE four, MATCH 80%, DET zero. Hold REC through several periods then pulse NOTE on the desired model. Select STEP with one slot busy and raise LAG. Adjust the similarity cutoff beside the dictionary size.

Choose Compact at 8 HP. It saves 2 HP. Keep MATCH with SIZE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put MATCH with SIZE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, adjust the similarity cutoff beside the dictionary size. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p259-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep MATCH with SIZE between the left cable exits and the setup column. Follow the thumb vertically.

Try MATCH with SIZE. Release the grip to read the marks. Closest simultaneous clearance in mm is iREC / sMATCH · 0.3 / 0.1.

Patch top to bottom at left. IN → REC → NOTE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put MATCH with SIZE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try MATCH with SIZE. Release the grip to read the marks. Closest simultaneous clearance in mm is kDET / sMATCH · 1.55 / 0.1.

Patch left to right below the hands. IN → REC → NOTE → OUT. Drop leads vertically. Vertical leads cover 42.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C52 signal trace](../../C52/P259-B.md) · [All 184 fitted instances](../../C52/P259-B.csv) · [BOM](../../C52/P259-B-bom.md)

Parsed circuit digest `3c49fa4b125b38a9ab2b1dd195e5564d88cb03563a219367ffa01265cd7835cb`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Arm cycle training | 5.45, 49.0 | 18.683, 107 |
| iNOTE | tipNOTE | NOTE | Recall nearest shape | 5.45, 79.0 | 31.817, 107 |
| kSIZE | partkSIZE | SIZE | Limit dictionary | 31.05, 27 | 9.2, 35 |
| sMATCH | partsMATCH | MATCH | Require shape similarity | 16.25, 49 | 25.25, 53 |
| kDET | partkDET | DET | Set recall deviation | 31.05, 47 | 41.3, 59 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tSTEP | swSTEP.panel | STEP · NEAR · STEP | Choose recall mode | 31.05, 73 | 9.2, 78 |
| kLAG | partkLAG | LAG | Smooth recall | 31.05, 99 | 41.3, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDET / neighbour · 0.25 / 0.05 | kDET / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iREC · 30.0 / 13.68 | — |
| drape | iIN / sMATCH · 3.3 / 0.1 | iIN / tSTEP · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sMATCH MATCH / iNOTE NOTE · 0.6476 / 0.05 | tSTEP NEAR / tSTEP STEP · 0.6559 / 0.05 |
| legend | tSTEP NEAR / tSTEP · 0.11475 / 0.05 | tSTEP NEAR / tSTEP · 0.11475 / 0.05 |
| motion | kDET / sMATCH · 5.45 / 0.1 | kDET / sMATCH · 6.7 / 0.1 |
| plug | iREC / sMATCH · 2.45 / 0.1 | iIN / iREC · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iREC / sMATCH · 0.3 / 0.1 | kDET / sMATCH · 1.55 / 0.1 |
| screw | oOUT / M3-2 · 8.5 / 0.05 | kLAG / M3-1 · 9.0 / 0.05 |
| span | sMATCH / kSIZE · 64.917554 / 0 | sMATCH / kSIZE · 68.078936 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sMATCH · -9.0281 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sMATCH · -7.1551 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sMATCH · -5.3188 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sMATCH · -3.4827 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDET / sMATCH · -1.5876 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kDET / sMATCH · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDET / neighbour · -0.7437 / 0.05 |
