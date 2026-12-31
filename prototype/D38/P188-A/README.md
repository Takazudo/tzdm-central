# P188-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can two microphones erase the same strike? Set SIZE 220 Hz, SPAN .25, NULL .25 and LIFE 2 s. Pulse STRK and follow OUT. At matched positions add +5 V NULLV and record SUM too. Clamp the shifted position. Route .45 times the sum independently of the difference.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold NULL with the thumb and roll SIZE or LIFE along the right column. Try Play for two independent hands. Put the right hand on NULL. Reach across to SIZE above the fan of leads. Set LIFE separately before returning to the stroke. Prefer for simultaneous common and differential pickup.

## Try to reject the choice

With all leads hanging, sweep NULL to both ends while operating LIFE. Reject a snag, hidden legend or unintended change. At .25 and .75 reject second-mode leakage into SUM or missing first-mode energy.

[Image assessment](../review.md#p188-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold NULL with the thumb and roll SIZE or LIFE along the right column.

Try NULL with SIZE, NULL with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPAN / sNULL · 0.25 / 0.1.

Patch top to bottom at left. IN → STRK → NULLV → OUT → SUM. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on NULL. Reach across to SIZE above the fan of leads. Set LIFE separately before returning to the stroke.

Try NULL with SIZE, NULL with LIFE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iSTRK · 1.27 / 0.1.

Patch left to right below the hands. IN → STRK → NULLV → OUT → SUM. Drop leads vertically. Vertical leads cover 46.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P188-A.md) · [All 194 fitted instances](../../C38/P188-A.csv) · [BOM](../../C38/P188-A-bom.md)

Parsed circuit digest `81f51e531b0111d07f07b0eaf9b8e98df5a7a8ba86deabd6933decc5ecbe449e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTRK | tipSTRK | STRK | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 36.02, 19.0 | 9.5, 20 |
| sNULL | partsNULL | NULL | Set second pickup position 0…1 | 21.27, 57 | 49.48, 53 |
| kSPAN | partkSPAN | SPAN | Move first pickup over 0…1 | 36.02, 61.0 | 32.48, 74 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iNULLV | tipNULLV | NULLV | Offset second position by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oSUM | partoSUM | SUM | Common reading before subtraction | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLIFE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTRK · 22.5 / 13.68 | — |
| drape | iIN / sNULL · 8.32 / 0.1 | iNULLV / kSPAN · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sNULL NULL / oOUT OUT · 4.044 / 0.05 | iSTRK STRK / iNULLV NULLV · 3.6236 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iNULLV NULLV / iNULLV · 0.6044 / 0.05 |
| motion | kSPAN / sNULL · 5.4 / 0.1 | kSPAN / sNULL · 8.5961 / 0.1 |
| plug | iNULLV / sNULL · 7.47 / 0.1 | iIN / iSTRK · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPAN / sNULL · 0.25 / 0.1 | iIN / iSTRK · 1.27 / 0.1 |
| screw | kSIZE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sNULL / kLIFE · 41.999008 / 0 | sNULL / kSIZE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sNULL · -9.6506 / 0.1 | column · iIN / iNULLV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sNULL · -7.9907 / 0.1 | column · iIN / iNULLV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sNULL · -6.3634 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sNULL · -4.7361 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPAN / sNULL · -3.0567 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sNULL · -1.3839 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSTRK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLIFE / neighbour · -0.3527 / 0.05 |
