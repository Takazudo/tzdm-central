# P226-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I replace just the last hit on a loop without erasing its pickup? Patch IN and quarter pulses to CLK at 150 BPM. Set LEN two, gate PUNCH over the last eighth and lift OVER on pass two. Monitor OUT. Select HALF and stretch SEAM. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Set LEN before punching and pull OVER toward MIX to check the stored pass. Trace the cable path first. Try OVER with LEN, OVER with HALF, OVER with MIX, SEAM with OVER. Release the grip to read the marks. Closest simultaneous clearance in mm is kSEAM / sOVER · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up OVER beside the cable column. Pinch LEN then HALF on the right and descend to MIX. Play changes the grip sequence. Straddle OVER with LEN and HALF. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject changed words outside two disjoint punches or a period other than 800 ms at the starting tempo. Reject a second subdivision, changed stored samples after a fade or a step at wrap.

[Image assessment](../review.md#p226-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up OVER beside the cable column. Pinch LEN then HALF on the right and descend to MIX.

Try OVER with LEN, OVER with HALF, OVER with MIX, SEAM with OVER. Release the grip to read the marks. Closest simultaneous clearance in mm is kSEAM / sOVER · 0.25 / 0.1.

Patch top to bottom at left. PUNCH → IN → CLK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle OVER with LEN and HALF. Ride the stroke with a thumb and reach right for MIX above the leads.

Try OVER with LEN, OVER with HALF, OVER with MIX, SEAM with OVER. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iPUNCH · 3.3 / 0.1.

Patch left to right below the hands. IN → PUNCH → CLK → OUT. Drop leads vertically. Vertical leads cover 40.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P226-B.md) · [All 184 fitted instances](../../C46/P226-B.csv) · [BOM](../../C46/P226-B-bom.md)

Parsed circuit digest `2f05906b01f7ad1c61759ea32e808656af58b2fc31cca889ba48e3b9e41e2790`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49.0 | 5.3, 108 |
| iPUNCH | tipPUNCH | PUNCH | Enable overdub | 5.45, 19.0 | 18.6, 108 |
| iCLK | tipCLK | CLK | Quarter edge | 5.45, 79.0 | 31.9, 108 |
| kLEN | partkLEN | LEN | Loop quarters | 31, 19 | 9.3, 21 |
| sOVER | partsOVER | OVER | New fraction | 16.25, 72 | 25.25, 45 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 102 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| tHALF | swHALF.panel | HALF · FULL · HALF | Length ratio | 31, 47 | 41.2, 24 |
| kSEAM | partkSEAM | SEAM | Playback taper | 31, 76 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 30.0 / 13.68 | — |
| drape | iCLK / sOVER · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tHALF FULL / tHALF HALF · 0.7725 / 0.05 | tHALF FULL / tHALF HALF · 0.7725 / 0.05 |
| legend | tHALF FULL / tHALF · 0.12465 / 0.05 | tHALF FULL / tHALF · 0.12465 / 0.05 |
| motion | kSEAM / sOVER · 5.4 / 0.1 | kLEN / sOVER · 8.842443 / 0.1 |
| plug | iCLK / sOVER · 2.45 / 0.1 | iCLK / iPUNCH · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSEAM / sOVER · 0.25 / 0.1 | iCLK / iPUNCH · 3.3 / 0.1 |
| screw | kLEN / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sOVER / kLEN · 35.174324 / 0 | sOVER / kMIX · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSEAM / sOVER · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEAM / sOVER · -7.1799 / 0.1 | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEAM / sOVER · -5.3498 / 0.1 | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEAM / sOVER · -3.5199 / 0.1 | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSEAM / sOVER · -1.6312 / 0.1 | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -0.6539 / 0.05 |
