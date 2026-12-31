# P221-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a second key edge cut a short hole without making the first edge disappear? Feed a held tone to IN, two uneven bursts to KEY. THR .15, FADE 4 ms. Raise GAP while listening to OUT. Select ODD and bring MIN up. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try GAP with THR, GAP with FADE, GAP with MIX, ALT with GAP, MIN with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is kFADE / sGAP · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up GAP beside the cable column. Pinch THR then FADE on the right and descend to MIX. Play changes the grip sequence. Straddle GAP with THR and FADE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject any mute on edge one or a discontinuity when an even retrigger lands during recovery. Reject missing first closure or silence when MIN is above zero.

[Image assessment](../review.md#p221-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up GAP beside the cable column. Pinch THR then FADE on the right and descend to MIX.

Try GAP with THR, GAP with FADE, GAP with MIX, ALT with GAP, MIN with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is kFADE / sGAP · 0.25 / 0.1.

Patch top to bottom at left. KEY → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle GAP with THR and FADE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try GAP with THR, GAP with FADE, GAP with MIX, ALT with GAP, MIN with GAP. Release the grip to read the marks. Closest simultaneous clearance in mm is kFADE / sGAP · 4.193983 / 0.1.

Patch left to right below the hands. IN → KEY → OUT. Drop leads vertically. Vertical leads cover 18.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P221-B.md) · [All 182 fitted instances](../../C45/P221-B.csv) · [BOM](../../C45/P221-B-bom.md)

Parsed circuit digest `de6ef60251ec7282e376d6f97090325919dd18bb6b31e377697abd24bc4fdf6d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iKEY | tipKEY | KEY | Crossing input | 5.45, 19.0 | 25.25, 108 |
| kTHR | partkTHR | THR | Trigger amplitude | 31, 19 | 9.3, 21 |
| sGAP | partsGAP | GAP | Closed duration | 16.25, 34 | 25.25, 49 |
| kFADE | partkFADE | FADE | Gain ramp | 31, 40 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| tALT | swALT.panel | ALT · EVEN · ODD | Closing parity | 31, 61 | 9.3, 48 |
| kMIN | partkMIN | MIN | Minimum gain | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFADE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iKEY · 45.0 / 13.68 | — |
| drape | iKEY / sGAP · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tALT EVEN / tALT ALT · 0.71475 / 0.05 | tALT EVEN / tALT ALT · 0.71475 / 0.05 |
| legend | tALT EVEN / tALT · 0.0999 / 0.05 | tALT EVEN / tALT · 0.0999 / 0.05 |
| motion | kFADE / sGAP · 5.4 / 0.1 | kFADE / sGAP · 9.343983 / 0.1 |
| plug | iKEY / sGAP · 2.45 / 0.1 | iIN / iKEY · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFADE / sGAP · 0.25 / 0.1 | kFADE / sGAP · 4.193983 / 0.1 |
| screw | kTHR / M3-1 · 4.0 / 0.05 | kFADE / M3-1 · 9.0 / 0.05 |
| span | sGAP / kMIX · 19.468573 / 0 | sGAP / kTHR · 58.902657 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sGAP · -9.0466 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sGAP · -7.1799 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sGAP · -5.3498 / 0.1 | adjacent · kFADE / neighbour · -4.396 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFADE / sGAP · -3.5199 / 0.1 | adjacent · kFADE / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFADE / sGAP · -1.6312 / 0.1 | adjacent · kFADE / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFADE / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kFADE / neighbour · -0.6539 / 0.05 |
