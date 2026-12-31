# P215-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I hold a quadrature colour, then change polarity exactly on a clock? Feed a steady sine to IN. Patch CLK at 120 BPM, RATE one, BEND halfway. Increase DWELL while monitoring L and R. Choose REV and increase SMEAR. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Hold DWELL near the clock division while BEND shapes the next turn. Trace the cable path first. Try DWELL with RATE, DWELL with BEND, DWELL with MIX, REV with DWELL, SMEAR with DWELL. Release the grip to read the marks. Closest simultaneous clearance in mm is kBEND / sDWELL · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up DWELL beside the cable column. Pinch RATE then BEND on the right and descend to MIX. Play changes the grip sequence. Straddle DWELL with RATE and BEND. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare four settled RMS levels and phase continuity across the fourth seam. Reject a magnitude jump or a skipped quadrant. Reject a sign reversal before the current transition ends or a narrower arc at full SMEAR.

[Image assessment](../review.md#p215-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up DWELL beside the cable column. Pinch RATE then BEND on the right and descend to MIX.

Try DWELL with RATE, DWELL with BEND, DWELL with MIX, REV with DWELL, SMEAR with DWELL. Release the grip to read the marks. Closest simultaneous clearance in mm is kBEND / sDWELL · 0.25 / 0.1.

Patch top to bottom at left. CLK → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle DWELL with RATE and BEND. Ride the stroke with a thumb and reach right for MIX above the leads.

Try DWELL with RATE, DWELL with BEND, DWELL with MIX, REV with DWELL, SMEAR with DWELL. Release the grip to read the marks. Closest simultaneous clearance in mm is kBEND / sDWELL · 1.45 / 0.1.

Patch left to right below the hands. IN → CLK → L → R. Drop leads vertically. Vertical leads cover 40.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P215-B.md) · [All 192 fitted instances](../../C43/P215-B.csv) · [BOM](../../C43/P215-B-bom.md)

Parsed circuit digest `bb0a54a0dad2a05aa967ff9e268532bd6fc8fa2183a64a652c067f021c135ff7`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 38 | 5.3, 108 |
| iCLK | tipCLK | CLK | Step quadrature | 5.45, 19 | 18.6, 108 |
| kRATE | partkRATE | RATE | Pulse divider | 31, 19 | 9.3, 28 |
| sDWELL | partsDWELL | DWELL | Hold at phase | 16.25, 35 | 25.25, 39 |
| kBEND | partkBEND | BEND | Time exponent | 31, 40 | 41.2, 40 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109 | 45.2, 108 |
| tREV | swREV.panel | REV · FWD · REV | Choose direction | 31, 61 | 9.3, 48 |
| kSMEAR | partkSMEAR | SMEAR | Shorten hold | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBEND / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 19.0 / 13.68 | — |
| drape | iCLK / sDWELL · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREV FWD / tREV REV · 0.62675 / 0.05 | tREV FWD / tREV REV · 0.62675 / 0.05 |
| legend | tREV FWD / tREV · 0.10485 / 0.05 | tREV FWD / tREV · 0.10485 / 0.05 |
| motion | kBEND / sDWELL · 5.4 / 0.1 | kBEND / sDWELL · 6.6 / 0.1 |
| plug | iIN / sDWELL · 2.45 / 0.1 | iCLK / iIN · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBEND / sDWELL · 0.25 / 0.1 | kBEND / sDWELL · 1.45 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sDWELL / kMIX · 20.453415 / 0 | sDWELL / kMIX · 49.412546 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBEND / sDWELL · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBEND / sDWELL · -5.3498 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBEND / sDWELL · -3.5199 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBEND / sDWELL · -1.6312 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kBEND / sDWELL · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBEND / neighbour · -0.6539 / 0.05 |
