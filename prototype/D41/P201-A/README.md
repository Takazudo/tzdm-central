# P201-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the third answer cross the room without slowing the other two? Feed one short knock to IN, monitor L and R, clock 150 BPM into CLK, TIME at half a beat and FB at .5. Raise TURN from zero to full. Modulate TURNCV with alternating ±5 V. Trigger a counter from LAP. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach from TIME to TURN, then trim FB while checking the alternating sides. Trace the cable path first. Try TURN with TIME, TURN with FB, TURN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sTURN · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up TURN beside the cable column. Pinch TIME then FB on the right and descend to MIX. Play changes the grip sequence. Straddle TURN with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Follow six knocks across a change to 120 BPM. Reject a right arrival on 2 or 4 or loss of repeat 6. Check left versus right at opposite offsets. Reject LAP tracking pan instead of line 3.

[Image assessment](../review.md#p201-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up TURN beside the cable column. Pinch TIME then FB on the right and descend to MIX.

Try TURN with TIME, TURN with FB, TURN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sTURN · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → TURNCV → L → R → LAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle TURN with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try TURN with TIME, TURN with FB, TURN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iIN · 1.008 / 0.1.

Patch left to right below the hands. IN → CLK → TURNCV → L → R → LAP. Drop leads vertically. Vertical leads cover 41.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P201-A.md) · [All 207 fitted instances](../../C41/P201-A.csv) · [BOM](../../C41/P201-A-bom.md)

Parsed circuit digest `4c6138caf066ded2bce9475f515d42be4abd83615c559f3315789f5fe2fbb29b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set beat | 5.45, 37.0 | 16.308, 108 |
| kTIME | partkTIME | TIME | Choose return spacing | 31, 20 | 9.3, 21 |
| sTURN | partsTURN | TURN | Place every third return | 16.25, 86 | 32.82, 49 |
| kFB | partkFB | FB | Feed all lines | 31, 57 | 56.34, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 56.34, 77 |
| oL | partoL | L | Left after MIX | 5.45, 73.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 91.0 | 49.332, 108 |
| iTURNCV | tipTURNCV | TURNCV | Offset angle | 5.45, 55.0 | 27.316, 108 |
| oLAP | partoLAP | LAP | Mark third return | 5.45, 109.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFB / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 18.0 / 13.68 | — |
| drape | iCLK / sTURN · 3.3 / 0.1 | kMIX / oLAP · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTURN TURN / oLAP LAP · 2.786 / 0.05 | iTURNCV TURNCV / iCLK CLK · 2.8948 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iTURNCV TURNCV / iTURNCV · 0.6044 / 0.05 |
| motion | kMIX / sTURN · 5.4 / 0.1 | kFB / sTURN · 16.110811 / 0.1 |
| plug | oL / sTURN · 2.45 / 0.1 | iCLK / iIN · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kMIX / sTURN · 0.25 / 0.1 | iCLK / iIN · 1.008 / 0.1 |
| screw | kTIME / M3-1 · 5.0 / 0.05 | kFB / M3-1 · 9.0 / 0.05 |
| span | sTURN / kTIME · 22.422007 / 0 | sTURN / kTIME · 55.768375 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sTURN · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sTURN · -5.3498 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sTURN · -3.5199 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kMIX / sTURN · -1.6312 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFB / neighbour · -0.4141 / 0.05 |
