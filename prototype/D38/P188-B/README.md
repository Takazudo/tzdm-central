# P188-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can two microphones erase the same strike? Set SIZE 220 Hz, SPAN .25, NULL .25 and LIFE 2 s. Pulse STRK and follow OUT. Set SKEW 10 percent with SIGN at DIFF, then select SUM. Multiply the second pickup by 1.1 before choosing subtraction or addition.

Choose Compact at 9 HP to save 1 HP. Match the two positions before breaking the null. Start at SIZE, then pinch between NULL and SKEW in the right finger column. Find SKEW 6 mm below the centre of NULL. Try Play for two independent hands. Set SIZE at the top. Move NULL with the right hand, keeping the other hand on SKEW, 31 mm below the centre of NULL. The low rail takes the leads outside both arcs. Reserve for exposing sensitivity to unequal gains.

## Try to reject the choice

With all leads hanging, sweep NULL to both ends while operating SKEW. Reject a snag, hidden legend or unintended change. At coincident positions require −.045p then .945p. Reject a null that ignores mismatch.

[Image assessment](../review.md#p188-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Match the two positions before breaking the null. Start at SIZE, then pinch between NULL and SKEW in the right finger column. Find SKEW 6 mm below the centre of NULL.

Try NULL with SIZE, NULL with SKEW. Release the grip to read the marks. Closest simultaneous clearance in mm is kSKEW / sNULL · 0.25 / 0.1.

Patch top to bottom at left. IN → STRK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set SIZE at the top. Move NULL with the right hand, keeping the other hand on SKEW, 31 mm below the centre of NULL. The low rail takes the leads outside both arcs.

Try NULL with SIZE, NULL with SKEW. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPAN / tSIGN · 2.3 / 0.1.

Patch left to right below the hands. IN → STRK → OUT. Drop leads vertically. Vertical leads cover 21.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P188-B.md) · [All 183 fitted instances](../../C38/P188-B.csv) · [BOM](../../C38/P188-B-bom.md)

Parsed circuit digest `73e258951b0c14f2bc433c2cb663ee6ea993eea91953d4455f6a717566d38e83`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTRK | tipSTRK | STRK | Excite the body on a rising edge | 5.45, 64.0 | 25.25, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 36.02, 27 | 9.5, 20 |
| sNULL | partsNULL | NULL | Set second pickup position 0…1 | 21.27, 59 | 44.5, 51 |
| kSPAN | partkSPAN | SPAN | Move first pickup over 0…1 | 36.02, 46 | 9.5, 45 |
| kLIFE | partkLIFE | LIFE | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 84 | 27.5, 32 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tSIGN | swSIGN.panel | SIGN · DIFF · SUM | Choose differential or summed pickup | 36.02, 103 | 9.5, 64 |
| kSKEW | partkSKEW | SKEW | Add 0…10 percent second pickup sensitivity | 36.02, 65 | 27.5, 82 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLIFE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTRK · 45.0 / 13.68 | — |
| drape | iIN / sNULL · 8.32 / 0.1 | iSTRK / kSKEW · 15.097174 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSIGN DIFF / tSIGN SIGN · 0.7025 / 0.05 | tSIGN DIFF / tSIGN SIGN · 0.7025 / 0.05 |
| legend | tSIGN SUM / tSIGN · 0.16475 / 0.05 | tSIGN SUM / tSIGN · 0.16475 / 0.05 |
| motion | kSKEW / sNULL · 5.4 / 0.1 | kLIFE / sNULL · 8.05869 / 0.1 |
| plug | iSTRK / sNULL · 7.47 / 0.1 | iIN / iSTRK · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSKEW / sNULL · 0.25 / 0.1 | kSPAN / tSIGN · 2.3 / 0.1 |
| screw | oOUT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sNULL / kSIZE · 55.501263 / 0 | sNULL / kSIZE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sNULL · -9.6506 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sNULL · -7.9907 / 0.1 | column · iIN / iSTRK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sNULL · -6.3634 / 0.1 | reach · kLIFE / sNULL · -5.286521 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sNULL · -4.7361 / 0.1 | reach · kLIFE / sNULL · -3.727243 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSKEW / sNULL · -3.0567 / 0.1 | adjacent · kSIZE / neighbour · -2.3857 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sNULL · -1.3839 / 0.1 | adjacent · kSIZE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kSIZE / neighbour · -0.4745 / 0.05 |
