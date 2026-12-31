# P201-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the third answer cross the room without slowing the other two? Feed one short knock to IN, monitor L and R, clock 150 BPM into CLK, TIME at half a beat and FB at .5. Raise TURN from zero to full. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach from TIME to TURN, then trim FB while checking the alternating sides. Trace the cable path first. Try TURN with TIME, TURN with FB, TURN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sTURN · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up TURN beside the cable column. Pinch TIME then FB on the right and descend to MIX. Play changes the grip sequence. Straddle TURN with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Follow six knocks across a change to 120 BPM. Reject a right arrival on 2 or 4 or loss of repeat 6.

[Image assessment](../review.md#p201-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up TURN beside the cable column. Pinch TIME then FB on the right and descend to MIX.

Try TURN with TIME, TURN with FB, TURN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sTURN · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle TURN with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try TURN with TIME, TURN with FB, TURN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iIN · 3.3 / 0.1.

Patch left to right below the hands. IN → CLK → L → R. Drop leads vertically. Vertical leads cover 29.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P201-Core.md) · [All 184 fitted instances](../../C41/P201-Core.csv) · [BOM](../../C41/P201-Core-bom.md)

Parsed circuit digest `1800c877b65b418e8cb68588e963043bbadb89fbd1f8a6af1e6aeef851103cca`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set beat | 5.45, 49.0 | 18.6, 108 |
| kTIME | partkTIME | TIME | Choose return spacing | 31, 20 | 9.3, 21 |
| sTURN | partsTURN | TURN | Place every third return | 16.25, 43 | 25.25, 49 |
| kFB | partkFB | FB | Feed all lines | 31, 57 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79.0 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 45.2, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFB / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 30.0 / 13.68 | — |
| drape | iCLK / sTURN · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTURN TURN / oL L · 6.686 / 0.05 | iIN IN / iCLK CLK · 9.5488 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kFB / sTURN · 5.4 / 0.1 | kFB / sTURN · 9.343983 / 0.1 |
| plug | iCLK / sTURN · 2.45 / 0.1 | iCLK / iIN · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFB / sTURN · 0.25 / 0.1 | iCLK / iIN · 3.3 / 0.1 |
| screw | kTIME / M3-1 · 5.0 / 0.05 | kFB / M3-1 · 9.0 / 0.05 |
| span | sTURN / kMIX · 32.239262 / 0 | sTURN / kTIME · 58.902657 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -5.3498 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -3.5199 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFB / sTURN · -1.6312 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFB / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kFB / neighbour · -0.6539 / 0.05 |
