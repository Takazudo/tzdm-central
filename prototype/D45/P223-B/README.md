# P223-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I bring up the body between strikes without lifting the empty space? Patch a decaying note to IN. Pulse TRIG with each onset. FLOOR .03 and HOLD 80 ms. Raise LIFT on OUT. Select SAFE and lower CAP. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Keep LIFT between FLOOR and HOLD when searching for a quiet sustain. Trace the cable path first. Try LIFT with FLOOR, LIFT with HOLD, LIFT with MIX, SAFE with LIFT, CAP with LIFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kHOLD / sLIFT · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up LIFT beside the cable column. Pinch FLOOR then HOLD on the right and descend to MIX. Play changes the grip sequence. Straddle LIFT with FLOOR and HOLD. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject any residual under digital silence, a lifted leading edge or a gain above four. Reject gain past CAP or a boosted peak above .8 on an eligible sample.

[Image assessment](../review.md#p223-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up LIFT beside the cable column. Pinch FLOOR then HOLD on the right and descend to MIX.

Try LIFT with FLOOR, LIFT with HOLD, LIFT with MIX, SAFE with LIFT, CAP with LIFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kHOLD / sLIFT · 0.25 / 0.1.

Patch top to bottom at left. TRIG → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle LIFT with FLOOR and HOLD. Ride the stroke with a thumb and reach right for MIX above the leads.

Try LIFT with FLOOR, LIFT with HOLD, LIFT with MIX, SAFE with LIFT, CAP with LIFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kFLOOR / sLIFT · 1.45 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 19.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P223-B.md) · [All 183 fitted instances](../../C45/P223-B.csv) · [BOM](../../C45/P223-B-bom.md)

Parsed circuit digest `fb1cc00b042aac3c0304ee67f83e256176a22c0d71ef9a70adcbaaf9049a2f50`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 73 | 5.3, 108 |
| iTRIG | tipTRIG | TRIG | Inhibit boost | 5.45, 19 | 25.25, 108 |
| kFLOOR | partkFLOOR | FLOOR | Close threshold | 31, 19 | 9.3, 21 |
| sLIFT | partsLIFT | LIFT | Boost cap | 16.25, 39 | 25.25, 36 |
| kHOLD | partkHOLD | HOLD | Unity duration | 31, 40 | 41.2, 31 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109 | 45.2, 108 |
| tSAFE | swSAFE.panel | SAFE · FREE · SAFE | Clip reserve | 31, 61 | 9.3, 48 |
| kCAP | partkCAP | CAP | Maximum ratio | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCAP / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / oOUT · 36.0 / 13.68 | — |
| drape | iTRIG / sLIFT · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSAFE FREE / tSAFE SAFE · 0.7285 / 0.05 | tSAFE FREE / tSAFE SAFE · 0.7285 / 0.05 |
| legend | tSAFE SAFE / tSAFE · 0.1499 / 0.05 | tSAFE SAFE / tSAFE · 0.1499 / 0.05 |
| motion | kHOLD / sLIFT · 5.4 / 0.1 | kFLOOR / sLIFT · 6.6 / 0.1 |
| plug | iTRIG / sLIFT · 3.448411 / 0.1 | iIN / iTRIG · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kHOLD / sLIFT · 0.25 / 0.1 | kFLOOR / sLIFT · 1.45 / 0.1 |
| screw | kFLOOR / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sLIFT / kMIX · 24.389052 / 0 | sLIFT / kMIX · 46.532359 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kHOLD / sLIFT · -9.0466 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kHOLD / sLIFT · -7.1799 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kHOLD / sLIFT · -5.3498 / 0.1 | reach · kFLOOR / sLIFT · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kHOLD / sLIFT · -3.5199 / 0.1 | reach · kFLOOR / sLIFT · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kHOLD / sLIFT · -1.6312 / 0.1 | reach · kFLOOR / sLIFT · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kFLOOR / sLIFT · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCAP / neighbour · -0.6539 / 0.05 |
