# P190-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the same pressure node be crossed twice? Set SIZE 220 Hz, SHAPE 1.5, WALL 2 s and PATH zero. Hold a steady IN excitation or pulse PULSE. Monitor OUT. Set TURN .25 and raise FLIP on the first leg. Retime the vertex without moving it. Mirror only x to 1−x while high.

Choose Compact at 9 HP to save 1 HP. Locate the two crossings in one sweep. Start at SIZE, then pinch between PATH and TURN in the right finger column. Find TURN 6 mm above the centre of PATH. Try Play for two independent hands. Set SIZE at the top. Move PATH with the right hand, keeping the other hand on TURN, 14 mm below the centre of PATH. The low rail takes the leads outside both arcs. Keep for changing traversal rhythm independently of room size.

## Try to reject the choice

With all leads hanging, sweep PATH to both ends while operating TURN. Reject a snag, hidden legend or unintended change. Require zeros at .125 and .625. Reject any change in the transverse projection or missed sign inversion elsewhere.

[Image assessment](../review.md#p190-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Locate the two crossings in one sweep. Start at SIZE, then pinch between PATH and TURN in the right finger column. Find TURN 6 mm above the centre of PATH.

Try PATH with SIZE, PATH with TURN. Release the grip to read the marks. Closest simultaneous clearance in mm is kTURN / sPATH · 0.25 / 0.1.

Patch top to bottom at left. IN → PULSE → FLIP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set SIZE at the top. Move PATH with the right hand, keeping the other hand on TURN, 14 mm below the centre of PATH. The low rail takes the leads outside both arcs.

Try PATH with SIZE, PATH with TURN. Release the grip to read the marks. Closest simultaneous clearance in mm is kTURN / sPATH · 2.5 / 0.1.

Patch left to right below the hands. IN → PULSE → FLIP → OUT. Drop leads vertically. Vertical leads cover 39.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P190-B.md) · [All 186 fitted instances](../../C38/P190-B.csv) · [BOM](../../C38/P190-B-bom.md)

Parsed circuit digest `ecb5ec8b57f648310572e5bef74a0171665736ce27ba186f66f8980a0efc8d7c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPULSE | tipPULSE | PULSE | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kSIZE | partkSIZE | SIZE | Shorten chamber from 110 to 550 Hz root | 36.02, 19 | 9.5, 20 |
| sPATH | partsPATH | PATH | Traverse bent path 0…1 | 21.27, 81 | 44.5, 38 |
| kSHAPE | partkSHAPE | SHAPE | Scale transverse frequency 1.2…2 | 36.02, 46 | 9.5, 82 |
| kWALL | partkWALL | WALL | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103 | 9.5, 42 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kTURN | partkTURN | TURN | Change turning point 0.25…0.75 | 36.02, 75 | 27.5, 52 |
| iFLIP | tipFLIP | FLIP | Mirror path across room | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSHAPE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iFLIP / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iFLIP / iPULSE · 30.0 / 13.68 | — |
| drape | iFLIP / sPATH · 8.32 / 0.1 | iIN / kSHAPE · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPATH PATH / oOUT OUT · 3.8592 / 0.05 | iPULSE PULSE / iFLIP FLIP · 6.7324 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTURN / sPATH · 5.4 / 0.1 | kTURN / sPATH · 7.65 / 0.1 |
| plug | iFLIP / sPATH · 7.47 / 0.1 | iFLIP / iPULSE · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTURN / sPATH · 0.25 / 0.1 | kTURN / sPATH · 2.5 / 0.1 |
| screw | kSIZE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPATH / kSIZE · 26.354434 / 0 | sPATH / kSIZE · 56.7241 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTURN / sPATH · -9.6506 / 0.1 | column · iFLIP / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTURN / sPATH · -7.9907 / 0.1 | column · iFLIP / iPULSE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTURN / sPATH · -6.3634 / 0.1 | column · iFLIP / iPULSE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTURN / sPATH · -4.7361 / 0.1 | column · iFLIP / iPULSE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTURN / sPATH · -3.0567 / 0.1 | column · iFLIP / iPULSE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kTURN / sPATH · -1.3839 / 0.1 | adjacent · kSHAPE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kSHAPE / neighbour · -0.4745 / 0.05 |
