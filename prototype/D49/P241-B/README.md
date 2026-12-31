# P241-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I keep a common tone still while the chord changes? Pulse STEP at 2 Hz, listen to OUT with VOCT grounded, ROOT 110 Hz, full BRAID, zero SPREAD and 80 ms glide. Set MAX and sweep FOLD to full. Move BRAID and GLIDE together without bumping SPREAD.

Choose Compact at 8 HP. It saves 2 HP. Keep BRAID with GLIDE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put BRAID with GLIDE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, move BRAID and GLIDE together without bumping SPREAD. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p241-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep BRAID with GLIDE between the left cable exits and the setup column. Follow the thumb vertically.

Try BRAID with GLIDE. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sBRAID · 0.3 / 0.1.

Patch top to bottom at left. VOCT → STEP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put BRAID with GLIDE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try BRAID with GLIDE. Release the grip to read the marks. Closest simultaneous clearance in mm is kFOLD / sBRAID · 1.55 / 0.1.

Patch left to right below the hands. VOCT → STEP → OUT. Drop leads vertically. Vertical leads cover 19.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P241-B.md) · [All 183 fitted instances](../../C49/P241-B.csv) · [BOM](../../C49/P241-B-bom.md)

Parsed circuit digest `d863bac112f73ccf47051bd07f9d229af1073b01ac4e4034ac1f32a82a222aa3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Transpose all voices | 5.45, 19.0 | 5.55, 107 |
| iSTEP | tipSTEP | STEP | Advance triad | 5.45, 64.0 | 25.25, 107 |
| kROOT | partkROOT | ROOT | Root frequency | 31.05, 39 | 41.3, 59 |
| sBRAID | partsBRAID | BRAID | Blend pitch targets | 16.25, 46 | 25.25, 45 |
| kSPREAD | partkSPREAD | SPREAD | Lift upper voice | 31.05, 60 | 9.2, 78 |
| kGLIDE | partkGLIDE | GLIDE | Set glide time | 31.05, 19 | 9.2, 27 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tCROSS | swCROSS.panel | CROSS · MIN · MAX | Reverse destination ranking | 31.05, 81 | 41.3, 24 |
| kFOLD | partkFOLD | FOLD | Contract outer intervals | 31.05, 102 | 9.2, 55 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFOLD / neighbour · 0.25 / 0.05 | kFOLD / neighbour · 0.2 / 0.05 |
| body | iSTEP / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iSTEP / iVOCT · 45.0 / 13.68 | — |
| drape | iVOCT / sBRAID · 3.3 / 0.1 | iVOCT / kSPREAD · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tCROSS MIN / tCROSS CROSS · 0.67075 / 0.05 | tCROSS MIN / tCROSS CROSS · 0.67075 / 0.05 |
| legend | tCROSS MIN / tCROSS · 0.11475 / 0.05 | tCROSS MIN / tCROSS · 0.11475 / 0.05 |
| motion | kROOT / sBRAID · 5.45 / 0.1 | kFOLD / sBRAID · 6.7 / 0.1 |
| plug | iSTEP / sBRAID · 2.794618 / 0.1 | iSTEP / iVOCT · 9.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROOT / sBRAID · 0.3 / 0.1 | kFOLD / sBRAID · 1.55 / 0.1 |
| screw | kGLIDE / M3-1 · 4.0 / 0.05 | tCROSS / M3-1 · 10.3 / 0.05 |
| span | sBRAID / kGLIDE · 60.232797 / 0 | sBRAID / kGLIDE · 68.078936 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBRAID · -9.0281 / 0.1 | column · iSTEP / iVOCT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBRAID · -7.1551 / 0.1 | column · iSTEP / iVOCT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBRAID · -5.3188 / 0.1 | reach · kFOLD / sBRAID · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBRAID · -3.4827 / 0.1 | reach · kFOLD / sBRAID · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sBRAID · -1.5876 / 0.1 | reach · kFOLD / sBRAID · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kFOLD / sBRAID · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kFOLD / neighbour · -0.7437 / 0.05 |
