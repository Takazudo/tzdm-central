# P234-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Does the bass disappear at the right moment when the third harmonic drops out? Send 440, 660 and 880 Hz to IN. Hold GATE high, RANGE 110 Hz, VOTE three and SLEW 20 ms. Compare TONE to CV through a calibrated oscillator. Drop the 660 Hz component while leaving the gate high. Move the search floor and support threshold together during a dropout.

Choose Compact at 8 HP. It saves 2 HP. Keep VOTE with RANGE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put VOTE with RANGE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, move the search floor and support threshold together during a dropout. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p234-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep VOTE with RANGE between the left cable exits and the setup column. Follow the thumb vertically.

Try VOTE with RANGE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sVOTE · 0.3 / 0.1.

Patch top to bottom at left. GATE → IN → TONE → CV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put VOTE with RANGE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try VOTE with RANGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRANGE / sVOTE · 1.55 / 0.1.

Patch left to right below the hands. IN → GATE → TONE → CV. Drop leads vertically. Vertical leads cover 30.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P234-Core.md) · [All 180 fitted instances](../../C47/P234-Core.csv) · [BOM](../../C47/P234-Core-bom.md)

Parsed circuit digest `8d0bc8168ecd816d7b32b8ef460fe7a9ae9924c76e441192ff9605d04b2a367e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 42 | 5.6, 107 |
| iGATE | tipGATE | GATE | Enable root on high | 5.45, 19 | 18.7, 107 |
| kRANGE | partkRANGE | RANGE | Raise lower search bound | 31.05, 32 | 41.3, 32 |
| sVOTE | partsVOTE | VOTE | Set support requirement | 16.25, 37 | 25.25, 46 |
| kSLEW | partkSLEW | SLEW | Glide accepted pitch | 31.05, 88 | 9.2, 60 |
| oTONE | partoTONE | TONE | Resynthesized voice | 5.45, 80 | 31.8, 107 |
| oCV | partoCV | CV | Calibrated root | 5.45, 109 | 44.9, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRANGE / neighbour · 0.25 / 0.05 | kRANGE / neighbour · 0.2 / 0.05 |
| body | iGATE / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iGATE / iIN · 23.0 / 13.68 | — |
| drape | iGATE / sVOTE · 3.3 / 0.1 | iIN / kSLEW · 36.137671 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sVOTE VOTE / oTONE TONE · 13.5804 / 0.05 | oTONE TONE / iGATE GATE · 5.9528 / 0.05 |
| legend | iGATE GATE / iGATE · 0.6572 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kRANGE / sVOTE · 5.45 / 0.1 | kRANGE / sVOTE · 6.7 / 0.1 |
| plug | iIN / sVOTE · 2.45 / 0.1 | iGATE / iIN · 3.1 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sVOTE · 0.3 / 0.1 | kRANGE / sVOTE · 1.55 / 0.1 |
| screw | oCV / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sVOTE / kRANGE · 79.918084 / 0 | sVOTE / kRANGE · 71.635873 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -9.0281 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -7.1551 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -5.3188 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -3.4827 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRANGE / sVOTE · -1.5876 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kRANGE / sVOTE · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRANGE / neighbour · -0.7437 / 0.05 |
