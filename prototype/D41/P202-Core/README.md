# P202-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I pull the recording behind the playback without winding the reader into live data? Send two unequal swells into IN. Return OUT. Set TIME to 160 ms, FB to .3 and PULL high. Hold GRAB for a second. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Hold PULL near the blend end while the other hand sets the coasting interval. Trace the cable path first. Try PULL with TIME, PULL with FB, PULL with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sPULL · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up PULL beside the cable column. Pinch TIME then FB on the right and descend to MIX. Play changes the grip sequence. Straddle PULL with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Track unwrapped write minus read at minimum TIME during a long hold and immediate release. Reject a gap below 64 frames or recovery beyond 3 s.

[Image assessment](../review.md#p202-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up PULL beside the cable column. Pinch TIME then FB on the right and descend to MIX.

Try PULL with TIME, PULL with FB, PULL with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sPULL · 0.25 / 0.1.

Patch top to bottom at left. IN → GRAB → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle PULL with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try PULL with TIME, PULL with FB, PULL with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sPULL · 3.692443 / 0.1.

Patch left to right below the hands. IN → GRAB → OUT. Drop leads vertically. Vertical leads cover 24.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P202-Core.md) · [All 175 fitted instances](../../C41/P202-Core.csv) · [BOM](../../C41/P202-Core-bom.md)

Parsed circuit digest `9ff93e0107242b9432859adf4657ea9182625e9add5d67ae4e6b8fd0d728053c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iGRAB | tipGRAB | GRAB | Slow recording | 5.45, 64.0 | 25.25, 108 |
| kTIME | partkTIME | TIME | Set target gap | 31, 20 | 9.3, 21 |
| sPULL | partsPULL | PULL | Increase braking | 16.25, 78 | 25.25, 53 |
| kFB | partkFB | FB | Feed read to record | 31, 70 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFB / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iGRAB / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iGRAB / iIN · 45.0 / 13.68 | — |
| drape | iGRAB / sPULL · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPULL PULL / oOUT OUT · 1.662 / 0.05 | sPULL PULL / kMIX MIX · 10.3088 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kFB / sPULL · 5.4 / 0.1 | kMIX / sPULL · 8.842443 / 0.1 |
| plug | iGRAB / sPULL · 2.45 / 0.1 | iGRAB / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFB / sPULL · 0.25 / 0.1 | kMIX / sPULL · 3.692443 / 0.1 |
| screw | kTIME / M3-1 · 5.0 / 0.05 | kFB / M3-1 · 9.0 / 0.05 |
| span | sPULL / kTIME · 30.279688 / 0 | sPULL / kTIME · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sPULL · -9.0466 / 0.1 | column · iGRAB / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sPULL · -7.1799 / 0.1 | column · iGRAB / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sPULL · -5.3498 / 0.1 | adjacent · kFB / neighbour · -4.396 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sPULL · -3.5199 / 0.1 | adjacent · kFB / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFB / sPULL · -1.6312 / 0.1 | adjacent · kFB / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFB / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kFB / neighbour · -0.6539 / 0.05 |
