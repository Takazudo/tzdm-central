# P178-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can air pass between differently tuned jars? Set BASE 220 Hz, DEC 2 s and DIFF 10 Hz. Send TAP to the near jar and monitor OUT. Set LINK zero and apply a +5 V step to BACK while turning FAR halfway. Add 0.5 normalized drive to the far axis through the control scan, then reopen LINK.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold LINK with the thumb and roll BASE or FAR along the right column. Try Play for two independent hands. Put the right hand on LINK. Reach across to BASE above the fan of leads. Set FAR separately before returning to the stroke. Reserve for slow pressure pushes independent of TAP.

## Try to reject the choice

With all leads hanging, sweep LINK to both ends while operating FAR. Reject a snag, hidden legend or unintended change. With the neck shut require zero near pressure. Reject any rear response at full attenuation or failure to transfer on reopening.

[Image assessment](../review.md#p178-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold LINK with the thumb and roll BASE or FAR along the right column.

Try LINK with BASE, LINK with FAR. Release the grip to read the marks. Closest simultaneous clearance in mm is kDIFF / sLINK · 0.25 / 0.1.

Patch top to bottom at left. IN → TAP → BACK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on LINK. Reach across to BASE above the fan of leads. Set FAR separately before returning to the stroke.

Try LINK with BASE, LINK with FAR. Release the grip to read the marks. Closest simultaneous clearance in mm is kFAR / sLINK · 2.90869 / 0.1.

Patch left to right below the hands. IN → TAP → BACK → OUT. Drop leads vertically. Vertical leads cover 39.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P178-B.md) · [All 192 fitted instances](../../C36/P178-B.csv) · [BOM](../../C36/P178-B-bom.md)

Parsed circuit digest `b9c47323967b1bfd43b09e56c202b789079f390803e978730341e6ed5cc3ad5d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTAP | tipTAP | TAP | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sLINK | partsLINK | LINK | Set neck coupling 0…30 Hz | 21.27, 57 | 44.5, 53 |
| kDIFF | partkDIFF | DIFF | Offset far pitch by −50…50 Hz | 36.02, 47.0 | 27.5, 74 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iBACK | tipBACK | BACK | Inject signed rear pressure ±5 V | 5.45, 79.0 | 31.933, 108 |
| kFAR | partkFAR | FAR | Attenuate rear drive from unity to zero | 36.02, 103.0 | 27.5, 34 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iBACK / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iBACK / iTAP · 30.0 / 13.68 | — |
| drape | iIN / sLINK · 8.32 / 0.1 | iBACK / kDIFF · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLINK LINK / iBACK BACK · 3.7476 / 0.05 | oOUT OUT / iBACK BACK · 6.9878 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDIFF / sLINK · 5.4 / 0.1 | kFAR / sLINK · 8.05869 / 0.1 |
| plug | iTAP / sLINK · 7.47 / 0.1 | iBACK / iTAP · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDIFF / sLINK · 0.25 / 0.1 | kFAR / sLINK · 2.90869 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sLINK / kFAR · 41.999008 / 0 | sLINK / kBASE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -9.6506 / 0.1 | column · iBACK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -7.9907 / 0.1 | column · iBACK / iTAP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -6.3634 / 0.1 | column · iBACK / iTAP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -4.7361 / 0.1 | column · iBACK / iTAP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDIFF / sLINK · -3.0567 / 0.1 | column · iBACK / iTAP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
