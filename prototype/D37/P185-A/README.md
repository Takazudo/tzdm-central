# P185-A · 10 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the pitch bend only at a crest? Set TUNE 220 Hz, NOTE zero, CURVE .2, BREAK .5 and LIFE 1 s. Send a burst into IN and follow OUT. Set CURVE .125 and add SHAPE +5 V. Monitor EDGE. Clip curvature to .25 and route jaw displacement before summation.

Choose Compact at 10 HP to save 1 HP. Set grazing onset independently of the curvature. Start at TUNE, then pinch between CURVE and BREAK in the right finger column. Find BREAK 24 mm below the centre of CURVE. Try Play for two independent hands. Set TUNE at the top. Move CURVE with the right hand, keeping the other hand on BREAK, 12 mm above the centre of CURVE. The low rail takes the leads outside both arcs. Keep to inspect the grazed component alone.

## Try to reject the choice

With all leads hanging, sweep CURVE to both ends while operating BREAK. Reject a snag, hidden legend or unintended change. At .9 crest require .96 length fraction and a jaw contribution. Reject a jaw response to a fresh subthreshold burst.

[Image assessment](../review.md#p185-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 10 HP · 50.5 × 128.5 mm

Set grazing onset independently of the curvature. Start at TUNE, then pinch between CURVE and BREAK in the right finger column. Find BREAK 24 mm below the centre of CURVE.

Try CURVE with TUNE, CURVE with BREAK. Release the grip to read the marks. Closest simultaneous clearance in mm is kTUNE / sCURVE · 0.504166 / 0.1.

Patch top to bottom at left. IN → NOTE → SHAPE → OUT → EDGE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set TUNE at the top. Move CURVE with the right hand, keeping the other hand on BREAK, 12 mm above the centre of CURVE. The low rail takes the leads outside both arcs.

Try CURVE with TUNE, CURVE with BREAK. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iNOTE · 1.27 / 0.1.

Patch left to right below the hands. IN → NOTE → SHAPE → OUT → EDGE. Drop leads vertically. Vertical leads cover 44.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P185-A.md) · [All 193 fitted instances](../../C37/P185-A.csv) · [BOM](../../C37/P185-A-bom.md)

Parsed circuit digest `b7bf7beabceaa40260c3348be05459f1999f6650849ff5406cd213f42668bcdf`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 5.45, 41.5 | 16.47, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 41.2, 19 | 9.5, 20 |
| sCURVE | partsCURVE | CURVE | Increase maximum shortening 0…25 percent | 26.45, 37 | 49.48, 64 |
| kBREAK | partkBREAK | BREAK | Set contact gap 0.1…0.9 | 41.2, 61 | 32.48, 52 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 41.2, 103 | 9.5, 82 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iSHAPE | tipSHAPE | SHAPE | Offset shortening by ±0.125 | 5.45, 64.0 | 27.74, 108 |
| oEDGE | partoEDGE | EDGE | Isolated secondary motion | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBREAK / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iNOTE · 22.5 / 13.68 | — |
| drape | iIN / sCURVE · 13.5 / 0.1 | iIN / kLIFE · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCURVE CURVE / iSHAPE SHAPE · 4.7644 / 0.05 | iSHAPE SHAPE / iNOTE NOTE · 3.2816 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTUNE / sCURVE · 5.654166 / 0.1 | kBREAK / sCURVE · 7.65 / 0.1 |
| plug | iIN / iNOTE · 12.5 / 0.1 | iIN / iNOTE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTUNE / sCURVE · 0.504166 / 0.1 | iIN / iNOTE · 1.27 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCURVE / kBREAK · 63.069999 / 0 | sCURVE / kTUNE · 33.52299 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sCURVE · -9.352036 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sCURVE · -8.043469 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sCURVE · -6.697421 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sCURVE · -5.316297 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTUNE / sCURVE · -3.868672 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sCURVE · -2.412228 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTUNE / sCURVE · -0.98036 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLIFE / neighbour · -0.3527 / 0.05 |
