# P176-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one puff trace four pitches? Set ROOT 220 Hz, BORE unity and LEAK 1 s. Pulse PUFF and follow OUT. Clock STEP at 30 ms spacing after PUFF and monitor END. First STEP cancels automatic timing before advancing one cavity. PUFF resets to the first cavity before a simultaneous STEP.

Choose Compact at 9 HP to save 2 HP. Follow successive arrivals through a change of bore. Start at ROOT, then pinch between BORE and LEAK in the left finger column. Find LEAK 11 mm above the centre of BORE. Try Play for two independent hands. Set ROOT at the top. Move BORE with the left hand, keeping the other hand on LEAK, 15 mm above the centre of BORE. The low rail takes the leads outside both arcs. Reserve for a manually interrupted row.

## Try to reject the choice

With all leads hanging, sweep BORE to both ends while operating LEAK. Reject a snag, hidden legend or unintended change. At 30,60,90 ms step to cavities 2,3,4. Reject early END or a fifth step wrapping without PUFF. Use first STEP before the automatic deadline.

[Image assessment](../review.md#p176-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Follow successive arrivals through a change of bore. Start at ROOT, then pinch between BORE and LEAK in the left finger column. Find LEAK 11 mm above the centre of BORE.

Try BORE with ROOT, BORE with LEAK. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEAK / sBORE · 0.25 / 0.1.

Patch top to bottom at right. PUFF → IN → STEP → OUT → END. Drop leads vertically. Vertical leads cover 22.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move BORE with the left hand, keeping the other hand on LEAK, 15 mm above the centre of BORE. The low rail takes the leads outside both arcs.

Try BORE with ROOT, BORE with LEAK. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPUFF · 1.27 / 0.1.

Patch left to right below the hands. PUFF → IN → STEP → OUT → END. Drop leads vertically. Vertical leads cover 44.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P176-A.md) · [All 185 fitted instances](../../C36/P176-A.csv) · [BOM](../../C36/P176-A-bom.md)

Parsed circuit digest `ce4ea65c4d5d1e50c654ced30c849aa25a7decda88e63deeecc70da24849b6c9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iPUFF | tipPUFF | PUFF | Excite the body on a rising edge | 39.87, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sBORE | partsBORE | BORE | Scale neck radius by 0.7…1.3 | 24.05, 59 | 6.0, 51 |
| kLEAK | partkLEAK | LEAK | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 48 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iSTEP | tipSTEP | STEP | Advance one pulse manually | 39.87, 64.0 | 27.74, 108 |
| oEND | partoEND | END | Fourth cavity alone | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEAK / neighbour · 0.3 / 0.05 | iPUFF / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iPUFF / support · 0.35 / 0.05 |
| column | iIN / iPUFF · 22.5 / 13.68 | — |
| drape | iIN / sBORE · 8.32 / 0.1 | iPUFF / sBORE · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBORE BORE / oOUT OUT · 3.8736 / 0.05 | oOUT OUT / iSTEP STEP · 5.4392 / 0.05 |
| legend | iPUFF PUFF / iPUFF · 0.6404 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLEAK / sBORE · 5.4 / 0.1 | kLEAK / sBORE · 7.65 / 0.1 |
| plug | iSTEP / sBORE · 7.47 / 0.1 | iIN / iPUFF · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLEAK / sBORE · 0.25 / 0.1 | iIN / iPUFF · 1.27 / 0.1 |
| screw | iPUFF / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sBORE / kROOT · 47.814993 / 0 | sBORE / kROOT · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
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
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLEAK / sBORE · -1.3839 / 0.1 | column · iIN / iPUFF · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iPUFF · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
