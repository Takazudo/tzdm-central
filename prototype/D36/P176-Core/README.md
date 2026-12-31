# P176-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one puff trace four pitches? Set ROOT 220 Hz, BORE unity and LEAK 1 s. Pulse PUFF and follow OUT. Widen BORE to 1.3 during the row. All peaks move up 30 percent while their order persists.

Choose Compact at 6 HP to save 3 HP. Follow successive arrivals through a change of bore. Start at ROOT, then pinch between BORE and LEAK in the right finger column. Find LEAK 27 mm below the centre of BORE. Try Play for two independent hands. Set ROOT at the top. Move BORE with the right hand, keeping the other hand on LEAK, 24 mm below the centre of BORE. The low rail takes the leads outside both arcs. Keep for one-trigger rising gestures.

## Try to reject the choice

With all leads hanging, sweep BORE to both ends while operating LEAK. Reject a snag, hidden legend or unintended change. At unity require 220,275,330,440 Hz and 120 ms total onset spread. Reject reversed peaks or a faster tail when only bore changes.

[Image assessment](../review.md#p176-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Follow successive arrivals through a change of bore. Start at ROOT, then pinch between BORE and LEAK in the right finger column. Find LEAK 27 mm below the centre of BORE.

Try BORE with ROOT, BORE with LEAK. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPUFF · 0.584895 / 0.1.

Patch left to right below the hands. PUFF → IN → OUT. Drop leads vertically. Vertical leads cover 52.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set ROOT at the top. Move BORE with the right hand, keeping the other hand on LEAK, 24 mm below the centre of BORE. The low rail takes the leads outside both arcs.

Try BORE with ROOT, BORE with LEAK. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEAK / sBORE · 4.619689 / 0.1.

Patch left to right below the hands. PUFF → IN → OUT. Drop leads vertically. Vertical leads cover 32.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P176-Core.md) · [All 170 fitted instances](../../C36/P176-Core.csv) · [BOM](../../C36/P176-Core-bom.md)

Parsed circuit digest `8a82f8cfc923f1a504bce09f91b954825520e32e974a50d0553bd62da9739751`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iPUFF | tipPUFF | PUFF | Excite the body on a rising edge | 5.2, 104 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sBORE | partsBORE | BORE | Scale neck radius by 0.7…1.3 | 6, 51 | 39.32, 51 |
| kLEAK | partkLEAK | LEAK | Shorten amplitude T60 from 3 to 0.1 s | 20.9, 78 | 22.32, 75 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEAK / neighbour · 0.1 / 0.05 | iPUFF / neighbour · 0.2 / 0.05 |
| body | iIN / iPUFF · 0.3 / 0.1 | iPUFF / support · 0.35 / 0.05 |
| drape | kLEAK / oOUT · 15.290873 / 0.1 | iIN / kLEAK · 22.001751 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iPUFF PUFF / iIN IN · 5.3744 / 0.05 | sBORE BORE / kLEAK LEAK · 10.0952 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLEAK / sBORE · 9.625576 / 0.1 | kLEAK / sBORE · 9.769689 / 0.1 |
| plug | iIN / iPUFF · 0.584895 / 0.1 | iIN / iPUFF · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / iPUFF · 0.584895 / 0.1 | kLEAK / sBORE · 4.619689 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iPUFF / M3-2 · 9.5 / 0.05 |
| span | sBORE / kROOT · 55.456358 / 0 | sBORE / kROOT · 49.970055 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPUFF · 4.0 / 13.68 | column · iIN / iPUFF · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPUFF · 4.0 / 13.68 | column · iIN / iPUFF · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPUFF · 4.0 / 13.68 | adjacent · kROOT / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kROOT / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.5523 / 0.05 |
