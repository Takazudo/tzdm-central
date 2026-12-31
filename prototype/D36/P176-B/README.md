# P176-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one puff trace four pitches? Set ROOT 220 Hz, BORE unity and LEAK 1 s. Pulse PUFF and follow OUT. Set GAP 100 ms and raise VENT at 150 ms. Vent clears the queue and stored pressures before accepting more air.

Choose Compact at 9 HP to save 1 HP. Follow successive arrivals through a change of bore. Start at ROOT, then pinch between BORE and GAP in the right finger column. Find GAP 22 mm below the centre of BORE. Try Play for two independent hands. Set ROOT at the top. Move BORE with the right hand, keeping the other hand on GAP, 2 mm above the centre of BORE. The low rail takes the leads outside both arcs. Keep as a breath-length cutoff.

## Try to reject the choice

With all leads hanging, sweep BORE to both ends while operating GAP. Reject a snag, hidden legend or unintended change. Reject an onset at 200 ms or a tail after the vent. With the vent low require 300 ms to cavity four.

[Image assessment](../review.md#p176-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Follow successive arrivals through a change of bore. Start at ROOT, then pinch between BORE and GAP in the right finger column. Find GAP 22 mm below the centre of BORE.

Try BORE with ROOT, BORE with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is kGAP / sBORE · 1.721128 / 0.1.

Patch top to bottom at left. PUFF → IN → VENT → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move BORE with the right hand, keeping the other hand on GAP, 2 mm above the centre of BORE. The low rail takes the leads outside both arcs.

Try BORE with ROOT, BORE with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is kGAP / sBORE · 2.5 / 0.1.

Patch left to right below the hands. PUFF → IN → VENT → OUT. Drop leads vertically. Vertical leads cover 38.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P176-B.md) · [All 181 fitted instances](../../C36/P176-B.csv) · [BOM](../../C36/P176-B-bom.md)

Parsed circuit digest `deecb787740cfc363e085dbddfa5af16b397233563a8f7a16bece7f6c0c8c686`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iPUFF | tipPUFF | PUFF | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sBORE | partsBORE | BORE | Scale neck radius by 0.7…1.3 | 21.27, 81 | 44.5, 38 |
| kLEAK | partkLEAK | LEAK | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 41 | 9.5, 53 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kGAP | partkGAP | GAP | Space arrivals by 10…100 ms | 36.02, 103 | 27.5, 36 |
| iVENT | tipVENT | VENT | Empty and inhibit cavities | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAP / neighbour · 0.3 / 0.05 | iPUFF / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iPUFF / support · 0.35 / 0.05 |
| column | iIN / iPUFF · 30.0 / 13.68 | — |
| drape | iIN / sBORE · 8.32 / 0.1 | iPUFF / kLEAK · 44.167835 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBORE BORE / oOUT OUT · 3.8232 / 0.05 | oOUT OUT / iVENT VENT · 7.1246 / 0.05 |
| legend | iPUFF PUFF / iPUFF · 0.6404 / 0.05 | iVENT VENT / iVENT · 0.6044 / 0.05 |
| motion | kGAP / sBORE · 6.871128 / 0.1 | kGAP / sBORE · 7.65 / 0.1 |
| plug | iVENT / sBORE · 7.47 / 0.1 | iIN / iVENT · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGAP / sBORE · 1.721128 / 0.1 | kGAP / sBORE · 2.5 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iPUFF / M3-2 · 9.5 / 0.05 |
| span | sBORE / kROOT · 26.354434 / 0 | sBORE / kROOT · 56.7241 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sBORE · -6.188611 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sBORE · -5.122714 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAP / sBORE · -3.92802 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kGAP / neighbour · -2.8438 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kGAP / neighbour · -1.7849 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kGAP / neighbour · -0.7301 / 0.05 | adjacent · kLEAK / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEAK / neighbour · -0.4745 / 0.05 |
