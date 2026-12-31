# P179-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a reed keep speaking below its starting pressure? Hold GATE high, ROOT 220 Hz, REED .6, DRAG 1 s. Monitor OUT. Sweep AIR to .7 then back through .5 slowly. The valve still speaks at .5 on descent.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold AIR with the thumb and roll ROOT or DRAG along the right column. Try Play for two independent hands. Put the right hand on AIR. Reach across to ROOT above the fan of leads. Set DRAG separately before returning to the stroke. Keep to articulate phrases with one sustained gate.

## Try to reject the choice

With all leads hanging, sweep AIR to both ends while operating DRAG. Reject a snag, hidden legend or unintended change. Reject speaking at .5 from rest or persistence below .45 settled. With GATE low require passive decay after closure.

[Image assessment](../review.md#p179-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold AIR with the thumb and roll ROOT or DRAG along the right column.

Try AIR with ROOT, AIR with DRAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kREED / sAIR · 0.4 / 0.1.

Patch left to right below the hands. IN → GATE → OUT. Drop leads vertically. Vertical leads cover 51.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on AIR. Reach across to ROOT above the fan of leads. Set DRAG separately before returning to the stroke.

Try AIR with ROOT, AIR with DRAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kREED / sAIR · 3.4461 / 0.1.

Patch left to right below the hands. IN → GATE → OUT. Drop leads vertically. Vertical leads cover 32.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P179-Core.md) · [All 175 fitted instances](../../C36/P179-Core.csv) · [BOM](../../C36/P179-Core-bom.md)

Parsed circuit digest `b03a34c1a3214c8e3fd35649048f44152d0b0245efc29bcf83a458d56b7fea10`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iGATE | tipGATE | GATE | Supply bellows pressure while high | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sAIR | partsAIR | AIR | Set commanded pressure 0…1 | 6, 50 | 39.32, 53 |
| kREED | partkREED | REED | Raise speaking threshold 0.4…0.8 | 20.9, 49 | 22.32, 74 |
| kDRAG | partkDRAG | DRAG | Shorten amplitude T60 from 3 to 0.1 s | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iGATE / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kDRAG / oOUT · 15.290873 / 0.1 | iGATE / kREED · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iGATE GATE · 3.68 / 0.05 | sAIR AIR / kREED REED · 11.3336 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kREED / sAIR · 5.55 / 0.1 | kREED / sAIR · 8.5961 / 0.1 |
| plug | iGATE / iIN · 0.584895 / 0.1 | iGATE / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kREED / sAIR · 0.4 / 0.1 | kREED / sAIR · 3.4461 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sAIR / kROOT · 56.409132 / 0 | sAIR / kROOT · 48.278797 / 0 |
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
