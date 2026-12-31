# P260-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I hear only the parts that a second source fails to match? Split one wideband probe into A and B. Calibrate channels, then TAKE with SPAN four, DIFF full and SMOOTH zero. Add a single new partial to B and repeat. Raise HOLD as TAKE arrives and observe READY. Fade a captured difference while changing the pole time.

Choose Compact at 8 HP. It saves 7 HP. Keep DIFF with SMOOTH between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put DIFF with SMOOTH across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, fade a captured difference while changing the pole time. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p260-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep DIFF with SMOOTH between the left cable exits and the setup column. Follow the thumb vertically.

Try DIFF with SMOOTH. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLD / sDIFF · 0.3 / 0.1.

Patch top to bottom at left. A → B → TAKE → HOLD → OUT → CV → READY. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Put DIFF with SMOOTH across the centre stroke. Approach from the side and let leads fall below both wrists.

Try DIFF with SMOOTH. Release the grip to read the marks. Closest simultaneous clearance in mm is iA / iB · 0.783 / 0.1.

Patch left to right below the hands. A → B → TAKE → HOLD → OUT → CV → READY. Drop leads vertically. Vertical leads cover 43.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C52 signal trace](../../C52/P260-A.md) · [All 203 fitted instances](../../C52/P260-A.csv) · [BOM](../../C52/P260-A-bom.md)

Parsed circuit digest `4a9ee9b6f6a06722f65568a3c16aacce3c3bbd9febf2c071df6f4a4bb9e5fd6b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iA | tipA | A | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iB | tipB | B | Analysis audio | 5.45, 34.0 | 16.333, 107 |
| iTAKE | tipTAKE | TAKE | Learn aligned difference | 5.45, 49.0 | 27.117, 107 |
| kSPAN | partkSPAN | SPAN | Average learning frames | 31.05, 88 | 9.2, 59 |
| sDIFF | partsDIFF | DIFF | Raise mismatch gain | 16.25, 79 | 37.9, 49 |
| kSMOOTH | partkSMOOTH | SMOOTH | Ease target levels | 31.05, 53 | 66.6, 33 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 79.0 | 48.683, 107 |
| oCV | partoCV | CV | Stored normalized distance | 5.45, 94.0 | 59.467, 107 |
| iHOLD | tipHOLD | HOLD | Inhibit recapture | 5.45, 64.0 | 37.9, 107 |
| oREADY | partoREADY | READY | Valid completed pair | 5.45, 109.0 | 70.25, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSMOOTH / neighbour · 0.25 / 0.05 | kSMOOTH / neighbour · 0.2 / 0.05 |
| body | iA / support · 0.6 / 0.05 | iA / support · 0.7 / 0.05 |
| column | iA / iB · 15.0 / 13.68 | — |
| drape | iA / sDIFF · 3.3 / 0.1 | iHOLD / sDIFF · 35.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDIFF DIFF / oREADY READY · 0.6644 / 0.05 | iTAKE TAKE / iHOLD HOLD · 3.835 / 0.05 |
| legend | iA A / iA · 0.71 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kSPAN / sDIFF · 5.45 / 0.1 | kSPAN / sDIFF · 19.35 / 0.1 |
| plug | iHOLD / sDIFF · 2.45 / 0.1 | iA / iB · 0.783 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iHOLD / sDIFF · 0.3 / 0.1 | iA / iB · 0.783 / 0.1 |
| screw | oREADY / M3-2 · 8.5 / 0.05 | iA / M3-2 · 10.5 / 0.05 |
| span | sDIFF / kSMOOTH · 61.175321 / 0 | sDIFF / kSMOOTH · 62.570617 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 64.7 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sDIFF · -7.1551 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sDIFF · -5.3188 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sDIFF · -3.4827 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPAN / sDIFF · -1.5876 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kSMOOTH / neighbour · -0.4069 / 0.05 |
