# P185-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the pitch bend only at a crest? Set TUNE 220 Hz, NOTE zero, CURVE .2, BREAK .5 and LIFE 1 s. Send a burst into IN and follow OUT. Compare positive .9 and negative −.9 crests. Only the positive side reaches the jaw.

Choose Compact at 6 HP to save 3 HP. Set grazing onset independently of the curvature. Start at TUNE, then pinch between CURVE and BREAK in the left finger column. Find BREAK 9 mm below the centre of CURVE. Try Play for two independent hands. Set TUNE at the top. Move CURVE with the left hand, keeping the other hand on BREAK, 24 mm below the centre of CURVE. The low rail takes the leads outside both arcs. Keep for a pitch arch within each cycle.

## Try to reject the choice

With all leads hanging, sweep CURVE to both ends while operating BREAK. Reject a snag, hidden legend or unintended change. Require positive ratio 1/.968 and negative ratio one. Reject increasing joint energy on any unforced substep.

[Image assessment](../review.md#p185-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Set grazing onset independently of the curvature. Start at TUNE, then pinch between CURVE and BREAK in the left finger column. Find BREAK 9 mm below the centre of CURVE.

Try CURVE with TUNE, CURVE with BREAK. Release the grip to read the marks. Closest simultaneous clearance in mm is kBREAK / sCURVE · 0.4 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 51.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set TUNE at the top. Move CURVE with the left hand, keeping the other hand on BREAK, 24 mm below the centre of CURVE. The low rail takes the leads outside both arcs.

Try CURVE with TUNE, CURVE with BREAK. Release the grip to read the marks. Closest simultaneous clearance in mm is kBREAK / sCURVE · 4.619689 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 30.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P185-Core.md) · [All 172 fitted instances](../../C37/P185-Core.csv) · [BOM](../../C37/P185-Core-bom.md)

Parsed circuit digest `3e8d0aa0ad1128475ff43c2595e9da6e23da64b56b9dd8ce8791320ad49b0208`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 15.0, 108 | 22.66, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sCURVE | partsCURVE | CURVE | Increase maximum shortening 0…25 percent | 24.0, 51 | 6.0, 51 |
| kBREAK | partkBREAK | BREAK | Set contact gap 0.1…0.9 | 9.1, 60 | 23.0, 75 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 81 | 35.82, 45 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBREAK / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iNOTE · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kLIFE · 12.328309 / 0.1 | iNOTE / kBREAK · 22.001751 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iNOTE NOTE · 3.6008 / 0.05 | sCURVE CURVE / kBREAK BREAK · 9.0088 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBREAK / sCURVE · 5.55 / 0.1 | kBREAK / sCURVE · 9.769689 / 0.1 |
| plug | iIN / iNOTE · 0.584895 / 0.1 | iIN / iNOTE · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBREAK / sCURVE · 0.4 / 0.1 | kBREAK / sCURVE · 4.619689 / 0.1 |
| screw | kTUNE / M3-1 · 7.539095 / 0.05 | kTUNE / M3-1 · 5.0 / 0.05 |
| span | sCURVE / kTUNE · 55.456358 / 0 | sCURVE / kTUNE · 49.970055 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iNOTE · 4.0 / 13.68 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iNOTE · 4.0 / 13.68 | column · iIN / iNOTE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iNOTE · 4.0 / 13.68 | adjacent · kLIFE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLIFE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLIFE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLIFE / neighbour · -0.5523 / 0.05 |
