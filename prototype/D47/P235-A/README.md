# P235-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the player keep a chord shape while changing its register? Play three clean pitches into IN, VOCT zero, ROOT 110 Hz, AGE eight, DET zero. Monitor OUT. Simultaneously CLEAR and CAST while FULL drives a clock enable. Spread the chord as the census lengthens without brushing CAST.

Choose Compact at 9 HP. It saves 4 HP. Keep AGE with DET between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put AGE with DET across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, spread the chord as the census lengthens without brushing CAST. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p235-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Keep AGE with DET between the left cable exits and the setup column. Follow the thumb vertically.

Try AGE with DET. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sAGE · 1.37 / 0.1.

Patch top to bottom at left. IN → CAST → VOCT → CLEAR → OUT → FULL. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put AGE with DET across the centre stroke. Approach from the side and let leads fall below both wrists.

Try AGE with DET. Release the grip to read the marks. Closest simultaneous clearance in mm is iCAST / iIN · 0.888 / 0.1.

Patch left to right below the hands. IN → CAST → VOCT → CLEAR → OUT → FULL. Drop leads vertically. Vertical leads cover 45.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P235-A.md) · [All 190 fitted instances](../../C47/P235-A.csv) · [BOM](../../C47/P235-A-bom.md)

Parsed circuit digest `8a3b33e7c20dfa386f685377edc8a3603c69b0612f1589157cf59696f79a17fb`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.6, 107 |
| iCAST | tipCAST | CAST | Latch top intervals | 5.45, 37.0 | 16.488, 107 |
| iVOCT | tipVOCT | VOCT | Transpose chord | 5.45, 55.0 | 27.376, 107 |
| kROOT | partkROOT | ROOT | Select new fundamental | 36.07, 88 | 56.44, 60 |
| sAGE | partsAGE | AGE | Lengthen census | 20.2, 86 | 32.82, 60 |
| kDET | partkDET | DET | Spread outer voices | 36.07, 32 | 9.2, 32 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 91.0 | 49.152, 107 |
| iCLEAR | tipCLEAR | CLEAR | Erase census | 5.45, 73.0 | 38.264, 107 |
| oFULL | partoFULL | FULL | Report complete census | 5.45, 109.0 | 60.04, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDET / neighbour · 0.25 / 0.05 | kDET / neighbour · 0.2 / 0.05 |
| body | iCAST / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iCAST / iIN · 18.0 / 13.68 | — |
| drape | iCAST / sAGE · 7.25 / 0.1 | iCLEAR / sAGE · 24.713346 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sAGE AGE / oFULL FULL · 3.4408 / 0.05 | iVOCT VOCT / iCLEAR CLEAR · 2.8984 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kROOT / sAGE · 6.52 / 0.1 | kROOT / sAGE · 14.27 / 0.1 |
| plug | iCLEAR / sAGE · 6.4 / 0.1 | iCAST / iIN · 0.888 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROOT / sAGE · 1.37 / 0.1 | iCAST / iIN · 0.888 / 0.1 |
| screw | oFULL / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sAGE / kDET · 33.954807 / 0 | sAGE / kDET · 55.720523 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.44 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sAGE · -9.2824 / 0.1 | column · iCAST / iCLEAR · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sAGE · -7.4965 / 0.1 | column · iCAST / iCLEAR · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sAGE · -5.7456 / 0.1 | column · iCAST / iCLEAR · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sAGE · -3.9947 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sAGE · -2.1878 / 0.1 | column · iCAST / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kDET / neighbour · -0.7746 / 0.05 | column · iCAST / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCAST / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCAST / iIN · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCAST / iIN · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDET / neighbour · -0.5064 / 0.05 |
