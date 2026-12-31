# P231-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a faint drone survive a louder passing hit? Send a 440 Hz drone with a brief 1.3 kHz burst to IN. Monitor OUT. Start at BASE unity, one rank and 100 ms FALL. Patch HOLD high as PICK arrives and route COUNT to a filter. Keep the lowest persistent line under one finger while opening ranks.

Choose Compact at 8 HP. It saves 3 HP. Keep KEEP with BASE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put KEEP with BASE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, keep the lowest persistent line under one finger while opening ranks. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p231-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep KEEP with BASE between the left cable exits and the setup column. Follow the thumb vertically.

Try KEEP with BASE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sKEEP · 0.3 / 0.1.

Patch top to bottom at left. HOLD → PICK → IN → OUT → COUNT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put KEEP with BASE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try KEEP with BASE. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLD / iPICK · 1.07 / 0.1.

Patch left to right below the hands. IN → PICK → HOLD → OUT → COUNT. Drop leads vertically. Vertical leads cover 44.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P231-A.md) · [All 186 fitted instances](../../C47/P231-A.csv) · [BOM](../../C47/P231-A-bom.md)

Parsed circuit digest `59cc98aa0b8a05d144b4927591be85b3adda8a740bc0aa93024b99a752551b9a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 64.0 | 5.6, 107 |
| iPICK | tipPICK | PICK | Commit stable ranks on rise | 5.45, 41.5 | 16.67, 107 |
| kBASE | partkBASE | BASE | Transpose tracks | 31.05, 32 | 9.2, 32 |
| sKEEP | partsKEEP | KEEP | Open more ranks | 16.25, 77 | 27.74, 43 |
| kFALL | partkFALL | FALL | Extend lost track decay | 31.05, 88 | 46.28, 60 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.81, 107 |
| iHOLD | tipHOLD | HOLD | Latch ranks while high | 5.45, 19.0 | 27.74, 107 |
| oCOUNT | partoCOUNT | COUNT | Report occupied ranks | 5.45, 109.0 | 49.88, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.25 / 0.05 | kBASE / neighbour · 0.2 / 0.05 |
| body | iHOLD / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iHOLD / iPICK · 22.5 / 13.68 | — |
| drape | iHOLD / sKEEP · 3.3 / 0.1 | kFALL / oCOUNT · 36.137671 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sKEEP KEEP / oCOUNT COUNT · 2.686 / 0.05 | oOUT OUT / oCOUNT COUNT · 3.6456 / 0.05 |
| legend | iHOLD HOLD / iHOLD · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kFALL / sKEEP · 5.45 / 0.1 | kBASE / sKEEP · 9.19 / 0.1 |
| plug | iIN / sKEEP · 2.45 / 0.1 | iHOLD / iPICK · 1.07 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sKEEP · 0.3 / 0.1 | iHOLD / iPICK · 1.07 / 0.1 |
| screw | oCOUNT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sKEEP / kBASE · 42.958864 / 0 | sKEEP / kBASE · 72.862886 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.28 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -9.0281 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -7.1551 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -5.3188 / 0.1 | column · iHOLD / iPICK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -3.4827 / 0.1 | column · iHOLD / iPICK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFALL / sKEEP · -1.5876 / 0.1 | column · iHOLD / iPICK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHOLD / iPICK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOLD / iPICK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.6258 / 0.05 |
