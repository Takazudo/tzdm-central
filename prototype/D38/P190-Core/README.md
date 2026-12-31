# P190-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the same pressure node be crossed twice? Set SIZE 220 Hz, SHAPE 1.5, WALL 2 s and PATH zero. Hold a steady IN excitation or pulse PULSE. Monitor OUT. Sweep PATH slowly and inspect longitudinal phase. The first weight goes positive, negative, positive.

Choose Compact at 6 HP to save 3 HP. Locate the two crossings in one sweep. Start at SIZE, then pinch between PATH and SHAPE in the left finger column. Find SHAPE 15 mm below the centre of PATH. Try Play for two independent hands. Set SIZE at the top. Move PATH with the left hand, keeping the other hand on SHAPE, 14 mm below the centre of PATH. The low rail takes the leads outside both arcs. Keep for a double fade with no drive change.

## Try to reject the choice

With all leads hanging, sweep PATH to both ends while operating SHAPE. Reject a snag, hidden legend or unintended change. At .25 and .75 require nulls within 10⁻⁶. Reject an unchanged sign either side at ±.01.

[Image assessment](../review.md#p190-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Locate the two crossings in one sweep. Start at SIZE, then pinch between PATH and SHAPE in the left finger column. Find SHAPE 15 mm below the centre of PATH.

Try PATH with SIZE, PATH with SHAPE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSHAPE / sPATH · 0.4 / 0.1.

Patch left to right below the hands. IN → PULSE → OUT. Drop leads vertically. Vertical leads cover 51.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set SIZE at the top. Move PATH with the left hand, keeping the other hand on SHAPE, 14 mm below the centre of PATH. The low rail takes the leads outside both arcs.

Try PATH with SIZE, PATH with SHAPE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSHAPE / sPATH · 2.5 / 0.1.

Patch left to right below the hands. IN → PULSE → OUT. Drop leads vertically. Vertical leads cover 30.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P190-Core.md) · [All 175 fitted instances](../../C38/P190-Core.csv) · [BOM](../../C38/P190-Core-bom.md)

Parsed circuit digest `20ffd9e1c1a645e2b40f79538b5e8916df34bd47cf913860817c4997c7cddf89`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iPULSE | tipPULSE | PULSE | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kSIZE | partkSIZE | SIZE | Shorten chamber from 110 to 550 Hz root | 9.1, 19 | 35.82, 20 |
| sPATH | partsPATH | PATH | Traverse bent path 0…1 | 24.0, 66 | 6.0, 38 |
| kSHAPE | partkSHAPE | SHAPE | Scale transverse frequency 1.2…2 | 9.1, 81 | 23.0, 52 |
| kWALL | partkWALL | WALL | Shorten amplitude T60 from 3 to 0.1 s | 9.1, 49 | 35.82, 82 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSHAPE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iPULSE · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kSHAPE · 12.328309 / 0.1 | kWALL / oOUT · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iPULSE PULSE · 3.1196 / 0.05 | sPATH PATH / kSHAPE SHAPE · 9.122 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSHAPE / sPATH · 5.55 / 0.1 | kSHAPE / sPATH · 7.65 / 0.1 |
| plug | iIN / iPULSE · 0.584895 / 0.1 | iIN / iPULSE · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSHAPE / sPATH · 0.4 / 0.1 | kSHAPE / sPATH · 2.5 / 0.1 |
| screw | kSIZE / M3-1 · 7.539095 / 0.05 | kSIZE / M3-1 · 5.0 / 0.05 |
| span | sPATH / kSIZE · 40.991622 / 0 | sPATH / kSIZE · 60.336873 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPULSE · 4.0 / 13.68 | column · iIN / iPULSE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPULSE · 4.0 / 13.68 | column · iIN / iPULSE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPULSE · 4.0 / 13.68 | reach · kSHAPE / sPATH · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kSHAPE / sPATH · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kSIZE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kSIZE / neighbour · -0.5523 / 0.05 |
