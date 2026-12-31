# P199-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Compare .4 and .8 normalized crests using calibrated 220 Hz displacement traces at the contact input. Only the higher crest excites the paper.

Choose Compact at 6 HP to save 3 HP. Check the tap threshold against the moving sheet. Start at BASE, then pinch between GAP and PAPER in the left finger column. Find PAPER 24 mm below the centre of GAP. Try Play for two independent hands. Set BASE at the top. Move GAP with the left hand, keeping the other hand on PAPER, 11 mm below the centre of GAP. The low rail takes the leads outside both arcs. Keep for velocity-dependent paper noise.

## Try to reject the choice

With all leads hanging, sweep GAP to both ends while operating PAPER. Reject a snag, hidden legend or unintended change. Require .12 rad total by the .8 crest and none at .4, within .0001 rad at 96 kHz. Reject growth in joint energy or further transfer on recession.

[Image assessment](../review.md#p199-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Check the tap threshold against the moving sheet. Start at BASE, then pinch between GAP and PAPER in the left finger column. Find PAPER 24 mm below the centre of GAP.

Try GAP with BASE, GAP with PAPER. Release the grip to read the marks. Closest simultaneous clearance in mm is kBASE / sGAP · 0.502416 / 0.1.

Patch left to right below the hands. HIT → IN → OUT. Drop leads vertically. Vertical leads cover 51.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move GAP with the left hand, keeping the other hand on PAPER, 11 mm below the centre of GAP. The low rail takes the leads outside both arcs.

Try GAP with BASE, GAP with PAPER. Release the grip to read the marks. Closest simultaneous clearance in mm is kPAPER / sGAP · 2.5 / 0.1.

Patch left to right below the hands. HIT → IN → OUT. Drop leads vertically. Vertical leads cover 31.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P199-Core.md) · [All 175 fitted instances](../../C40/P199-Core.csv) · [BOM](../../C40/P199-Core-bom.md)

Parsed circuit digest `1675ecbdd48fc4eb32bd06587c07954f76900c8a658051dddd45c29aa239409a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.2, 104 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sGAP | partsGAP | GAP | Increase sheet clearance 0…1 | 24.0, 36 | 6.0, 64 |
| kPAPER | partkPAPER | PAPER | Tune sheet ratio 1.5…4 | 9.1, 60 | 23.0, 75 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 81 | 35.82, 45 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iHIT / support · 0.35 / 0.05 |
| drape | iHIT / kTAIL · 12.328309 / 0.1 | iHIT / sGAP · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iIN IN · 5.8628 / 0.05 | sGAP GAP / kPAPER PAPER · 10.0556 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBASE / sGAP · 5.652416 / 0.1 | kPAPER / sGAP · 7.65 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBASE / sGAP · 0.502416 / 0.1 | kPAPER / sGAP · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 7.539095 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sGAP / kPAPER · 63.016997 / 0 | sGAP / kBASE · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | reach · kPAPER / sGAP · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kPAPER / sGAP · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
