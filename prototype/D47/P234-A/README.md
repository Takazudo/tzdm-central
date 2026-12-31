# P234-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Does the bass disappear at the right moment when the third harmonic drops out? Send 440, 660 and 880 Hz to IN. Hold GATE high, RANGE 110 Hz, VOTE three and SLEW 20 ms. Compare TONE to CV through a calibrated oscillator. Use HOLD across the dropout and take LOCK to a switch. Move the search floor and support threshold together during a dropout.

Choose Compact at 9 HP. It saves 4 HP. Keep VOTE with RANGE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put VOTE with RANGE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, move the search floor and support threshold together during a dropout. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p234-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Keep VOTE with RANGE between the left cable exits and the setup column. Follow the thumb vertically.

Try VOTE with RANGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRANGE / sVOTE · 1.37 / 0.1.

Patch top to bottom at left. IN → GATE → HOLD → TONE → CV → LOCK. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put VOTE with RANGE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try VOTE with RANGE. Release the grip to read the marks. Closest simultaneous clearance in mm is iGATE / iHOLD · 0.888 / 0.1.

Patch left to right below the hands. IN → GATE → HOLD → TONE → CV → LOCK. Drop leads vertically. Vertical leads cover 44.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P234-A.md) · [All 195 fitted instances](../../C47/P234-A.csv) · [BOM](../../C47/P234-A-bom.md)

Parsed circuit digest `d532b80a4dcf22b2695013a70064e596f729c5b9fb958c27197bd1119cb8b0dd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19 | 5.6, 107 |
| iGATE | tipGATE | GATE | Enable root on high | 5.45, 35 | 16.488, 107 |
| kRANGE | partkRANGE | RANGE | Raise lower search bound | 36.07, 32 | 56.44, 32 |
| sVOTE | partsVOTE | VOTE | Set support requirement | 20.2, 40 | 32.82, 46 |
| kSLEW | partkSLEW | SLEW | Glide accepted pitch | 36.07, 88 | 9.2, 60 |
| oTONE | partoTONE | TONE | Resynthesized voice | 5.45, 68 | 38.264, 107 |
| oCV | partoCV | CV | Calibrated root | 5.45, 89 | 49.152, 107 |
| iHOLD | tipHOLD | HOLD | Retain last valid pair | 5.45, 49 | 27.376, 107 |
| oLOCK | partoLOCK | LOCK | Indicate unique active root | 5.45, 109 | 60.04, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRANGE / neighbour · 0.25 / 0.05 | kRANGE / neighbour · 0.2 / 0.05 |
| body | iGATE / iHOLD · 0.32 / 0.1 | iIN / support · 0.75 / 0.05 |
| column | iGATE / iHOLD · 14.0 / 13.68 | — |
| drape | iGATE / sVOTE · 7.25 / 0.1 | iIN / kSLEW · 36.137671 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sVOTE VOTE / oTONE TONE · 1.6576 / 0.05 | oTONE TONE / iHOLD HOLD · 3.4828 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kRANGE / sVOTE · 6.52 / 0.1 | kRANGE / sVOTE · 14.27 / 0.1 |
| plug | iGATE / iHOLD · 4.0 / 0.1 | iGATE / iHOLD · 0.888 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRANGE / sVOTE · 1.37 / 0.1 | iGATE / iHOLD · 0.888 / 0.1 |
| screw | oLOCK / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sVOTE / kRANGE · 76.850055 / 0 | sVOTE / kRANGE · 67.403898 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.44 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -9.2824 / 0.1 | column · iGATE / iHOLD · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -7.4965 / 0.1 | column · iGATE / iHOLD · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -5.7456 / 0.1 | column · iGATE / iHOLD · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRANGE / sVOTE · -3.9947 / 0.1 | column · iGATE / iHOLD · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRANGE / sVOTE · -2.1878 / 0.1 | column · iGATE / iHOLD · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kRANGE / neighbour · -0.7746 / 0.05 | column · iGATE / iHOLD · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iGATE / iHOLD · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iGATE / iHOLD · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iGATE / iHOLD · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRANGE / neighbour · -0.5064 / 0.05 |
