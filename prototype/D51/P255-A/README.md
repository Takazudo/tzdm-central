# P255-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a drawn envelope keep its flat top as I pull its timing forward? Set LEN four, CURVE full and WARP one. Clock at 2 Hz and mark 0, 3, 3 and 1 V on successive ticks. Reset during the flat top and check SLOPE. Blend the curve without disturbing the timing stroke.

Choose Compact at 8 HP. It saves 7 HP. Keep WARP with CURVE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put WARP with CURVE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, blend the curve without disturbing the timing stroke. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p255-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep WARP with CURVE between the left cable exits and the setup column. Follow the thumb vertically.

Try WARP with CURVE. Release the grip to read the marks. Closest simultaneous clearance in mm is iRST / sWARP · 0.3 / 0.1.

Patch top to bottom at left. IN → MARK → CLK → RST → CV → END → SLOPE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Put WARP with CURVE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try WARP with CURVE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iRST · 0.783 / 0.1.

Patch left to right below the hands. IN → MARK → CLK → RST → CV → END → SLOPE. Drop leads vertically. Vertical leads cover 45.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P255-A.md) · [All 177 fitted instances](../../C51/P255-A.csv) · [BOM](../../C51/P255-A-bom.md)

Parsed circuit digest `35ace34c91704fdab86d9dc6a9fc944ee4ddebc0ca2193f21ed84b155d278b86`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Read landmark voltage | 5.45, 19.0 | 5.55, 107 |
| iMARK | tipMARK | MARK | Commit current value | 5.45, 34.0 | 16.333, 107 |
| iCLK | tipCLK | CLK | Advance unit interval | 5.45, 49.0 | 27.117, 107 |
| kLEN | partkLEN | LEN | Set loop length | 31.05, 88 | 66.6, 59 |
| sWARP | partsWARP | WARP | Redistribute time | 16.25, 79 | 37.9, 46 |
| kCURVE | partkCURVE | CURVE | Blend toward cubic | 31.05, 32 | 9.2, 32 |
| oCV | partoCV | CV | Interpolated trajectory | 5.45, 79.0 | 48.683, 107 |
| oEND | partoEND | END | End of pass | 5.45, 94.0 | 59.467, 107 |
| iRST | tipRST | RST | Home read phase | 5.45, 64.0 | 37.9, 107 |
| oSLOPE | partoSLOPE | SLOPE | Signed rate | 5.45, 109.0 | 70.25, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCURVE / neighbour · 0.25 / 0.05 | kCURVE / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iMARK · 15.0 / 13.68 | — |
| drape | iCLK / sWARP · 3.3 / 0.1 | kLEN / oSLOPE · 37.138576 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWARP WARP / oSLOPE SLOPE · 0.6332 / 0.05 | oSLOPE SLOPE / oEND END · 3.8278 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kLEN / sWARP · 5.45 / 0.1 | kCURVE / sWARP · 19.35 / 0.1 |
| plug | iRST / sWARP · 2.45 / 0.1 | iCLK / iRST · 0.783 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRST / sWARP · 0.3 / 0.1 | iCLK / iRST · 0.783 / 0.1 |
| screw | oSLOPE / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sWARP / kCURVE · 41.014826 / 0 | sWARP / kCURVE · 64.021317 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 64.7 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWARP · -7.1551 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWARP · -5.3188 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWARP · -3.4827 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLEN / sWARP · -1.5876 / 0.1 | column · iCLK / iMARK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kCURVE / neighbour · -0.4069 / 0.05 |
