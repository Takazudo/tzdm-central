# P239-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one spoken rhythm become a repeatable new sentence? Patch short separated sounds into IN. Record at GAP eight, seed 7 and ORDER 75%. Release REC and clock. Set ONCE and then sweep CHANCE to full. Reduce learned order and select the next restart seed.

Choose Compact at 8 HP. It saves 2 HP. Keep ORDER with SEED between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put ORDER with SEED across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, reduce learned order and select the next restart seed. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p239-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep ORDER with SEED between the left cable exits and the setup column. Follow the thumb vertically.

Try ORDER with SEED. Release the grip to read the marks. Closest simultaneous clearance in mm is iREC / sORDER · 0.3 / 0.1.

Patch top to bottom at left. IN → REC → CLK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put ORDER with SEED across the centre stroke. Approach from the side and let leads fall below both wrists.

Try ORDER with SEED. Release the grip to read the marks. Closest simultaneous clearance in mm is kSEED / sORDER · 1.55 / 0.1.

Patch left to right below the hands. IN → REC → CLK → OUT. Drop leads vertically. Vertical leads cover 42.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P239-B.md) · [All 184 fitted instances](../../C48/P239-B.csv) · [BOM](../../C48/P239-B-bom.md)

Parsed circuit digest `03e43d6545cb419b5f2011d239977aa078f276f75427ce99c9cff0492dd094e9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Learn phrases | 5.45, 49.0 | 18.683, 107 |
| iCLK | tipCLK | CLK | Choose next phrase | 5.45, 79.0 | 31.817, 107 |
| kGAP | partkGAP | GAP | Minimum silence | 31.05, 47 | 9.2, 59 |
| sORDER | partsORDER | ORDER | Use learned transition | 16.25, 43 | 25.25, 43 |
| kSEED | partkSEED | SEED | Initialize walk | 31.05, 21 | 41.3, 34 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tONCE | swONCE.panel | ONCE · LOOP · ONCE | Stop at terminal | 31.05, 73 | 41.3, 78 |
| kCHANCE | partkCHANCE | CHANCE | Skip probability | 31.05, 99 | 9.2, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCHANCE / neighbour · 0.25 / 0.05 | kCHANCE / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iREC · 30.0 / 13.68 | — |
| drape | iIN / sORDER · 3.3 / 0.1 | oOUT / tONCE · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tONCE LOOP / tONCE ONCE · 0.6761 / 0.05 | tONCE LOOP / tONCE ONCE · 0.6761 / 0.05 |
| legend | tONCE LOOP / tONCE · 0.1362 / 0.05 | tONCE LOOP / tONCE · 0.1362 / 0.05 |
| motion | kGAP / sORDER · 5.45 / 0.1 | kSEED / sORDER · 6.7 / 0.1 |
| plug | iREC / sORDER · 2.45 / 0.1 | iCLK / oOUT · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iREC / sORDER · 0.3 / 0.1 | kSEED / sORDER · 1.55 / 0.1 |
| screw | kSEED / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sORDER / kSEED · 64.917554 / 0 | sORDER / kSEED · 75.91968 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sORDER · -9.0281 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sORDER · -7.1551 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sORDER · -5.3188 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sORDER · -3.4827 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kGAP / sORDER · -1.5876 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kSEED / sORDER · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCHANCE / neighbour · -0.7437 / 0.05 |
