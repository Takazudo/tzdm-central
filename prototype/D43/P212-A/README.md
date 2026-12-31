# P212-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the next pulse restore a low notch without announcing the top of the sweep? Feed bright noise to IN, CLK at 150 BPM. Set RATE at 2, PEAK halfway. Advance STEP on OUT. Pulse HOME mid-cycle. Use WRAP as an external clock. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Keep STEP high beside RATE to count notches before adding PEAK. Trace the cable path first. Try STEP with RATE, STEP with PEAK, STEP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sSTEP · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up STEP beside the cable column. Pinch RATE then PEAK on the right and descend to MIX. Play changes the grip sequence. Straddle STEP with RATE and PEAK. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare energy at a phase wrap with neighbouring steps. Reject a reset impulse or an exposed low bank before the previous one fades. Reject a wrap on HOME or a missing pulse on an actual top crossing.

[Image assessment](../review.md#p212-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up STEP beside the cable column. Pinch RATE then PEAK on the right and descend to MIX.

Try STEP with RATE, STEP with PEAK, STEP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sSTEP · 0.25 / 0.1.

Patch top to bottom at left. CLK → IN → OUT → WRAP → HOME. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle STEP with RATE and PEAK. Ride the stroke with a thumb and reach right for MIX above the leads.

Try STEP with RATE, STEP with PEAK, STEP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iHOME · 1.22 / 0.1.

Patch left to right below the hands. IN → CLK → HOME → OUT → WRAP. Drop leads vertically. Vertical leads cover 43.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P212-A.md) · [All 191 fitted instances](../../C43/P212-A.csv) · [BOM](../../C43/P212-A-bom.md)

Parsed circuit digest `a5e4afdded96e7d371398af30225f40e343674ebbfabd296d4fc86d2a2f3fb45`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 36 | 5.3, 108 |
| iCLK | tipCLK | CLK | Advance one notch | 5.45, 19 | 16.52, 108 |
| kRATE | partkRATE | RATE | Step multiplier | 31, 20 | 9.3, 21 |
| sSTEP | partsSTEP | STEP | Set increment | 16.25, 34 | 27.74, 38 |
| kPEAK | partkPEAK | PEAK | Set cancellation | 31, 57 | 46.18, 21 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 66 | 38.96, 108 |
| iHOME | tipHOME | HOME | Return to origin | 5.45, 109 | 27.74, 108 |
| oWRAP | partoWRAP | WRAP | Notify crossing | 5.45, 92 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kMIX / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 17.0 / 13.68 | — |
| drape | iCLK / sSTEP · 3.3 / 0.1 | kMIX / oWRAP · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSTEP STEP / oOUT OUT · 2.6788 / 0.05 | oWRAP WRAP / oOUT OUT · 4.4532 / 0.05 |
| legend | iCLK CLK / iCLK · 0.6716 / 0.05 | oWRAP WRAP / oWRAP · 0.6116 / 0.05 |
| motion | kRATE / sSTEP · 5.4 / 0.1 | kPEAK / sSTEP · 9.172853 / 0.1 |
| plug | iCLK / sSTEP · 2.45 / 0.1 | iCLK / iHOME · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sSTEP · 0.25 / 0.1 | iCLK / iHOME · 1.22 / 0.1 |
| screw | kRATE / M3-1 · 5.0 / 0.05 | kPEAK / M3-1 · 6.0 / 0.05 |
| span | sSTEP / kMIX · 23.405729 / 0 | sSTEP / kMIX · 47.701692 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sSTEP · -9.0466 / 0.1 | column · iCLK / iHOME · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sSTEP · -7.1799 / 0.1 | column · iCLK / iHOME · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sSTEP · -5.3498 / 0.1 | column · iCLK / iHOME · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sSTEP · -3.5199 / 0.1 | column · iCLK / iHOME · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sSTEP · -1.6312 / 0.1 | column · iCLK / iHOME · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iHOME · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iHOME · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kMIX / neighbour · -0.5348 / 0.05 |
