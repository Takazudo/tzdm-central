# P255-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a drawn envelope keep its flat top as I pull its timing forward? Set LEN four, CURVE full and WARP one. Clock at 2 Hz and mark 0, 3, 3 and 1 V on successive ticks. Choose REV and maximum BIAS. Blend the curve without disturbing the timing stroke.

Choose Compact at 8 HP. It saves 3 HP. Keep WARP with CURVE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put WARP with CURVE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, blend the curve without disturbing the timing stroke. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p255-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep WARP with CURVE between the left cable exits and the setup column. Follow the thumb vertically.

Try WARP with CURVE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBIAS / sWARP · 0.3 / 0.1.

Patch top to bottom at left. IN → MARK → CLK → CV → END. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put WARP with CURVE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try WARP with CURVE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iMARK · 1.095 / 0.1.

Patch left to right below the hands. IN → MARK → CLK → CV → END. Drop leads vertically. Vertical leads cover 42.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P255-B.md) · [All 164 fitted instances](../../C51/P255-B.csv) · [BOM](../../C51/P255-B-bom.md)

Parsed circuit digest `1c2789ca23e3e20c57a7a47be7f7add221c7ebb11e2f6310578a0122e5b3acef`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Read landmark voltage | 5.45, 19.0 | 5.55, 107 |
| iMARK | tipMARK | MARK | Commit current value | 5.45, 41.5 | 16.645, 107 |
| iCLK | tipCLK | CLK | Advance unit interval | 5.45, 64.0 | 27.74, 107 |
| kLEN | partkLEN | LEN | Set loop length | 31.05, 47 | 46.28, 59 |
| sWARP | partsWARP | WARP | Redistribute time | 16.25, 85 | 27.74, 46 |
| kCURVE | partkCURVE | CURVE | Blend toward cubic | 31.05, 21 | 9.2, 32 |
| oCV | partoCV | CV | Interpolated trajectory | 5.45, 86.5 | 38.835, 107 |
| oEND | partoEND | END | End of pass | 5.45, 109.0 | 49.93, 107 |
| kBIAS | partkBIAS | BIAS | Move interior points | 31.05, 73 | 9.2, 78 |
| tREV | swREV.panel | REV · FWD · REV | Invert read direction | 31.05, 99 | 46.28, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBIAS / neighbour · 0.25 / 0.05 | kBIAS / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iMARK · 22.5 / 13.68 | — |
| drape | iCLK / sWARP · 3.3 / 0.1 | iIN / kBIAS · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREV FWD / tREV REV · 0.62675 / 0.05 | tREV FWD / tREV REV · 0.62675 / 0.05 |
| legend | tREV FWD / tREV · 0.10485 / 0.05 | tREV FWD / tREV · 0.10485 / 0.05 |
| motion | kBIAS / sWARP · 5.45 / 0.1 | kCURVE / sWARP · 9.19 / 0.1 |
| plug | oCV / sWARP · 2.45 / 0.1 | iCLK / iMARK · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBIAS / sWARP · 0.3 / 0.1 | iCLK / iMARK · 1.095 / 0.1 |
| screw | kCURVE / M3-1 · 6.0 / 0.05 | tREV / M3-1 · 10.3 / 0.05 |
| span | sWARP / kCURVE · 24.379888 / 0 | sWARP / kCURVE · 70.369174 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sWARP · -9.0281 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sWARP · -7.1551 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sWARP · -5.3188 / 0.1 | column · iCLK / iMARK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sWARP · -3.4827 / 0.1 | column · iCLK / iMARK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBIAS / sWARP · -1.5876 / 0.1 | column · iCLK / iMARK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iMARK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBIAS / neighbour · -0.6258 / 0.05 |
