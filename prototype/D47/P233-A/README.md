# P233-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a breath trigger texture while a pitched tone of equal level stays quiet? Alternate a sine and noise at 0.2 normalized RMS into IN. Pulse TRIG after each. Start divisor 1, GRAIN 50 ms and COLOR 3 kHz. Patch HOLD during noise and observe FLAT through the following sine. Match brightness to the length of the next classified grain.

Choose Compact at 8 HP. It saves 3 HP. Keep GRAIN with COLOR between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put GRAIN with COLOR across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, match brightness to the length of the next classified grain. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p233-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep GRAIN with COLOR between the left cable exits and the setup column. Follow the thumb vertically.

Try GRAIN with COLOR. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sGRAIN · 0.3 / 0.1.

Patch top to bottom at left. IN → TRIG → HOLD → OUT → FLAT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put GRAIN with COLOR across the centre stroke. Approach from the side and let leads fall below both wrists.

Try GRAIN with COLOR. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLD / iTRIG · 1.07 / 0.1.

Patch left to right below the hands. IN → TRIG → HOLD → OUT → FLAT. Drop leads vertically. Vertical leads cover 44.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P233-A.md) · [All 186 fitted instances](../../C47/P233-A.csv) · [BOM](../../C47/P233-A-bom.md)

Parsed circuit digest `d5d5f1055cefa94079b90e44ddefd9b0f8bf7add9339ad5dca191b34474b0ec9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.6, 107 |
| iTRIG | tipTRIG | TRIG | Launch classified grain | 5.45, 41.5 | 16.67, 107 |
| kRATE | partkRATE | RATE | Noise refresh divisor | 31.05, 88 | 46.28, 60 |
| sGRAIN | partsGRAIN | GRAIN | Extend burst | 16.25, 34 | 27.74, 52 |
| kCOLOR | partkCOLOR | COLOR | Open noise pole | 31.05, 32 | 9.2, 32 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.81, 107 |
| iHOLD | tipHOLD | HOLD | Latch classification | 5.45, 64.0 | 27.74, 107 |
| oFLAT | partoFLAT | FLAT | Latched flatness | 5.45, 109.0 | 49.88, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCOLOR / neighbour · 0.25 / 0.05 | kCOLOR / neighbour · 0.2 / 0.05 |
| body | iHOLD / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iHOLD / iTRIG · 22.5 / 13.68 | — |
| drape | iIN / sGRAIN · 3.3 / 0.1 | iHOLD / sGRAIN · 32.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGRAIN GRAIN / iHOLD HOLD · 0.6476 / 0.05 | iTRIG TRIG / iHOLD HOLD · 4.367 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kCOLOR / sGRAIN · 5.45 / 0.1 | kRATE / sGRAIN · 9.19 / 0.1 |
| plug | iIN / sGRAIN · 2.45 / 0.1 | iHOLD / iTRIG · 1.07 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sGRAIN · 0.3 / 0.1 | iHOLD / iTRIG · 1.07 / 0.1 |
| screw | oFLAT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sGRAIN / kCOLOR · 82.271109 / 0 | sGRAIN / kCOLOR · 65.171692 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.28 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kCOLOR / sGRAIN · -9.0281 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kCOLOR / sGRAIN · -7.1551 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kCOLOR / sGRAIN · -5.3188 / 0.1 | column · iHOLD / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kCOLOR / sGRAIN · -3.4827 / 0.1 | column · iHOLD / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kCOLOR / sGRAIN · -1.5876 / 0.1 | column · iHOLD / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHOLD / iTRIG · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOLD / iTRIG · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kCOLOR / neighbour · -0.6258 / 0.05 |
