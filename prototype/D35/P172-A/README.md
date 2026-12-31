# P172-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single partial survive a heavy load? Set TUNE 220 Hz, TIME 2 s and LOAD halfway. Send TRIG to excite OUT. Set SIZE .25, hold POS at −2.5 V. Average loss weights at clipped x=.25 and x+SIZE=.5. The broad shoe straddles the node.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold LOAD with the thumb and roll TUNE or SIZE along the right column. Try Play for two independent hands. Put the right hand on LOAD. Reach across to TUNE above the fan of leads. Set SIZE separately before returning to the stroke. Keep when modulation must blur narrow nodes.

## Try to reject the choice

With all leads hanging, sweep LOAD to both ends while operating SIZE. Reject a snag, hidden legend or unintended change. Reject if second-mode extra rate is outside 6±.02 per second or fails to double with SIZE zero.

[Image assessment](../review.md#p172-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold LOAD with the thumb and roll TUNE or SIZE along the right column.

Try LOAD with TUNE, LOAD with SIZE. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / sLOAD · 0.25 / 0.1.

Patch top to bottom at left. IN → TRIG → POS → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on LOAD. Reach across to TUNE above the fan of leads. Set SIZE separately before returning to the stroke.

Try LOAD with TUNE, LOAD with SIZE. Release the grip to read the marks. Closest simultaneous clearance in mm is iPOS / iTRIG · 3.366 / 0.1.

Patch left to right below the hands. IN → TRIG → POS → OUT. Drop leads vertically. Vertical leads cover 41.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P172-A.md) · [All 185 fitted instances](../../C35/P172-A.csv) · [BOM](../../C35/P172-A-bom.md)

Parsed circuit digest `d83f73f16070bca88799790be553435e6fb7bd9f9a2e13709558826e6a455e4b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sLOAD | partsLOAD | LOAD | Slide weight over 0…1 plate width | 21.27, 57 | 44.5, 53 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 61.0 | 27.5, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iPOS | tipPOS | POS | Offset position by ±0.5 width | 5.45, 79.0 | 31.933, 108 |
| kSIZE | partkSIZE | SIZE | Add second footprint 0…0.25 width away | 36.02, 103.0 | 9.5, 50 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSIZE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 30.0 / 13.68 | — |
| drape | iIN / sLOAD · 8.32 / 0.1 | iPOS / kTIME · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOAD LOAD / iPOS POS · 3.828 / 0.05 | iTRIG TRIG / iPOS POS · 7.7418 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTIME / sLOAD · 5.4 / 0.1 | kTIME / sLOAD · 8.5961 / 0.1 |
| plug | iTRIG / sLOAD · 7.47 / 0.1 | iPOS / iTRIG · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTIME / sLOAD · 0.25 / 0.1 | iPOS / iTRIG · 3.366 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sLOAD / kSIZE · 41.999008 / 0 | sLOAD / kTUNE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sLOAD · -9.6506 / 0.1 | column · iIN / iPOS · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sLOAD · -7.9907 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sLOAD · -6.3634 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sLOAD · -4.7361 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTIME / sLOAD · -3.0567 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sLOAD · -1.3839 / 0.1 | adjacent · kSIZE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kSIZE / neighbour · -0.4745 / 0.05 |
