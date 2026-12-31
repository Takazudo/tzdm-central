# P225-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can an EQ lift start before the strike it belongs to? Feed two unequal attacks to IN. LOOK 40 ms, THR .2. Increase FLASH and monitor OUT. Patch DUR at +5 V and use FIRE to cue a light. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Put THR alongside FLASH for finding which hits light the shelf. Trace the cable path first. Try FLASH with LOOK, FLASH with THR, FLASH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOOK / sFLASH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up FLASH beside the cable column. Pinch LOOK then THR on the right and descend to MIX. Play changes the grip sequence. Straddle FLASH with LOOK and THR. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject an early dry peak, a missing lead on a qualifying second event or an advanced output when no threshold is crossed. Reject FIRE at the delayed peak or a lead outside the buffer.

[Image assessment](../review.md#p225-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up FLASH beside the cable column. Pinch LOOK then THR on the right and descend to MIX.

Try FLASH with LOOK, FLASH with THR, FLASH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOOK / sFLASH · 0.25 / 0.1.

Patch top to bottom at left. SYNC → IN → OUT → FIRE → DUR. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle FLASH with LOOK and THR. Ride the stroke with a thumb and reach right for MIX above the leads.

Try FLASH with LOOK, FLASH with THR, FLASH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iDUR / iSYNC · 1.22 / 0.1.

Patch left to right below the hands. IN → SYNC → DUR → OUT → FIRE. Drop leads vertically. Vertical leads cover 43.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P225-A.md) · [All 195 fitted instances](../../C45/P225-A.csv) · [BOM](../../C45/P225-A-bom.md)

Parsed circuit digest `ca7d08f1414626581d6a9961fee45bad06d3346f6900b8e1f672e792d2279a2c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 53 | 5.3, 108 |
| iSYNC | tipSYNC | SYNC | Rearm and clear windows | 5.45, 19 | 16.52, 108 |
| kLOOK | partkLOOK | LOOK | Delay both legs | 31, 30 | 9.3, 21 |
| sFLASH | partsFLASH | FLASH | Boost shelf | 16.25, 34 | 27.74, 59 |
| kTHR | partkTHR | THR | Strike threshold | 31, 69 | 46.18, 49 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 80 | 38.96, 108 |
| iDUR | tipDUR | DUR | Lead offset | 5.45, 109 | 27.74, 108 |
| oFIRE | partoFIRE | FIRE | Window cue | 5.45, 95 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOOK / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iDUR / oFIRE · 0.32 / 0.1 | iIN / support · 0.45 / 0.05 |
| column | iDUR / oFIRE · 14.0 / 13.68 | — |
| drape | iSYNC / sFLASH · 3.3 / 0.1 | kMIX / oFIRE · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFLASH FLASH / iIN IN · 6.6804 / 0.05 | iSYNC SYNC / iDUR DUR · 5.118 / 0.05 |
| legend | iSYNC SYNC / iSYNC · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLOOK / sFLASH · 5.4 / 0.1 | kTHR / sFLASH · 9.09 / 0.1 |
| plug | iSYNC / sFLASH · 2.45 / 0.1 | iDUR / iSYNC · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOOK / sFLASH · 0.25 / 0.1 | iDUR / iSYNC · 1.22 / 0.1 |
| screw | iDUR / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sFLASH / kMIX · 23.405729 / 0 | sFLASH / kLOOK · 48.647572 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOOK / sFLASH · -9.0466 / 0.1 | column · iDUR / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOOK / sFLASH · -7.1799 / 0.1 | column · iDUR / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOOK / sFLASH · -5.3498 / 0.1 | column · iDUR / iSYNC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOOK / sFLASH · -3.5199 / 0.1 | column · iDUR / iSYNC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOOK / sFLASH · -1.6312 / 0.1 | column · iDUR / iSYNC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iDUR / iSYNC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDUR / iSYNC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLOOK / neighbour · -0.5348 / 0.05 |
