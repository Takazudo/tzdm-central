# P231-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a faint drone survive a louder passing hit? Send a 440 Hz drone with a brief 1.3 kHz burst to IN. Monitor OUT. Start at BASE unity, one rank and 100 ms FALL. Choose ODD and 100 ms GLIDE. Retune the input slightly. Keep the lowest persistent line under one finger while opening ranks.

Choose Compact at 8 HP. It saves 2 HP. Keep KEEP with BASE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put KEEP with BASE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, keep the lowest persistent line under one finger while opening ranks. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p231-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep KEEP with BASE between the left cable exits and the setup column. Follow the thumb vertically.

Try KEEP with BASE. Release the grip to read the marks. Closest simultaneous clearance in mm is iPICK / sKEEP · 0.3 / 0.1.

Patch top to bottom at left. IN → PICK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put KEEP with BASE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try KEEP with BASE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBASE / sKEEP · 1.55 / 0.1.

Patch left to right below the hands. IN → PICK → OUT. Drop leads vertically. Vertical leads cover 20.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P231-B.md) · [All 178 fitted instances](../../C47/P231-B.csv) · [BOM](../../C47/P231-B-bom.md)

Parsed circuit digest `48f3bf41938c65e31221c33784fd8023121cd31f01ab3955c5baf1c563cf4412`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.6, 107 |
| iPICK | tipPICK | PICK | Commit stable ranks on rise | 5.45, 64.0 | 25.25, 107 |
| kBASE | partkBASE | BASE | Transpose tracks | 31.05, 21 | 9.2, 32 |
| sKEEP | partsKEEP | KEEP | Open more ranks | 16.25, 49 | 25.25, 43 |
| kFALL | partkFALL | FALL | Extend lost track decay | 31.05, 47 | 41.3, 60 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.9, 107 |
| kGLIDE | partkGLIDE | GLIDE | Smooth frequency | 31.05, 73 | 9.2, 78 |
| tODD | swODD.panel | ODD · ALL · ODD | Restrict rank set | 31.05, 99 | 41.3, 26 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.25 / 0.05 | kBASE / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iIN / iPICK · 45.0 / 13.68 | — |
| drape | iIN / sKEEP · 3.3 / 0.1 | iIN / kGLIDE · 18.222594 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tODD ALL / tODD ODD · 0.6559 / 0.05 | tODD ALL / tODD ODD · 0.6559 / 0.05 |
| legend | tODD ALL / tODD · 0.1725 / 0.05 | tODD ALL / tODD · 0.1725 / 0.05 |
| motion | kFALL / sKEEP · 5.45 / 0.1 | kBASE / sKEEP · 6.7 / 0.1 |
| plug | iPICK / sKEEP · 2.45 / 0.1 | iIN / iPICK · 9.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iPICK / sKEEP · 0.3 / 0.1 | kBASE / sKEEP · 1.55 / 0.1 |
| screw | kBASE / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sKEEP / kBASE · 59.28783 / 0 | sKEEP / kBASE · 74.232078 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -9.0281 / 0.1 | column · iIN / iPICK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -7.1551 / 0.1 | column · iIN / iPICK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -5.3188 / 0.1 | reach · kBASE / sKEEP · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFALL / sKEEP · -3.4827 / 0.1 | reach · kBASE / sKEEP · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFALL / sKEEP · -1.5876 / 0.1 | reach · kBASE / sKEEP · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kBASE / sKEEP · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.7437 / 0.05 |
