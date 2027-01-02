# P172-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single partial survive a heavy load? Set TUNE 220 Hz, TIME 2 s and LOAD halfway. Send TRIG to excite OUT. Set SIZE .25, hold POS at −2.5 V. Average loss weights at clipped x=.25 and x+SIZE=.5. The broad shoe straddles the node.

Choose Compact at 9 HP to save 1 HP. Move the footprint without losing the plate reference. Start at TUNE, then pinch between LOAD and SIZE in the left finger column. Find SIZE 18 mm above the centre of LOAD. Try Play for two independent hands. Set TUNE at the top. Move LOAD with the left hand, keeping the other hand on SIZE, 15 mm above the centre of LOAD. The low rail takes the leads outside both arcs. Keep when modulation must blur narrow nodes.

## Try to reject the choice

With all leads hanging, sweep LOAD to both ends while operating SIZE. Reject a snag, hidden legend or unintended change. Reject if second-mode extra rate is outside 6±.02 per second or fails to double with SIZE zero.

[Image assessment](../review.md#p172-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Move the footprint without losing the plate reference. Start at TUNE, then pinch between LOAD and SIZE in the left finger column. Find SIZE 18 mm above the centre of LOAD.

Try LOAD with TUNE, LOAD with SIZE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSIZE / sLOAD · 0.504166 / 0.1.

Patch top to bottom at right. IN → TRIG → POS → OUT. Drop leads vertically. Vertical leads cover 23.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set TUNE at the top. Move LOAD with the left hand, keeping the other hand on SIZE, 15 mm above the centre of LOAD. The low rail takes the leads outside both arcs.

Try LOAD with TUNE, LOAD with SIZE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSIZE / sLOAD · 2.5 / 0.1.

Patch left to right below the hands. IN → TRIG → POS → OUT. Drop leads vertically. Vertical leads cover 41.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P172-A.md) · [All 185 fitted instances](../../C35/P172-A.csv) · [BOM](../../C35/P172-A-bom.md)

Parsed circuit digest `7ff4b6c4304acf162d1dc2295708a9d207eb33fbb6a9fb8e5e7b629296de50f1`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 39.87, 49.0 | 18.567, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sLOAD | partsLOAD | LOAD | Slide weight over 0…1 plate width | 24.05, 59 | 6.0, 51 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 41.0, 53 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| iPOS | tipPOS | POS | Offset position by ±0.5 width | 39.87, 79.0 | 31.933, 108 |
| kSIZE | partkSIZE | SIZE | Add second footprint 0…0.25 width away | 9.3, 41 | 23.0, 36 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSIZE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 30.0 / 13.68 | — |
| drape | iIN / sLOAD · 8.32 / 0.1 | iIN / sLOAD · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOAD LOAD / iPOS POS · 5.7116 / 0.05 | iTRIG TRIG / iPOS POS · 7.7418 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSIZE / sLOAD · 5.654166 / 0.1 | kSIZE / sLOAD · 7.65 / 0.1 |
| plug | iTRIG / sLOAD · 7.47 / 0.1 | iPOS / iTRIG · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSIZE / sLOAD · 0.504166 / 0.1 | kSIZE / sLOAD · 2.5 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kTUNE / M3-1 · 5.0 / 0.05 |
| span | sLOAD / kTUNE · 47.814993 / 0 | sLOAD / kTUNE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sLOAD · -8.92513 / 0.1 | column · iIN / iPOS · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sLOAD · -7.433637 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sLOAD · -5.911242 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sLOAD · -4.356221 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSIZE / sLOAD · -2.730904 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSIZE / sLOAD · -1.09871 / 0.1 | adjacent · kTIME / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kTIME / neighbour · -0.4745 / 0.05 |
