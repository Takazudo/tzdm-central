# P212-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the next pulse restore a low notch without announcing the top of the sweep? Feed bright noise to IN, CLK at 150 BPM. Set RATE at 2, PEAK halfway. Advance STEP on OUT. Select DOWN and increase GLIDE. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Keep STEP high beside RATE to count notches before adding PEAK. Trace the cable path first. Try STEP with RATE, STEP with PEAK, STEP with MIX, DOWN with STEP, GLIDE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kPEAK / sSTEP · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up STEP beside the cable column. Pinch RATE then PEAK on the right and descend to MIX. Play changes the grip sequence. Straddle STEP with RATE and PEAK. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Compare energy at a phase wrap with neighbouring steps. Reject a reset impulse or an exposed low bank before the previous one fades. Reject an upward first step or a glide longer than the next clock interval.

[Image assessment](../review.md#p212-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up STEP beside the cable column. Pinch RATE then PEAK on the right and descend to MIX.

Try STEP with RATE, STEP with PEAK, STEP with MIX, DOWN with STEP, GLIDE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kPEAK / sSTEP · 0.25 / 0.1.

Patch top to bottom at left. CLK → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle STEP with RATE and PEAK. Ride the stroke with a thumb and reach right for MIX above the leads.

Try STEP with RATE, STEP with PEAK, STEP with MIX, DOWN with STEP, GLIDE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kPEAK / sSTEP · 1.545716 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 20.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P212-B.md) · [All 183 fitted instances](../../C43/P212-B.csv) · [BOM](../../C43/P212-B-bom.md)

Parsed circuit digest `926cbcfee563bccd21f1bcd91e5cebd8afa4f01f217da72d6c7a3f201fcd7a4c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Advance one notch | 5.45, 19.0 | 25.25, 108 |
| kRATE | partkRATE | RATE | Step multiplier | 31, 19 | 9.3, 21 |
| sSTEP | partsSTEP | STEP | Set increment | 16.25, 34 | 25.25, 38 |
| kPEAK | partkPEAK | PEAK | Set cancellation | 31, 40 | 41.2, 21 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| tDOWN | swDOWN.panel | DOWN · UP · DOWN | Select direction | 31, 61 | 9.3, 48 |
| kGLIDE | partkGLIDE | GLIDE | Extend slew | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGLIDE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 45.0 / 13.68 | — |
| drape | iCLK / sSTEP · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDOWN UP / tDOWN DOWN · 0.6905 / 0.05 | tDOWN UP / tDOWN DOWN · 0.6905 / 0.05 |
| legend | tDOWN UP / tDOWN · 0.12465 / 0.05 | tDOWN UP / tDOWN · 0.12465 / 0.05 |
| motion | kPEAK / sSTEP · 5.4 / 0.1 | kPEAK / sSTEP · 6.695716 / 0.1 |
| plug | iCLK / sSTEP · 2.45 / 0.1 | iCLK / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPEAK / sSTEP · 0.25 / 0.1 | kPEAK / sSTEP · 1.545716 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | kPEAK / M3-1 · 6.0 / 0.05 |
| span | sSTEP / kMIX · 19.468573 / 0 | sSTEP / kMIX · 48.453868 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kPEAK / sSTEP · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kPEAK / sSTEP · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kPEAK / sSTEP · -5.3498 / 0.1 | reach · kPEAK / sSTEP · -6.412397 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kPEAK / sSTEP · -3.5199 / 0.1 | reach · kPEAK / sSTEP · -4.864549 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kPEAK / sSTEP · -1.6312 / 0.1 | reach · kPEAK / sSTEP · -3.257957 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kPEAK / sSTEP · -1.651861 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kGLIDE / neighbour · -0.6539 / 0.05 |
