# P233-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a breath trigger texture while a pitched tone of equal level stays quiet? Alternate a sine and noise at 0.2 normalized RMS into IN. Pulse TRIG after each. Start divisor 1, GRAIN 50 ms and COLOR 3 kHz. Switch FIX to RUN with TILT at 6 dB. Match brightness to the length of the next classified grain.

Choose Compact at 8 HP. It saves 2 HP. Keep GRAIN with COLOR between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put GRAIN with COLOR across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, match brightness to the length of the next classified grain. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p233-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep GRAIN with COLOR between the left cable exits and the setup column. Follow the thumb vertically.

Try GRAIN with COLOR. Release the grip to read the marks. Closest simultaneous clearance in mm is iTRIG / sGRAIN · 0.3 / 0.1.

Patch top to bottom at left. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put GRAIN with COLOR across the centre stroke. Approach from the side and let leads fall below both wrists.

Try GRAIN with COLOR. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sGRAIN · 1.55 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 21.8% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P233-B.md) · [All 178 fitted instances](../../C47/P233-B.csv) · [BOM](../../C47/P233-B-bom.md)

Parsed circuit digest `01c8f4941bddad51ad88106595c281397db85d4aeb5574ba66f861a3fa73f6a9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.6, 107 |
| iTRIG | tipTRIG | TRIG | Launch classified grain | 5.45, 64.0 | 25.25, 107 |
| kRATE | partkRATE | RATE | Noise refresh divisor | 31.05, 47 | 41.3, 60 |
| sGRAIN | partsGRAIN | GRAIN | Extend burst | 16.25, 55 | 25.25, 52 |
| kCOLOR | partkCOLOR | COLOR | Open noise pole | 31.05, 21 | 9.2, 32 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.9, 107 |
| tSEED | swSEED.panel | SEED · FIX · RUN | Restart or continue sequence | 31.05, 73 | 9.2, 78 |
| kTILT | partkTILT | TILT | Increase high shelf | 31.05, 99 | 41.3, 26 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCOLOR / neighbour · 0.25 / 0.05 | kCOLOR / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iIN / iTRIG · 45.0 / 13.68 | — |
| drape | iIN / sGRAIN · 3.3 / 0.1 | iIN / tSEED · 19.549952 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSEED FIX / tSEED SEED · 0.7285 / 0.05 | tSEED FIX / tSEED SEED · 0.7285 / 0.05 |
| legend | tSEED RUN / tSEED · 0.16475 / 0.05 | tSEED RUN / tSEED · 0.16475 / 0.05 |
| motion | kRATE / sGRAIN · 5.45 / 0.1 | kRATE / sGRAIN · 6.7 / 0.1 |
| plug | iTRIG / sGRAIN · 2.45 / 0.1 | iIN / iTRIG · 9.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iTRIG / sGRAIN · 0.3 / 0.1 | kRATE / sGRAIN · 1.55 / 0.1 |
| screw | kCOLOR / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sGRAIN / kCOLOR · 53.574301 / 0 | sGRAIN / kCOLOR · 66.268036 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sGRAIN · -9.0281 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sGRAIN · -7.1551 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sGRAIN · -5.3188 / 0.1 | reach · kRATE / sGRAIN · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sGRAIN · -3.4827 / 0.1 | reach · kRATE / sGRAIN · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sGRAIN · -1.5876 / 0.1 | reach · kRATE / sGRAIN · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kRATE / sGRAIN · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCOLOR / neighbour · -0.7437 / 0.05 |
