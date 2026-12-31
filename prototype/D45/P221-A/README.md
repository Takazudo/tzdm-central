# P221-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a second key edge cut a short hole without making the first edge disappear? Feed a held tone to IN, two uneven bursts to KEY. THR .15, FADE 4 ms. Raise GAP while listening to OUT. Send RST before a pair and patch OPEN to a meter. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Set THR once and keep the two gap edges under the FADE hand. Trace the cable path first. Try GAP with THR, GAP with FADE, GAP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kTHR / sGAP · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up GAP beside the cable column. Pinch THR then FADE on the right and descend to MIX. Play changes the grip sequence. Straddle GAP with THR and FADE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject any mute on edge one or a discontinuity when an even retrigger lands during recovery. Reject closure on the first fresh crossing or a still-high OPEN at minimum gain.

[Image assessment](../review.md#p221-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up GAP beside the cable column. Pinch THR then FADE on the right and descend to MIX.

Try GAP with THR, GAP with FADE, GAP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kTHR / sGAP · 0.25 / 0.1.

Patch top to bottom at left. KEY → IN → OUT → OPEN → RST. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle GAP with THR and FADE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try GAP with THR, GAP with FADE, GAP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iKEY · 1.22 / 0.1.

Patch left to right below the hands. IN → KEY → RST → OUT → OPEN. Drop leads vertically. Vertical leads cover 43.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P221-A.md) · [All 193 fitted instances](../../C45/P221-A.csv) · [BOM](../../C45/P221-A-bom.md)

Parsed circuit digest `0f1b70a1df5bc4dd3de3c59410d910616b6453c7a19c9a1744c7605e330346e5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37 | 5.3, 108 |
| iKEY | tipKEY | KEY | Crossing input | 5.45, 19 | 16.52, 108 |
| kTHR | partkTHR | THR | Trigger amplitude | 31, 25 | 9.3, 27 |
| sGAP | partsGAP | GAP | Closed duration | 16.25, 34 | 27.74, 49 |
| kFADE | partkFADE | FADE | Gain ramp | 31, 55 | 46.18, 48 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 55 | 38.96, 108 |
| iRST | tipRST | RST | Restore count | 5.45, 109 | 27.74, 108 |
| oOPEN | partoOPEN | OPEN | Gate gain | 5.45, 73 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFADE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iKEY · 18.0 / 13.68 | — |
| drape | iIN / sGAP · 3.3 / 0.1 | kMIX / oOPEN · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGAP GAP / oOUT OUT · 4.6948 / 0.05 | oOUT OUT / oOPEN OPEN · 4.8 / 0.05 |
| legend | iKEY KEY / iKEY · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTHR / sGAP · 5.4 / 0.1 | kFADE / sGAP · 9.09 / 0.1 |
| plug | iIN / sGAP · 2.45 / 0.1 | iIN / iKEY · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTHR / sGAP · 0.25 / 0.1 | iIN / iKEY · 1.22 / 0.1 |
| screw | iRST / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sGAP / kMIX · 23.405729 / 0 | sGAP / kMIX · 57.983023 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sGAP · -9.0466 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sGAP · -7.1799 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sGAP · -5.3498 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sGAP · -3.5199 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTHR / sGAP · -1.6312 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iKEY · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iKEY · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFADE / neighbour · -0.5348 / 0.05 |
