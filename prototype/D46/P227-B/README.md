# P227-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

How long can I drag a held note to a stop before I have to abandon its history? Feed an irregular phrase to IN. Set DOWN 100 ms, UP 200 ms and STOP full. Hold BRAKE for half a second, release and follow OUT. Select BACK and raise FLUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try STOP with DOWN, STOP with UP, STOP with MIX, BACK with STOP, FLUT with STOP. Release the grip to read the marks. Closest simultaneous clearance in mm is kDOWN / sSTOP · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up STOP beside the cable column. Pinch DOWN then UP on the right and descend to MIX. Play changes the grip sequence. Straddle STOP with DOWN and UP. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a forward jump to an unwritten cell, stuck DC at rest or recovery beyond 2.5 s. Reject a wrap into a new epoch or reverse motion continuing after catch-up.

[Image assessment](../review.md#p227-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up STOP beside the cable column. Pinch DOWN then UP on the right and descend to MIX.

Try STOP with DOWN, STOP with UP, STOP with MIX, BACK with STOP, FLUT with STOP. Release the grip to read the marks. Closest simultaneous clearance in mm is kDOWN / sSTOP · 0.25 / 0.1.

Patch top to bottom at left. BRAKE → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle STOP with DOWN and UP. Ride the stroke with a thumb and reach right for MIX above the leads.

Try STOP with DOWN, STOP with UP, STOP with MIX, BACK with STOP, FLUT with STOP. Release the grip to read the marks. Closest simultaneous clearance in mm is kFLUT / sSTOP · 3.233161 / 0.1.

Patch left to right below the hands. IN → BRAKE → OUT. Drop leads vertically. Vertical leads cover 18.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P227-B.md) · [All 183 fitted instances](../../C46/P227-B.csv) · [BOM](../../C46/P227-B-bom.md)

Parsed circuit digest `f4fb1d9ec0ed40309427ec694888884af9d18287fb797c644908c732904f9c90`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iBRAKE | tipBRAKE | BRAKE | Brake while high | 5.45, 19.0 | 25.25, 108 |
| kDOWN | partkDOWN | DOWN | Deceleration | 31, 19 | 9.3, 21 |
| kUP | partkUP | UP | Recovery ramp | 31, 40 | 41.2, 24 |
| sSTOP | partsSTOP | STOP | Speed loss | 16.25, 34 | 25.25, 53 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| tBACK | swBACK.panel | BACK · STOP · BACK | End direction | 31, 61 | 9.3, 48 |
| kFLUT | partkFLUT | FLUT | Flutter depth | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDOWN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iBRAKE / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iBRAKE / iIN · 45.0 / 13.68 | — |
| drape | iBRAKE / sSTOP · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBACK STOP / tBACK BACK · 0.7141 / 0.05 | tBACK STOP / tBACK BACK · 0.7141 / 0.05 |
| legend | tBACK STOP / tBACK · 0.1362 / 0.05 | tBACK STOP / tBACK · 0.1362 / 0.05 |
| motion | kDOWN / sSTOP · 5.4 / 0.1 | kFLUT / sSTOP · 8.383161 / 0.1 |
| plug | iBRAKE / sSTOP · 2.45 / 0.1 | iBRAKE / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDOWN / sSTOP · 0.25 / 0.1 | kFLUT / sSTOP · 3.233161 / 0.1 |
| screw | kDOWN / M3-1 · 4.0 / 0.05 | kUP / M3-1 · 9.0 / 0.05 |
| span | sSTOP / kMIX · 19.468573 / 0 | sSTOP / kDOWN · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDOWN / sSTOP · -9.0466 / 0.1 | column · iBRAKE / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDOWN / sSTOP · -7.1799 / 0.1 | column · iBRAKE / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDOWN / sSTOP · -5.3498 / 0.1 | adjacent · kDOWN / neighbour · -4.396 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDOWN / sSTOP · -3.5199 / 0.1 | adjacent · kDOWN / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDOWN / sSTOP · -1.6312 / 0.1 | adjacent · kDOWN / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDOWN / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDOWN / neighbour · -0.6539 / 0.05 |
