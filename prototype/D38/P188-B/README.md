# P188-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can two microphones erase the same strike? Set SIZE 220 Hz, SPAN .25, NULL .25 and LIFE 2 s. Pulse STRK and follow OUT. Set SKEW 10 percent with SIGN at DIFF, then select SUM. Multiply the second pickup by 1.1 before choosing subtraction or addition.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold NULL with the thumb and roll SIZE or SKEW along the right column. Try Play for two independent hands. Put the right hand on NULL. Reach across to SIZE above the fan of leads. Set SKEW separately before returning to the stroke. Reserve for exposing sensitivity to unequal gains.

## Try to reject the choice

With all leads hanging, sweep NULL to both ends while operating SKEW. Reject a snag, hidden legend or unintended change. At coincident positions require −.045p then .945p. Reject a null that ignores mismatch.

[Image assessment](../review.md#p188-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold NULL with the thumb and roll SIZE or SKEW along the right column.

Try NULL with SIZE, NULL with SKEW. Release the grip to read the marks. Closest simultaneous clearance in mm is kLIFE / sNULL · 0.25 / 0.1.

Patch top to bottom at left. IN → STRK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on NULL. Reach across to SIZE above the fan of leads. Set SKEW separately before returning to the stroke.

Try NULL with SIZE, NULL with SKEW. Release the grip to read the marks. Closest simultaneous clearance in mm is kSKEW / kSPAN · 1.697716 / 0.1.

Patch left to right below the hands. IN → STRK → OUT. Drop leads vertically. Vertical leads cover 21.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P188-B.md) · [All 183 fitted instances](../../C38/P188-B.csv) · [BOM](../../C38/P188-B-bom.md)

Parsed circuit digest `5da918402919ecb6642151f27ee7891b91e84e473e7c43a77faf1dada375c844`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTRK | tipSTRK | STRK | Excite the body on a rising edge | 5.45, 64.0 | 25.25, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 36.02, 19.0 | 9.5, 20 |
| sNULL | partsNULL | NULL | Set second pickup position 0…1 | 21.27, 57 | 44.5, 53 |
| kSPAN | partkSPAN | SPAN | Move first pickup over 0…1 | 36.02, 40.0 | 27.5, 74 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 61.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tSIGN | swSIGN.panel | SIGN · DIFF · SUM | Choose differential or summed pickup | 36.02, 82.0 | 27.5, 34 |
| kSKEW | partkSKEW | SKEW | Add 0…10 percent second pickup sensitivity | 36.02, 103.0 | 9.5, 82 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLIFE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTRK · 45.0 / 13.68 | — |
| drape | iIN / sNULL · 8.32 / 0.1 | iIN / kSKEW · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSIGN DIFF / tSIGN SIGN · 0.7025 / 0.05 | tSIGN DIFF / tSIGN SIGN · 0.7025 / 0.05 |
| legend | tSIGN SUM / tSIGN · 0.16475 / 0.05 | tSIGN SUM / tSIGN · 0.16475 / 0.05 |
| motion | kLIFE / sNULL · 5.4 / 0.1 | kSKEW / kSPAN · 7.697716 / 0.1 |
| plug | iSTRK / sNULL · 7.47 / 0.1 | iIN / iSTRK · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLIFE / sNULL · 0.25 / 0.1 | kSKEW / kSPAN · 1.697716 / 0.1 |
| screw | kSIZE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sNULL / kSKEW · 41.999008 / 0 | sNULL / kSIZE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLIFE / sNULL · -9.6506 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLIFE / sNULL · -7.9907 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLIFE / sNULL · -6.3634 / 0.1 | reach · kSKEW / kSPAN · -6.024853 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLIFE / sNULL · -4.7361 / 0.1 | reach · kSKEW / kSPAN · -4.645591 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLIFE / sNULL · -3.0567 / 0.1 | reach · kSKEW / kSPAN · -3.132047 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLIFE / sNULL · -1.3839 / 0.1 | reach · kSKEW / kSPAN · -1.55819 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLIFE / neighbour · -0.4745 / 0.05 |
