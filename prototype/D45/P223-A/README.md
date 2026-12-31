# P223-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I bring up the body between strikes without lifting the empty space? Patch a decaying note to IN. Pulse TRIG with each onset. FLOOR .03 and HOLD 80 ms. Raise LIFT on OUT. Sweep GAIN ±5 V and drive a second envelope from QUIET. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Keep LIFT between FLOOR and HOLD when searching for a quiet sustain. Trace the cable path first. Try LIFT with FLOOR, LIFT with HOLD, LIFT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFLOOR / sLIFT · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up LIFT beside the cable column. Pinch FLOOR then HOLD on the right and descend to MIX. Play changes the grip sequence. Straddle LIFT with FLOOR and HOLD. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject any residual under digital silence, a lifted leading edge or a gain above four. Reject a high QUIET on a trigger or a change to attack gain under GAIN.

[Image assessment](../review.md#p223-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up LIFT beside the cable column. Pinch FLOOR then HOLD on the right and descend to MIX.

Try LIFT with FLOOR, LIFT with HOLD, LIFT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFLOOR / sLIFT · 0.25 / 0.1.

Patch top to bottom at left. TRIG → IN → OUT → QUIET → GAIN. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle LIFT with FLOOR and HOLD. Ride the stroke with a thumb and reach right for MIX above the leads.

Try LIFT with FLOOR, LIFT with HOLD, LIFT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iGAIN / iTRIG · 1.22 / 0.1.

Patch left to right below the hands. IN → TRIG → GAIN → OUT → QUIET. Drop leads vertically. Vertical leads cover 43.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P223-A.md) · [All 195 fitted instances](../../C45/P223-A.csv) · [BOM](../../C45/P223-A-bom.md)

Parsed circuit digest `5023117380e4d7933b9dc8f68bfac3f87478557c24e1a3b0e98568071abc9dab`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iTRIG | tipTRIG | TRIG | Inhibit boost | 5.45, 19.0 | 16.52, 108 |
| kFLOOR | partkFLOOR | FLOOR | Close threshold | 31, 21 | 9.3, 21 |
| sLIFT | partsLIFT | LIFT | Boost cap | 16.25, 34 | 27.74, 36 |
| kHOLD | partkHOLD | HOLD | Unity duration | 31, 45 | 46.18, 31 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 64.0 | 38.96, 108 |
| iGAIN | tipGAIN | GAIN | Offset cap | 5.45, 109.0 | 27.74, 108 |
| oQUIET | partoQUIET | QUIET | Sustain valid | 5.45, 86.5 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFLOOR / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iGAIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iGAIN / oQUIET · 22.5 / 13.68 | — |
| drape | iIN / sLIFT · 3.3 / 0.1 | kMIX / oQUIET · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLIFT LIFT / oOUT OUT · 0.7316 / 0.05 | oQUIET QUIET / oOUT OUT · 4.4316 / 0.05 |
| legend | iTRIG TRIG / iTRIG · 0.6572 / 0.05 | iGAIN GAIN / iGAIN · 0.626 / 0.05 |
| motion | kFLOOR / sLIFT · 5.4 / 0.1 | kFLOOR / sLIFT · 9.09 / 0.1 |
| plug | iIN / sLIFT · 2.45 / 0.1 | iGAIN / iTRIG · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFLOOR / sLIFT · 0.25 / 0.1 | iGAIN / iTRIG · 1.22 / 0.1 |
| screw | kFLOOR / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sLIFT / kMIX · 23.405729 / 0 | sLIFT / kMIX · 45.804594 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFLOOR / sLIFT · -9.0466 / 0.1 | column · iGAIN / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFLOOR / sLIFT · -7.1799 / 0.1 | column · iGAIN / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFLOOR / sLIFT · -5.3498 / 0.1 | column · iGAIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFLOOR / sLIFT · -3.5199 / 0.1 | column · iGAIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFLOOR / sLIFT · -1.6312 / 0.1 | column · iGAIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iGAIN / iTRIG · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iGAIN / iTRIG · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFLOOR / neighbour · -0.5348 / 0.05 |
