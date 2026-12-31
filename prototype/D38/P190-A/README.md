# P190-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the same pressure node be crossed twice? Set SIZE 220 Hz, SHAPE 1.5, WALL 2 s and PATH zero. Hold a steady IN excitation or pulse PULSE. Monitor OUT. Hold PATH .25. Apply +5 V POS and compare NODE to OUT. Clamp the position after offset. Isolate the longitudinal projection before averaging.

Choose Compact at 9 HP to save 2 HP. Locate the two crossings in one sweep. Start at SIZE, then pinch between PATH and SHAPE in the left finger column. Find SHAPE 44 mm below the centre of PATH. Try Play for two independent hands. Set SIZE at the top. Move PATH with the left hand, keeping the other hand on SHAPE, 11 mm below the centre of PATH. The low rail takes the leads outside both arcs. Prefer for finding the zero amid overlapping modes.

## Try to reject the choice

With all leads hanging, sweep PATH to both ends while operating SHAPE. Reject a snag, hidden legend or unintended change. Require two isolated nulls and allow transverse energy on OUT. Reject a dry copy on NODE.

[Image assessment](../review.md#p190-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Locate the two crossings in one sweep. Start at SIZE, then pinch between PATH and SHAPE in the left finger column. Find SHAPE 44 mm below the centre of PATH.

Try PATH with SIZE, PATH with SHAPE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSIZE / sPATH · 0.504166 / 0.1.

Patch top to bottom at right. IN → PULSE → POS → OUT → NODE. Drop leads vertically. Vertical leads cover 23.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set SIZE at the top. Move PATH with the left hand, keeping the other hand on SHAPE, 11 mm below the centre of PATH. The low rail takes the leads outside both arcs.

Try PATH with SIZE, PATH with SHAPE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPULSE · 1.27 / 0.1.

Patch left to right below the hands. IN → PULSE → POS → OUT → NODE. Drop leads vertically. Vertical leads cover 43.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P190-A.md) · [All 194 fitted instances](../../C38/P190-A.csv) · [BOM](../../C38/P190-A-bom.md)

Parsed circuit digest `fac82a34a79e19c99a362e28677050993b1160b31f8bcafcbcc3d274e538c179`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iPULSE | tipPULSE | PULSE | Excite the body on a rising edge | 39.87, 41.5 | 16.47, 108 |
| kSIZE | partkSIZE | SIZE | Shorten chamber from 110 to 550 Hz root | 9.3, 19 | 45.98, 20 |
| sPATH | partsPATH | PATH | Traverse bent path 0…1 | 24.05, 37 | 6.0, 64 |
| kSHAPE | partkSHAPE | SHAPE | Scale transverse frequency 1.2…2 | 9.3, 81 | 23.0, 75 |
| kWALL | partkWALL | WALL | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 103 | 45.98, 45 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iPOS | tipPOS | POS | Offset path by ±0.5 | 39.87, 64.0 | 27.74, 108 |
| oNODE | partoNODE | NODE | Isolated longitudinal mode | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSHAPE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPULSE · 22.5 / 13.68 | — |
| drape | iIN / sPATH · 8.32 / 0.1 | iIN / sPATH · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPATH PATH / iPOS POS · 4.044 / 0.05 | iPULSE PULSE / iPOS POS · 4.7024 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSIZE / sPATH · 5.654166 / 0.1 | kSHAPE / sPATH · 7.65 / 0.1 |
| plug | iPULSE / sPATH · 7.47 / 0.1 | iIN / iPULSE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSIZE / sPATH · 0.504166 / 0.1 | iIN / iPULSE · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kSIZE / M3-1 · 5.0 / 0.05 |
| span | sPATH / kSHAPE · 43.941626 / 0 | sPATH / kSIZE · 33.52299 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPATH · -8.92513 / 0.1 | column · iIN / iPOS · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPATH · -7.433637 / 0.1 | column · iIN / iPOS · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPATH · -5.911242 / 0.1 | column · iIN / iPULSE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPATH · -4.356221 / 0.1 | column · iIN / iPULSE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSIZE / sPATH · -2.730904 / 0.1 | column · iIN / iPULSE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sPATH · -1.09871 / 0.1 | column · iIN / iPULSE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iPULSE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kSIZE / neighbour · -0.3527 / 0.05 |
