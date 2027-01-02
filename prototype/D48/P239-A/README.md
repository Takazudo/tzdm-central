# P239-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one spoken rhythm become a repeatable new sentence? Patch short separated sounds into IN. Record at GAP eight, seed 7 and ORDER 75%. Release REC and clock. Patch RST on the first beat and CUT to an envelope. Reduce learned order and select the next restart seed.

Choose Compact at 8 HP. It saves 5 HP. Keep ORDER with SEED between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put ORDER with SEED across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, reduce learned order and select the next restart seed. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p239-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep ORDER with SEED between the left cable exits and the setup column. Follow the thumb vertically.

Try ORDER with SEED. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sORDER · 0.3 / 0.1.

Patch top to bottom at left. IN → REC → CLK → RST → OUT → CUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put ORDER with SEED across the centre stroke. Approach from the side and let leads fall below both wrists.

Try ORDER with SEED. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iREC · 0.908 / 0.1.

Patch left to right below the hands. IN → REC → CLK → RST → OUT → CUT. Drop leads vertically. Vertical leads cover 44.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P239-A.md) · [All 190 fitted instances](../../C48/P239-A.csv) · [BOM](../../C48/P239-A-bom.md)

Parsed circuit digest `a77a50ddf19a655c3053233f94028017b27fc1affdeb32fd236ef19431fcc6bd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Learn phrases | 5.45, 37.0 | 16.458, 107 |
| iCLK | tipCLK | CLK | Choose next phrase | 5.45, 55.0 | 27.366, 107 |
| kGAP | partkGAP | GAP | Minimum silence | 31.05, 88 | 9.2, 59 |
| sORDER | partsORDER | ORDER | Use learned transition | 16.25, 40 | 32.82, 43 |
| kSEED | partkSEED | SEED | Initialize walk | 31.05, 32 | 56.44, 34 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 91.0 | 49.182, 107 |
| iRST | tipRST | RST | Restart walk | 5.45, 73.0 | 38.274, 107 |
| oCUT | partoCUT | CUT | Pulse at valid boundary | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAP / neighbour · 0.25 / 0.05 | kGAP / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iREC · 18.0 / 13.68 | — |
| drape | iCLK / sORDER · 3.3 / 0.1 | iIN / kGAP · 37.138576 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sORDER ORDER / iRST RST · 3.6788 / 0.05 | oOUT OUT / oCUT CUT · 5.6616 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSEED / sORDER · 5.45 / 0.1 | kSEED / sORDER · 14.27 / 0.1 |
| plug | iCLK / sORDER · 2.45 / 0.1 | iCLK / iREC · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sORDER · 0.3 / 0.1 | iCLK / iREC · 0.908 / 0.1 |
| screw | oCUT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sORDER / kSEED · 77.439113 / 0 | sORDER / kSEED · 71.147867 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sORDER · -9.0281 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sORDER · -7.1551 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sORDER · -5.3188 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sORDER · -3.4827 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSEED / sORDER · -1.5876 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kGAP / neighbour · -0.5064 / 0.05 |
