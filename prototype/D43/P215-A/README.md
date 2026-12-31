# P215-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I hold a quadrature colour, then change polarity exactly on a clock? Feed a steady sine to IN. Patch CLK at 120 BPM, RATE one, BEND halfway. Increase DWELL while monitoring L and R. Hold HOLD across the fourth edge. Watch TURN. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Hold DWELL near the clock division while BEND shapes the next turn. Trace the cable path first. Try DWELL with RATE, DWELL with BEND, DWELL with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kBEND / sDWELL · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up DWELL beside the cable column. Pinch RATE then BEND on the right and descend to MIX. Play changes the grip sequence. Straddle DWELL with RATE and BEND. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare four settled RMS levels and phase continuity across the fourth seam. Reject a magnitude jump or a skipped quadrant. Reject a pulse while parked or a second lap after release.

[Image assessment](../review.md#p215-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up DWELL beside the cable column. Pinch RATE then BEND on the right and descend to MIX.

Try DWELL with RATE, DWELL with BEND, DWELL with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kBEND / sDWELL · 0.25 / 0.1.

Patch top to bottom at left. CLK → IN → L → R → TURN → HOLD. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle DWELL with RATE and BEND. Ride the stroke with a thumb and reach right for MIX above the leads.

Try DWELL with RATE, DWELL with BEND, DWELL with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iHOLD · 1.008 / 0.1.

Patch left to right below the hands. IN → CLK → HOLD → L → R → TURN. Drop leads vertically. Vertical leads cover 43.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P215-A.md) · [All 203 fitted instances](../../C43/P215-A.csv) · [BOM](../../C43/P215-A-bom.md)

Parsed circuit digest `9fcfb8b84b45a9cf8bebda2622eae827d835a9266e649dc6f74ecc8ac0390d81`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Step quadrature | 5.45, 19.0 | 16.308, 108 |
| kRATE | partkRATE | RATE | Pulse divider | 31, 25 | 9.3, 28 |
| sDWELL | partsDWELL | DWELL | Hold at phase | 16.25, 35 | 32.82, 39 |
| kBEND | partkBEND | BEND | Time exponent | 31, 50 | 56.34, 40 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 56.34, 77 |
| oL | partoL | L | Left after MIX | 5.45, 55.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 73.0 | 49.332, 108 |
| iHOLD | tipHOLD | HOLD | Inhibit next step | 5.45, 109.0 | 27.316, 108 |
| oTURN | partoTURN | TURN | Mark lap | 5.45, 91.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBEND / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 18.0 / 13.68 | — |
| drape | iCLK / sDWELL · 3.3 / 0.1 | kMIX / oTURN · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDWELL DWELL / oL L · 5.786 / 0.05 | iHOLD HOLD / iCLK CLK · 4.828 / 0.05 |
| legend | iCLK CLK / iCLK · 0.6716 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBEND / sDWELL · 5.4 / 0.1 | kBEND / sDWELL · 14.17 / 0.1 |
| plug | iIN / sDWELL · 2.45 / 0.1 | iCLK / iHOLD · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBEND / sDWELL · 0.25 / 0.1 | iCLK / iHOLD · 1.008 / 0.1 |
| screw | iHOLD / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sDWELL / kMIX · 24.389052 / 0 | sDWELL / kMIX · 46.787004 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBEND / sDWELL · -7.1799 / 0.1 | column · iCLK / iHOLD · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBEND / sDWELL · -5.3498 / 0.1 | column · iCLK / iHOLD · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBEND / sDWELL · -3.5199 / 0.1 | column · iCLK / iHOLD · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBEND / sDWELL · -1.6312 / 0.1 | column · iCLK / iHOLD · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iHOLD · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iHOLD · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iHOLD · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iHOLD · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBEND / neighbour · -0.4141 / 0.05 |
