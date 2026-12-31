# P185-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the pitch bend only at a crest? Set TUNE 220 Hz, NOTE zero, CURVE .2, BREAK .5 and LIFE 1 s. Send a burst into IN and follow OUT. Set MASS for .1 and raise PUSH to +5 V. Clamp gap to 0…1 after subtracting .05 per volt. Heavier contact rotates less at the same displacement.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold CURVE with the thumb and roll TUNE or MASS along the right column. Try Play for two independent hands. Put the right hand on CURVE. Reach across to TUNE above the fan of leads. Set MASS separately before returning to the stroke. Reserve for pressure-controlled grazing on quiet material.

## Try to reject the choice

With all leads hanging, sweep CURVE to both ends while operating MASS. Reject a snag, hidden legend or unintended change. At .45 crest require .02 rad total for a frozen step and no transfer at zero push. Reject excess energy.

[Image assessment](../review.md#p185-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold CURVE with the thumb and roll TUNE or MASS along the right column.

Try CURVE with TUNE, CURVE with MASS. Release the grip to read the marks. Closest simultaneous clearance in mm is kBREAK / sCURVE · 0.25 / 0.1.

Patch top to bottom at left. IN → NOTE → PUSH → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on CURVE. Reach across to TUNE above the fan of leads. Set MASS separately before returning to the stroke.

Try CURVE with TUNE, CURVE with MASS. Release the grip to read the marks. Closest simultaneous clearance in mm is kMASS / sCURVE · 2.90869 / 0.1.

Patch left to right below the hands. IN → NOTE → PUSH → OUT. Drop leads vertically. Vertical leads cover 39.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P185-B.md) · [All 192 fitted instances](../../C37/P185-B.csv) · [BOM](../../C37/P185-B-bom.md)

Parsed circuit digest `b01dbf4eb976d3bcf6a989612e728c1c061a2199eb564cbc40ebc65c74495698`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 5.45, 49.0 | 18.567, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sCURVE | partsCURVE | CURVE | Increase maximum shortening 0…25 percent | 21.27, 57 | 44.5, 53 |
| kBREAK | partkBREAK | BREAK | Set contact gap 0.1…0.9 | 36.02, 47.0 | 27.5, 74 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kMASS | partkMASS | MASS | Reduce rotation coefficient 0.5…0.1 | 36.02, 103.0 | 27.5, 34 |
| iPUSH | tipPUSH | PUSH | Lower gap by up to 0.25 at +5 V | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBREAK / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iNOTE · 30.0 / 13.68 | — |
| drape | iIN / sCURVE · 8.32 / 0.1 | iPUSH / kBREAK · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCURVE CURVE / iPUSH PUSH · 3.762 / 0.05 | iPUSH PUSH / iNOTE NOTE · 6.3604 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBREAK / sCURVE · 5.4 / 0.1 | kMASS / sCURVE · 8.05869 / 0.1 |
| plug | iNOTE / sCURVE · 7.47 / 0.1 | iNOTE / iPUSH · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBREAK / sCURVE · 0.25 / 0.1 | kMASS / sCURVE · 2.90869 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCURVE / kMASS · 41.999008 / 0 | sCURVE / kTUNE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBREAK / sCURVE · -9.6506 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBREAK / sCURVE · -7.9907 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBREAK / sCURVE · -6.3634 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBREAK / sCURVE · -4.7361 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBREAK / sCURVE · -3.0567 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kBREAK / sCURVE · -1.3839 / 0.1 | adjacent · kLIFE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLIFE / neighbour · -0.4745 / 0.05 |
