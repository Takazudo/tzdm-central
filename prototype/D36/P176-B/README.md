# P176-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one puff trace four pitches? Set ROOT 220 Hz, BORE unity and LEAK 1 s. Pulse PUFF and follow OUT. Set GAP 100 ms and raise VENT at 150 ms. Vent clears the queue and stored pressures before accepting more air.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold BORE with the thumb and roll ROOT or GAP along the right column. Try Play for two independent hands. Put the right hand on BORE. Reach across to ROOT above the fan of leads. Set GAP separately before returning to the stroke. Keep as a breath-length cutoff.

## Try to reject the choice

With all leads hanging, sweep BORE to both ends while operating GAP. Reject a snag, hidden legend or unintended change. Reject an onset at 200 ms or a tail after the vent. With the vent low require 300 ms to cavity four.

[Image assessment](../review.md#p176-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold BORE with the thumb and roll ROOT or GAP along the right column.

Try BORE with ROOT, BORE with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEAK / sBORE · 0.25 / 0.1.

Patch top to bottom at left. PUFF → IN → VENT → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on BORE. Reach across to ROOT above the fan of leads. Set GAP separately before returning to the stroke.

Try BORE with ROOT, BORE with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iVENT · 3.366 / 0.1.

Patch left to right below the hands. PUFF → IN → VENT → OUT. Drop leads vertically. Vertical leads cover 38.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P176-B.md) · [All 181 fitted instances](../../C36/P176-B.csv) · [BOM](../../C36/P176-B-bom.md)

Parsed circuit digest `a06953bdd34090ebf716211a132c4257862c9e6f82cb093c7aa5507838af8a8f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iPUFF | tipPUFF | PUFF | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sBORE | partsBORE | BORE | Scale neck radius by 0.7…1.3 | 21.27, 57 | 44.5, 53 |
| kLEAK | partkLEAK | LEAK | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 61.0 | 27.5, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kGAP | partkGAP | GAP | Space arrivals by 10…100 ms | 36.02, 103.0 | 9.5, 50 |
| iVENT | tipVENT | VENT | Empty and inhibit cavities | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAP / neighbour · 0.3 / 0.05 | iPUFF / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iPUFF / support · 0.35 / 0.05 |
| column | iIN / iPUFF · 30.0 / 13.68 | — |
| drape | iIN / sBORE · 8.32 / 0.1 | iVENT / kLEAK · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBORE BORE / iVENT VENT · 3.726 / 0.05 | oOUT OUT / iVENT VENT · 7.1246 / 0.05 |
| legend | iPUFF PUFF / iPUFF · 0.6404 / 0.05 | iVENT VENT / iVENT · 0.6044 / 0.05 |
| motion | kLEAK / sBORE · 5.4 / 0.1 | kLEAK / sBORE · 8.5961 / 0.1 |
| plug | iIN / sBORE · 7.47 / 0.1 | iIN / iVENT · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLEAK / sBORE · 0.25 / 0.1 | iIN / iVENT · 3.366 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iPUFF / M3-2 · 9.5 / 0.05 |
| span | sBORE / kGAP · 41.999008 / 0 | sBORE / kROOT · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLEAK / sBORE · -9.6506 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEAK / sBORE · -7.9907 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEAK / sBORE · -6.3634 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEAK / sBORE · -4.7361 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLEAK / sBORE · -3.0567 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLEAK / sBORE · -1.3839 / 0.1 | adjacent · kGAP / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kGAP / neighbour · -0.4745 / 0.05 |
