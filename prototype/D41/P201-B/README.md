# P201-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the third answer cross the room without slowing the other two? Feed one short knock to IN, monitor L and R, clock 150 BPM into CLK, TIME at half a beat and FB at .5. Raise TURN from zero to full. Hold CUT through a third reply with SLOW halfway. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach from TIME to TURN, then trim FB while checking the alternating sides. Trace the cable path first. Try TURN with TIME, TURN with FB, TURN with MIX, SLOW with TURN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sTURN · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up TURN beside the cable column. Pinch TIME then FB on the right and descend to MIX. Play changes the grip sequence. Straddle TURN with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Follow six knocks across a change to 120 BPM. Reject a right arrival on 2 or 4 or loss of repeat 6. Reject loss of the fourth reply or an abrupt mute at long SLOW.

[Image assessment](../review.md#p201-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up TURN beside the cable column. Pinch TIME then FB on the right and descend to MIX.

Try TURN with TIME, TURN with FB, TURN with MIX, SLOW with TURN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sTURN · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → CUT → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle TURN with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try TURN with TIME, TURN with FB, TURN with MIX, SLOW with TURN. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iCUT · 1.22 / 0.1.

Patch left to right below the hands. IN → CLK → CUT → L → R. Drop leads vertically. Vertical leads cover 38.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P201-B.md) · [All 195 fitted instances](../../C41/P201-B.csv) · [BOM](../../C41/P201-B-bom.md)

Parsed circuit digest `3edf2d3b72bd43e8b33a234c6f1cb94b3196484efd40513e5ab4f91ba0274112`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set beat | 5.45, 41.5 | 16.52, 108 |
| kTIME | partkTIME | TIME | Choose return spacing | 31, 19 | 9.3, 21 |
| sTURN | partsTURN | TURN | Place every third return | 16.25, 43 | 27.74, 49 |
| kFB | partkFB | FB | Feed all lines | 31, 47 | 46.18, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 102 | 46.18, 77 |
| oL | partoL | L | Left after MIX | 5.45, 86.5 | 38.96, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 50.18, 108 |
| iCUT | tipCUT | CUT | Suppress third monitor | 5.45, 64.0 | 27.74, 108 |
| kSLOW | partkSLOW | SLOW | Lengthen mute | 31, 76 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFB / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iCUT · 22.5 / 13.68 | — |
| drape | iCLK / sTURN · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTURN TURN / iCUT CUT · 4.7164 / 0.05 | iCUT CUT / iCLK CLK · 6.15 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kFB / sTURN · 5.4 / 0.1 | kFB / sTURN · 11.508957 / 0.1 |
| plug | iCLK / sTURN · 2.45 / 0.1 | iCLK / iCUT · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFB / sTURN · 0.25 / 0.1 | iCLK / iCUT · 1.22 / 0.1 |
| screw | kTIME / M3-1 · 4.0 / 0.05 | kFB / M3-1 · 9.0 / 0.05 |
| span | sTURN / kMIX · 29.299108 / 0 | sTURN / kTIME · 57.983023 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -7.1799 / 0.1 | column · iCLK / iCUT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -5.3498 / 0.1 | column · iCLK / iCUT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sTURN · -3.5199 / 0.1 | column · iCLK / iCUT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFB / sTURN · -1.6312 / 0.1 | column · iCLK / iCUT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iCUT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iCUT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFB / neighbour · -0.5348 / 0.05 |
