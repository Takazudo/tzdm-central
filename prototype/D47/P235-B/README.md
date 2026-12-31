# P235-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the player keep a chord shape while changing its register? Play three clean pitches into IN, VOCT zero, ROOT 110 Hz, AGE eight, DET zero. Monitor OUT. Choose UP and turn SPAN to 12 semitones. Spread the chord as the census lengthens without brushing CAST.

Choose Compact at 8 HP. It saves 2 HP. Keep AGE with DET between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put AGE with DET across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, spread the chord as the census lengthens without brushing CAST. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p235-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep AGE with DET between the left cable exits and the setup column. Follow the thumb vertically.

Try AGE with DET. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sAGE · 0.3 / 0.1.

Patch top to bottom at left. CAST → IN → VOCT → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put AGE with DET across the centre stroke. Approach from the side and let leads fall below both wrists.

Try AGE with DET. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sAGE · 1.55 / 0.1.

Patch left to right below the hands. IN → CAST → VOCT → OUT. Drop leads vertically. Vertical leads cover 42.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P235-B.md) · [All 186 fitted instances](../../C47/P235-B.csv) · [BOM](../../C47/P235-B-bom.md)

Parsed circuit digest `975583ede6fd12d89168b7922bc814c4b72d3944097a53dd1a13f64e7a7be651`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 42 | 5.6, 107 |
| iCAST | tipCAST | CAST | Latch top intervals | 5.45, 19 | 18.7, 107 |
| iVOCT | tipVOCT | VOCT | Transpose chord | 5.45, 80 | 31.8, 107 |
| kROOT | partkROOT | ROOT | Select new fundamental | 31.05, 47 | 41.3, 60 |
| sAGE | partsAGE | AGE | Lengthen census | 16.25, 36 | 25.25, 60 |
| kDET | partkDET | DET | Spread outer voices | 31.05, 21 | 9.2, 32 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109 | 44.9, 107 |
| tINVERT | swINVERT.panel | INVERT · LOW · UP | Raise lowest voice | 31.05, 73 | 9.2, 78 |
| kSPAN | partkSPAN | SPAN | Extend upper interval | 31.05, 99 | 41.3, 26 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDET / neighbour · 0.25 / 0.05 | kDET / neighbour · 0.2 / 0.05 |
| body | iCAST / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iCAST / iIN · 23.0 / 13.68 | — |
| drape | iCAST / sAGE · 3.3 / 0.1 | iIN / tINVERT · 19.549952 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tINVERT LOW / tINVERT INVERT · 0.62675 / 0.05 | tINVERT LOW / tINVERT INVERT · 0.62675 / 0.05 |
| legend | tINVERT LOW / tINVERT · 0.10485 / 0.05 | tINVERT LOW / tINVERT · 0.10485 / 0.05 |
| motion | kDET / sAGE · 5.45 / 0.1 | kROOT / sAGE · 6.7 / 0.1 |
| plug | iIN / sAGE · 2.45 / 0.1 | iCAST / iIN · 3.1 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sAGE · 0.3 / 0.1 | kROOT / sAGE · 1.55 / 0.1 |
| screw | kDET / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sAGE / kDET · 71.323562 / 0 | sAGE / kDET · 58.867961 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sAGE · -9.0281 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sAGE · -7.1551 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sAGE · -5.3188 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDET / sAGE · -3.4827 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDET / sAGE · -1.5876 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kROOT / sAGE · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDET / neighbour · -0.7437 / 0.05 |
