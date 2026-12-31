# P185-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the pitch bend only at a crest? Set TUNE 220 Hz, NOTE zero, CURVE .2, BREAK .5 and LIFE 1 s. Send a burst into IN and follow OUT. Compare positive .9 and negative −.9 crests. Only the positive side reaches the jaw.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold CURVE with the thumb and roll TUNE or LIFE along the right column. Try Play for two independent hands. Put the right hand on CURVE. Reach across to TUNE above the fan of leads. Set LIFE separately before returning to the stroke. Keep for a pitch arch within each cycle.

## Try to reject the choice

With all leads hanging, sweep CURVE to both ends while operating LIFE. Reject a snag, hidden legend or unintended change. Require positive ratio 1/.968 and negative ratio one. Reject increasing joint energy on any unforced substep.

[Image assessment](../review.md#p185-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold CURVE with the thumb and roll TUNE or LIFE along the right column.

Try CURVE with TUNE, CURVE with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBREAK / sCURVE · 0.4 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 51.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on CURVE. Reach across to TUNE above the fan of leads. Set LIFE separately before returning to the stroke.

Try CURVE with TUNE, CURVE with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBREAK / sCURVE · 3.4461 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 30.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P185-Core.md) · [All 172 fitted instances](../../C37/P185-Core.csv) · [BOM](../../C37/P185-Core-bom.md)

Parsed circuit digest `c5a58ac4b46b1d40b52574e8601d3555fe431e3644d21240b39b4942b5babdde`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 15.0, 108 | 22.66, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sCURVE | partsCURVE | CURVE | Increase maximum shortening 0…25 percent | 6, 50 | 39.32, 53 |
| kBREAK | partkBREAK | BREAK | Set contact gap 0.1…0.9 | 20.9, 49 | 22.32, 74 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBREAK / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iNOTE · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kLIFE / oOUT · 15.290873 / 0.1 | iNOTE / kBREAK · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iNOTE NOTE · 3.6008 / 0.05 | sCURVE CURVE / kBREAK BREAK · 8.0372 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBREAK / sCURVE · 5.55 / 0.1 | kBREAK / sCURVE · 8.5961 / 0.1 |
| plug | iIN / iNOTE · 0.584895 / 0.1 | iIN / iNOTE · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBREAK / sCURVE · 0.4 / 0.1 | kBREAK / sCURVE · 3.4461 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCURVE / kTUNE · 56.409132 / 0 | sCURVE / kTUNE · 48.278797 / 0 |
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
