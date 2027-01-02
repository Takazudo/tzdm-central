# P241-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I keep a common tone still while the chord changes? Pulse STEP at 2 Hz, listen to OUT with VOCT grounded, ROOT 110 Hz, full BRAID, zero SPREAD and 80 ms glide. Clock HOME on the second chord and monitor BASS. Move BRAID and GLIDE together without bumping SPREAD.

Choose Compact at 8 HP. It saves 3 HP. Keep BRAID with GLIDE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put BRAID with GLIDE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, move BRAID and GLIDE together without bumping SPREAD. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p241-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep BRAID with GLIDE between the left cable exits and the setup column. Follow the thumb vertically.

Try BRAID with GLIDE. Release the grip to read the marks. Closest simultaneous clearance in mm is iSTEP / sBRAID · 0.3 / 0.1.

Patch top to bottom at left. VOCT → STEP → HOME → OUT → BASS. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put BRAID with GLIDE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try BRAID with GLIDE. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOME / iSTEP · 1.095 / 0.1.

Patch left to right below the hands. VOCT → STEP → HOME → OUT → BASS. Drop leads vertically. Vertical leads cover 43.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P241-A.md) · [All 190 fitted instances](../../C49/P241-A.csv) · [BOM](../../C49/P241-A-bom.md)

Parsed circuit digest `321facc14471259270f0dc9da5ccb145332bc8fe9017ce2cf9e974efff1f60da`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Transpose all voices | 5.45, 19.0 | 5.55, 107 |
| iSTEP | tipSTEP | STEP | Advance triad | 5.45, 41.5 | 16.645, 107 |
| kROOT | partkROOT | ROOT | Root frequency | 31.05, 60 | 46.28, 59 |
| sBRAID | partsBRAID | BRAID | Blend pitch targets | 16.25, 34 | 27.74, 45 |
| kSPREAD | partkSPREAD | SPREAD | Lift upper voice | 31.05, 96 | 9.2, 78 |
| kGLIDE | partkGLIDE | GLIDE | Set glide time | 31.05, 24 | 9.2, 27 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.835, 107 |
| iHOME | tipHOME | HOME | Restore first triad | 5.45, 64.0 | 27.74, 107 |
| oBASS | partoBASS | BASS | Resynthesized voice | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGLIDE / neighbour · 0.25 / 0.05 | kGLIDE / neighbour · 0.2 / 0.05 |
| body | iHOME / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iHOME / iSTEP · 22.5 / 13.68 | — |
| drape | iSTEP / sBRAID · 3.3 / 0.1 | iVOCT / kSPREAD · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBRAID BRAID / iHOME HOME · 0.686 / 0.05 | iSTEP STEP / iHOME HOME · 4.0186 / 0.05 |
| legend | iVOCT VOCT / iVOCT · 0.6044 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kGLIDE / sBRAID · 5.45 / 0.1 | kROOT / sBRAID · 9.19 / 0.1 |
| plug | iSTEP / sBRAID · 2.45 / 0.1 | iHOME / iSTEP · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iSTEP / sBRAID · 0.3 / 0.1 | iHOME / iSTEP · 1.095 / 0.1 |
| screw | oBASS / M3-2 · 8.5 / 0.05 | iVOCT / M3-2 · 10.5 / 0.05 |
| span | sBRAID / kGLIDE · 75.732228 / 0 | sBRAID / kGLIDE · 66.930405 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kGLIDE / sBRAID · -9.0281 / 0.1 | column · iHOME / iSTEP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kGLIDE / sBRAID · -7.1551 / 0.1 | column · iHOME / iSTEP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kGLIDE / sBRAID · -5.3188 / 0.1 | column · iHOME / iSTEP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kGLIDE / sBRAID · -3.4827 / 0.1 | column · iHOME / iSTEP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kGLIDE / sBRAID · -1.5876 / 0.1 | column · iHOME / iSTEP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHOME / iSTEP · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOME / iSTEP · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kGLIDE / neighbour · -0.6258 / 0.05 |
