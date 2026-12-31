# P177-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a vent shorten a tone without a trigger? Inject a short noise burst at IN. Set LEN 220 Hz, PITCH zero and LOSS 1 s. Listen to OUT. At sealed aperture select CLOSED and increase TRIM to four samples. OPEN retains positive return. CLOSED negates it for a half-frequency fundamental. Add trim after nominal end compensation.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold OPEN with the thumb and roll LEN or TRIM along the right column. Try Play for two independent hands. Put the right hand on OPEN. Reach across to LEN above the fan of leads. Set TRIM separately before returning to the stroke. Prefer for a register jump without changing the bore.

## Try to reject the choice

With all leads hanging, sweep OPEN to both ends while operating TRIM. Reject a snag, hidden legend or unintended change. Require 48000/(2×222.18) ≈108.02 Hz. Reject an unchanged sign or a second application of default correction.

[Image assessment](../review.md#p177-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold OPEN with the thumb and roll LEN or TRIM along the right column.

Try OPEN with LEN, OPEN with TRIM. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sOPEN · 0.25 / 0.1.

Patch top to bottom at left. IN → PITCH → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on OPEN. Reach across to LEN above the fan of leads. Set TRIM separately before returning to the stroke.

Try OPEN with LEN, OPEN with TRIM. Release the grip to read the marks. Closest simultaneous clearance in mm is kTRIM / sOPEN · 2.90869 / 0.1.

Patch left to right below the hands. IN → PITCH → OUT. Drop leads vertically. Vertical leads cover 17.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P177-B.md) · [All 177 fitted instances](../../C36/P177-B.csv) · [BOM](../../C36/P177-B-bom.md)

Parsed circuit digest `2fc6a097ff59cdacd05dc0708ce6cb0da1fde7e0da3750ce5090e9994acca6bd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 5.45, 64.0 | 25.25, 108 |
| kLEN | partkLEN | LEN | Shorten tube from 110 to 550 Hz sealed | 36.02, 19.0 | 9.5, 20 |
| sOPEN | partsOPEN | OPEN | Set shunt fraction 0…1 | 21.27, 57 | 44.5, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 47.0 | 27.5, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tEND | swEND.panel | END · OPEN · CLOSED | Choose reflection sign | 36.02, 75.0 | 9.5, 50 |
| kTRIM | partkTRIM | TRIM | Offset end correction by 0…4 samples | 36.02, 103.0 | 27.5, 34 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPITCH · 45.0 / 13.68 | — |
| drape | iIN / sOPEN · 8.32 / 0.1 | iPITCH / kLOSS · 23.074367 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tEND OPEN / tEND END · 0.64475 / 0.05 | tEND OPEN / tEND END · 0.64475 / 0.05 |
| legend | tEND OPEN / tEND · 0.11475 / 0.05 | tEND OPEN / tEND · 0.11475 / 0.05 |
| motion | kLOSS / sOPEN · 5.4 / 0.1 | kTRIM / sOPEN · 8.05869 / 0.1 |
| plug | iPITCH / sOPEN · 7.47 / 0.1 | iIN / iPITCH · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sOPEN · 0.25 / 0.1 | kTRIM / sOPEN · 2.90869 / 0.1 |
| screw | kLEN / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sOPEN / kTRIM · 41.999008 / 0 | sOPEN / kLEN · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sOPEN · -9.6506 / 0.1 | column · iIN / iPITCH · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sOPEN · -7.9907 / 0.1 | column · iIN / iPITCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sOPEN · -6.3634 / 0.1 | reach · kTRIM / sOPEN · -5.286521 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sOPEN · -4.7361 / 0.1 | reach · kTRIM / sOPEN · -3.727243 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sOPEN · -3.0567 / 0.1 | adjacent · kLEN / neighbour · -2.3857 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sOPEN · -1.3839 / 0.1 | adjacent · kLEN / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -0.4745 / 0.05 |
