# P213-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single tone cluster lean both ways across a movable split? Feed a two-band burst to IN, RATE open, SPLIT 800 Hz. Set HIGH and LOW to zero then raise both to half on OUT. Sweep XCV slowly and route TOP separately. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Pair HIGH with a lowered LOW grip to compare opposite excursions. Trace the cable path first. Try HIGH with SPLIT, HIGH with LOW, HIGH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sHIGH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up HIGH beside the cable column. Pinch SPLIT then LOW on the right and descend to MIX. Play changes the grip sequence. Straddle HIGH with SPLIT and LOW. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. At rest subtract the delayed dry leg. Reject any residual or common bend direction at equal depths. Reject full-band TOP or a failed zero-travel null during a split sweep.

[Image assessment](../review.md#p213-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up HIGH beside the cable column. Pinch SPLIT then LOW on the right and descend to MIX.

Try HIGH with SPLIT, HIGH with LOW, HIGH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sHIGH · 0.25 / 0.1.

Patch top to bottom at left. RATE → IN → OUT → TOP → XCV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle HIGH with SPLIT and LOW. Ride the stroke with a thumb and reach right for MIX above the leads.

Try HIGH with SPLIT, HIGH with LOW, HIGH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iRATE · 1.22 / 0.1.

Patch left to right below the hands. IN → RATE → XCV → OUT → TOP. Drop leads vertically. Vertical leads cover 44.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P213-A.md) · [All 193 fitted instances](../../C43/P213-A.csv) · [BOM](../../C43/P213-A-bom.md)

Parsed circuit digest `6e59b39ebb5ac646d0aa967fe442040c374373efa55b2cae38bd650377d6ed94`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iRATE | tipRATE | RATE | Offset motion | 5.45, 19.0 | 16.52, 108 |
| kSPLIT | partkSPLIT | SPLIT | Crossover | 31, 26 | 9.3, 21 |
| sHIGH | partsHIGH | HIGH | Upper travel | 16.25, 34 | 27.74, 65 |
| kLOW | partkLOW | LOW | Lower travel | 31, 72 | 46.18, 43 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 64.0 | 38.96, 108 |
| iXCV | tipXCV | XCV | Move crossover | 5.45, 109.0 | 27.74, 108 |
| oTOP | partoTOP | TOP | Upper band only | 5.45, 86.5 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOW / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iRATE · 22.5 / 13.68 | — |
| drape | iIN / sHIGH · 3.3 / 0.1 | iXCV / sHIGH · 20.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sHIGH HIGH / oOUT OUT · 0.6788 / 0.05 | iXCV XCV / iRATE RATE · 5.1816 / 0.05 |
| legend | iRATE RATE / iRATE · 0.71 / 0.05 | iXCV XCV / iXCV · 0.6044 / 0.05 |
| motion | kSPLIT / sHIGH · 5.4 / 0.1 | kMIX / sHIGH · 9.09 / 0.1 |
| plug | iIN / sHIGH · 2.45 / 0.1 | iIN / iRATE · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPLIT / sHIGH · 0.25 / 0.1 | iIN / iRATE · 1.22 / 0.1 |
| screw | iXCV / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sHIGH / kMIX · 23.405729 / 0 | sHIGH / kSPLIT · 42.946828 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sHIGH · -9.0466 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sHIGH · -7.1799 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sHIGH · -5.3498 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sHIGH · -3.5199 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPLIT / sHIGH · -1.6312 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRATE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRATE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLOW / neighbour · -0.5348 / 0.05 |
