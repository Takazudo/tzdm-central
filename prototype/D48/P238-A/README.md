# P238-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a cloud sharpen around one strike without getting louder? Feed scattered clicks, mark one and use six 1024-sample readers at zero PULL. Monitor L and R separately. Apply 5 V to PULLCV and route AGE to a decay input. Hold the reader count steady while narrowing the cloud.

Choose Compact at 8 HP. It saves 5 HP. Keep PULL with DENSE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put PULL with DENSE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, hold the reader count steady while narrowing the cloud. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p238-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep PULL with DENSE between the left cable exits and the setup column. Follow the thumb vertically.

Try PULL with DENSE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSIZE / sPULL · 0.3 / 0.1.

Patch top to bottom at left. IN → MARK → PULLCV → L → R → AGE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put PULL with DENSE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try PULL with DENSE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iMARK · 0.908 / 0.1.

Patch left to right below the hands. IN → MARK → PULLCV → L → R → AGE. Drop leads vertically. Vertical leads cover 46.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P238-A.md) · [All 200 fitted instances](../../C48/P238-A.csv) · [BOM](../../C48/P238-A-bom.md)

Parsed circuit digest `274bfbaa04f4d7786f2afaca45e9eaeb84c468851b33d2becbf75d55b1109470`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iMARK | tipMARK | MARK | Centre on latest valid write | 5.45, 37.0 | 16.458, 107 |
| kSIZE | partkSIZE | SIZE | Set reader length | 31.05, 88 | 56.44, 59 |
| sPULL | partsPULL | PULL | Contract address offsets | 16.25, 73 | 32.82, 58 |
| kDENSE | partkDENSE | DENSE | Select concurrent readers | 31.05, 32 | 9.2, 31 |
| oL | partoL | L | Resynthesized voice | 5.45, 73.0 | 38.274, 107 |
| oR | partoR | R | Resynthesized voice | 5.45, 91.0 | 49.182, 107 |
| iPULLCV | tipPULLCV | PULLCV | Add attraction | 5.45, 55.0 | 27.366, 107 |
| oAGE | partoAGE | AGE | Age since mark | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDENSE / neighbour · 0.25 / 0.05 | kDENSE / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iMARK · 18.0 / 13.68 | — |
| drape | iIN / sPULL · 3.3 / 0.1 | iPULLCV / sPULL · 26.687843 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPULL PULL / oAGE AGE · 6.5948 / 0.05 | iPULLCV PULLCV / iMARK MARK · 1.9776 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iPULLCV PULLCV / iPULLCV · 0.6044 / 0.05 |
| motion | kSIZE / sPULL · 5.45 / 0.1 | kSIZE / sPULL · 14.27 / 0.1 |
| plug | oL / sPULL · 2.45 / 0.1 | iIN / iMARK · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSIZE / sPULL · 0.3 / 0.1 | iIN / iMARK · 0.908 / 0.1 |
| screw | oAGE / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sPULL / kDENSE · 46.835556 / 0 | sPULL / kDENSE · 56.595797 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPULL · -9.0281 / 0.1 | column · iIN / iMARK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPULL · -7.1551 / 0.1 | column · iIN / iMARK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPULL · -5.3188 / 0.1 | column · iIN / iMARK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPULL · -3.4827 / 0.1 | column · iIN / iMARK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSIZE / sPULL · -1.5876 / 0.1 | column · iIN / iMARK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iMARK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iMARK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iMARK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iMARK · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDENSE / neighbour · -0.5064 / 0.05 |
