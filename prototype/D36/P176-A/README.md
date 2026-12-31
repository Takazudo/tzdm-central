# P176-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one puff trace four pitches? Set ROOT 220 Hz, BORE unity and LEAK 1 s. Pulse PUFF and follow OUT. Clock STEP at 30 ms spacing after PUFF and monitor END. First STEP cancels automatic timing before advancing one cavity. PUFF resets to the first cavity before a simultaneous STEP.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold BORE with the thumb and roll ROOT or LEAK along the right column. Try Play for two independent hands. Put the right hand on BORE. Reach across to ROOT above the fan of leads. Set LEAK separately before returning to the stroke. Reserve for a manually interrupted row.

## Try to reject the choice

With all leads hanging, sweep BORE to both ends while operating LEAK. Reject a snag, hidden legend or unintended change. At 30,60,90 ms step to cavities 2,3,4. Reject early END or a fifth step wrapping without PUFF. Use first STEP before the automatic deadline.

[Image assessment](../review.md#p176-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold BORE with the thumb and roll ROOT or LEAK along the right column.

Try BORE with ROOT, BORE with LEAK. Release the grip to read the marks. Closest simultaneous clearance in mm is iSTEP / sBORE · 5.32 / 0.1.

Patch top to bottom at left. PUFF → IN → STEP → OUT → END. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on BORE. Reach across to ROOT above the fan of leads. Set LEAK separately before returning to the stroke.

Try BORE with ROOT, BORE with LEAK. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPUFF · 1.27 / 0.1.

Patch left to right below the hands. PUFF → IN → STEP → OUT → END. Drop leads vertically. Vertical leads cover 44.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P176-A.md) · [All 185 fitted instances](../../C36/P176-A.csv) · [BOM](../../C36/P176-A-bom.md)

Parsed circuit digest `0551baa3c794d333bcd645a804252b7a07f1a22fbb2c450e437632b261bd3234`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iPUFF | tipPUFF | PUFF | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sBORE | partsBORE | BORE | Scale neck radius by 0.7…1.3 | 21.27, 57 | 49.48, 53 |
| kLEAK | partkLEAK | LEAK | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iSTEP | tipSTEP | STEP | Advance one pulse manually | 5.45, 64.0 | 27.74, 108 |
| oEND | partoEND | END | Fourth cavity alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEAK / neighbour · 0.3 / 0.05 | iPUFF / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iPUFF / support · 0.35 / 0.05 |
| column | iIN / iPUFF · 22.5 / 13.68 | — |
| drape | iIN / sBORE · 8.32 / 0.1 | iSTEP / kLEAK · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBORE BORE / oOUT OUT · 3.8232 / 0.05 | oOUT OUT / iSTEP STEP · 5.4392 / 0.05 |
| legend | iPUFF PUFF / iPUFF · 0.6404 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kROOT / sBORE · 17.763189 / 0.1 | kLEAK / sBORE · 8.5961 / 0.1 |
| plug | iSTEP / sBORE · 7.47 / 0.1 | iIN / iPUFF · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iSTEP / sBORE · 5.32 / 0.1 | iIN / iPUFF · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iPUFF / M3-2 · 9.5 / 0.05 |
| span | sBORE / kLEAK · 41.999008 / 0 | sBORE / kROOT · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEAK / neighbour · -5.9424 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEAK / neighbour · -4.8959 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEAK / neighbour · -3.8698 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEAK / neighbour · -2.8438 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kLEAK / neighbour · -1.7849 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEAK / neighbour · -0.7301 / 0.05 | column · iIN / iPUFF · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iPUFF · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
