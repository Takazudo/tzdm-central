# P188-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can two microphones erase the same strike? Set SIZE 220 Hz, SPAN .25, NULL .25 and LIFE 2 s. Pulse STRK and follow OUT. Move NULL to .75 after a matched strike. The first and third remain nulled while the second survives.

Choose Compact at 6 HP to save 3 HP. Match the two positions before breaking the null. Start at SIZE, then pinch between NULL and SPAN in the left finger column. Find SPAN 12 mm above the centre of NULL. Try Play for two independent hands. Set SIZE at the top. Move NULL with the left hand, keeping the other hand on SPAN, 15 mm above the centre of NULL. The low rail takes the leads outside both arcs. Keep to isolate a single symmetry class.

## Try to reject the choice

With all leads hanging, sweep NULL to both ends while operating SPAN. Reject a snag, hidden legend or unintended change. Require zero for all modes when matched. Reject residual above 10⁻⁶ for odd modes or second gain below .89 before averaging.

[Image assessment](../review.md#p188-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Match the two positions before breaking the null. Start at SIZE, then pinch between NULL and SPAN in the left finger column. Find SPAN 12 mm above the centre of NULL.

Try NULL with SIZE, NULL with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPAN / sNULL · 0.4 / 0.1.

Patch left to right below the hands. IN → STRK → OUT. Drop leads vertically. Vertical leads cover 50.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set SIZE at the top. Move NULL with the left hand, keeping the other hand on SPAN, 15 mm above the centre of NULL. The low rail takes the leads outside both arcs.

Try NULL with SIZE, NULL with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPAN / sNULL · 2.5 / 0.1.

Patch left to right below the hands. IN → STRK → OUT. Drop leads vertically. Vertical leads cover 30.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P188-Core.md) · [All 175 fitted instances](../../C38/P188-Core.csv) · [BOM](../../C38/P188-Core-bom.md)

Parsed circuit digest `af4ffea931f750faf38eba464d93f9db24b939b7813da7b4d7007638ec720d17`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iSTRK | tipSTRK | STRK | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 9.1, 19 | 35.82, 20 |
| sNULL | partsNULL | NULL | Set second pickup position 0…1 | 24.0, 51 | 6.0, 51 |
| kSPAN | partkSPAN | SPAN | Move first pickup over 0…1 | 9.1, 39 | 23.0, 36 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 81 | 35.82, 53 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLIFE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iSTRK · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kLIFE · 12.328309 / 0.1 | iIN / sNULL · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iSTRK STRK · 3.7412 / 0.05 | oOUT OUT / iSTRK STRK · 11.4012 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSPAN / sNULL · 5.55 / 0.1 | kSPAN / sNULL · 7.65 / 0.1 |
| plug | iIN / iSTRK · 0.584895 / 0.1 | iIN / iSTRK · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPAN / sNULL · 0.4 / 0.1 | kSPAN / sNULL · 2.5 / 0.1 |
| screw | kSIZE / M3-1 · 7.539095 / 0.05 | kSIZE / M3-1 · 5.0 / 0.05 |
| span | sNULL / kSIZE · 55.456358 / 0 | sNULL / kSIZE · 49.970055 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTRK · 4.0 / 13.68 | column · iIN / iSTRK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTRK · 4.0 / 13.68 | column · iIN / iSTRK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTRK · 4.0 / 13.68 | reach · kSPAN / sNULL · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kSPAN / sNULL · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLIFE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLIFE / neighbour · -0.5523 / 0.05 |
