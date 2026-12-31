# P179-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a reed keep speaking below its starting pressure? Hold GATE high, ROOT 220 Hz, REED .6, DRAG 1 s. Monitor OUT. Sweep AIR to .7 then back through .5 slowly. The valve still speaks at .5 on descent.

Choose Compact at 6 HP to save 3 HP. Keep the trip point accessible on either breath. Start at ROOT, then pinch between AIR and REED in the right finger column. Find REED 6 mm above the centre of AIR. Try Play for two independent hands. Set ROOT at the top. Move AIR with the right hand, keeping the other hand on REED, 37 mm below the centre of AIR. The low rail takes the leads outside both arcs. Keep to articulate phrases with one sustained gate.

## Try to reject the choice

With all leads hanging, sweep AIR to both ends while operating REED. Reject a snag, hidden legend or unintended change. Reject speaking at .5 from rest or persistence below .45 settled. With GATE low require passive decay after closure.

[Image assessment](../review.md#p179-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Keep the trip point accessible on either breath. Start at ROOT, then pinch between AIR and REED in the right finger column. Find REED 6 mm above the centre of AIR.

Try AIR with ROOT, AIR with REED. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / sAIR · 0.4 / 0.1.

Patch left to right below the hands. IN → GATE → OUT. Drop leads vertically. Vertical leads cover 51.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set ROOT at the top. Move AIR with the right hand, keeping the other hand on REED, 37 mm below the centre of AIR. The low rail takes the leads outside both arcs.

Try AIR with ROOT, AIR with REED. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / kROOT · 7.0 / 0.1.

Patch left to right below the hands. IN → GATE → OUT. Drop leads vertically. Vertical leads cover 32.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P179-Core.md) · [All 175 fitted instances](../../C36/P179-Core.csv) · [BOM](../../C36/P179-Core-bom.md)

Parsed circuit digest `2ae20cb7feb40118ace1892b3043ed6e7bc3b497def28c65e201757207ebed3a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iGATE | tipGATE | GATE | Supply bellows pressure while high | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sAIR | partsAIR | AIR | Set commanded pressure 0…1 | 6, 66 | 39.32, 38 |
| kREED | partkREED | REED | Raise speaking threshold 0.4…0.8 | 20.9, 60 | 22.32, 75 |
| kDRAG | partkDRAG | DRAG | Shorten amplitude T60 from 3 to 0.1 s | 20.9, 81 | 9.5, 45 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iGATE / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kDRAG / oOUT · 12.328309 / 0.1 | iGATE / kREED · 22.001751 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iGATE GATE · 3.68 / 0.05 | oOUT OUT / iGATE GATE · 11.34 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDRAG / sAIR · 5.55 / 0.1 | kDRAG / kROOT · 13.0 / 0.1 |
| plug | iGATE / iIN · 0.584895 / 0.1 | iGATE / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRAG / sAIR · 0.4 / 0.1 | kDRAG / kROOT · 7.0 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sAIR / kROOT · 40.991622 / 0 | sAIR / kREED · 50.054004 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iGATE / iIN · 4.0 / 13.68 | column · iGATE / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iGATE / iIN · 4.0 / 13.68 | column · iGATE / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iGATE / iIN · 4.0 / 13.68 | adjacent · kDRAG / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRAG / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDRAG / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRAG / neighbour · -0.5523 / 0.05 |
