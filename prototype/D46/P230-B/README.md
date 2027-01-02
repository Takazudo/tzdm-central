# P230-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I let an external effect answer in the next bar while returning to fresh dry sound? Feed IN, patch SEND through an external processor at unity to RET, clock TAKE at 150 BPM. DELAY zero, FADE 80 ms. Compare OUT through two bars. Select TRAIL and lower LIMIT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Watch the return lead while sweeping FADE from the delay grip toward dry. Trace the cable path first. Try FADE with DELAY, FADE with TRAIL, FADE with MIX, LIMIT with FADE. Release the grip to read the marks. Closest simultaneous clearance in mm is kDELAY / sFADE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up FADE beside the cable column. Pinch DELAY then TRAIL on the right and descend to MIX. Play changes the grip sequence. Straddle FADE with DELAY and TRAIL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject recapture during release, a send dependent on RET, a stale playback after disconnected capture or a release outside the next bar. Reject a tail crossing into capture or a multiplier beyond LIMIT.

[Image assessment](../review.md#p230-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up FADE beside the cable column. Pinch DELAY then TRAIL on the right and descend to MIX.

Try FADE with DELAY, FADE with TRAIL, FADE with MIX, LIMIT with FADE. Release the grip to read the marks. Closest simultaneous clearance in mm is kDELAY / sFADE · 0.25 / 0.1.

Patch top to bottom at left. RET → IN → SEND → OUT → TAKE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle FADE with DELAY and TRAIL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try FADE with DELAY, FADE with TRAIL, FADE with MIX, LIMIT with FADE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iRET · 1.22 / 0.1.

Patch left to right below the hands. IN → RET → TAKE → SEND → OUT. Drop leads vertically. Vertical leads cover 41.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P230-B.md) · [All 195 fitted instances](../../C46/P230-B.csv) · [BOM](../../C46/P230-B-bom.md)

Parsed circuit digest `ffc3f857fb02120eb1caad9a9f256b667f3891a458ee571669ff87690ecdfef4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iRET | tipRET | RET | External answer | 5.45, 19.0 | 16.52, 108 |
| iTAKE | tipTAKE | TAKE | Quarter clock | 5.45, 109.0 | 27.74, 108 |
| kDELAY | partkDELAY | DELAY | Release offset | 31, 19 | 9.3, 21 |
| sFADE | partsFADE | FADE | Handover | 16.25, 34 | 27.74, 45 |
| kMIX | partkMIX | MIX | Dry to timed insert | 31, 102 | 46.18, 65 |
| oSEND | partoSEND | SEND | Quarter gain from IN | 5.45, 64.0 | 38.96, 108 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 86.5 | 50.18, 108 |
| tTRAIL | swTRAIL.panel | TRAIL · NORM · TRAIL | Release length | 31, 47 | 46.18, 24 |
| kLIMIT | partkLIMIT | LIMIT | Return ceiling | 31, 76 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDELAY / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iRET · 22.5 / 13.68 | — |
| drape | iIN / sFADE · 3.3 / 0.1 | iIN / kLIMIT · 21.249031 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFADE FADE / oSEND SEND · 0.686 / 0.05 | tTRAIL NORM / tTRAIL TRAIL · 0.71475 / 0.05 |
| legend | tTRAIL NORM / tTRAIL · 0.11475 / 0.05 | tTRAIL NORM / tTRAIL · 0.11475 / 0.05 |
| motion | kDELAY / sFADE · 5.4 / 0.1 | kMIX / sFADE · 9.691956 / 0.1 |
| plug | iIN / sFADE · 2.45 / 0.1 | iIN / iRET · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDELAY / sFADE · 0.25 / 0.1 | iIN / iRET · 1.22 / 0.1 |
| screw | kDELAY / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sFADE / kMIX · 20.453415 / 0 | kLIMIT / sFADE · 55.209478 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -9.0466 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -7.1799 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -5.3498 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -3.5199 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDELAY / sFADE · -1.6312 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDELAY / neighbour · -0.5348 / 0.05 |
