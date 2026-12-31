# P172-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single partial survive a heavy load? Set TUNE 220 Hz, TIME 2 s and LOAD halfway. Send TRIG to excite OUT. Drag LOAD off centre after 250 ms. Mode two leaves its node and starts losing energy faster.

Choose Compact at 6 HP to save 3 HP. Move the footprint without losing the plate reference. Start at TUNE, then pinch between LOAD and TIME in the right finger column. Find TIME 9 mm below the centre of LOAD. Try Play for two independent hands. Set TUNE at the top. Move LOAD with the right hand, keeping the other hand on TIME, 28 mm above the centre of LOAD. The low rail takes the leads outside both arcs. Keep for drawing a hole in a tail.

## Try to reject the choice

With all leads hanging, sweep LOAD to both ends while operating TIME. Reject a snag, hidden legend or unintended change. At centre divide out TIME after 250 ms. Require second amplitude 1 and neighbours below .051. At .25 require second below .051.

[Image assessment](../review.md#p172-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Move the footprint without losing the plate reference. Start at TUNE, then pinch between LOAD and TIME in the right finger column. Find TIME 9 mm below the centre of LOAD.

Try LOAD with TUNE, LOAD with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / sLOAD · 0.4 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 52.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set TUNE at the top. Move LOAD with the right hand, keeping the other hand on TIME, 28 mm above the centre of LOAD. The low rail takes the leads outside both arcs.

Try LOAD with TUNE, LOAD with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / kTUNE · 2.502497 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 32.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P172-Core.md) · [All 170 fitted instances](../../C35/P172-Core.csv) · [BOM](../../C35/P172-Core-bom.md)

Parsed circuit digest `6f49fbe85a92c00107feb3b6d2094b4fab78f6eb4975d5651c102694bebed14c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sLOAD | partsLOAD | LOAD | Slide weight over 0…1 plate width | 6, 36 | 39.32, 64 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 45 | 22.32, 36 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kTIME / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iTRIG · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / sLOAD · 45.256066 / 0.1 | oOUT / sLOAD · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iTRIG TRIG · 4.063 / 0.05 | oOUT OUT / iTRIG TRIG · 11.723 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTIME / sLOAD · 5.55 / 0.1 | kTIME / kTUNE · 8.502497 / 0.1 |
| plug | iIN / iTRIG · 0.584895 / 0.1 | iIN / iTRIG · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTIME / sLOAD · 0.4 / 0.1 | kTIME / kTUNE · 2.502497 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sLOAD / kTUNE · 69.47434 / 0 | sLOAD / kTUNE · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | adjacent · kTUNE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTUNE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kTUNE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTUNE / neighbour · -0.5523 / 0.05 |
