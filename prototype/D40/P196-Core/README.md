# P196-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a roll come to rest without a final burst? Set SIZE 220 Hz, SLOPE one, BOUNCE .5 and RING 2 s. Pulse DROP and follow OUT. Follow the first three bounce gaps after DROP. The gaps halve and the occupied rail cycles.

Choose Compact at 6 HP to save 3 HP. Adjust the return speed between changes of rail. Start at SIZE, then pinch between SLOPE and BOUNCE in the left finger column. Find BOUNCE 15 mm below the centre of SLOPE. Try Play for two independent hands. Set SIZE at the top. Move SLOPE with the left hand, keeping the other hand on BOUNCE, 2 mm above the centre of SLOPE. The low rail takes the leads outside both arcs. Keep for an accelerating roll with a finite end.

## Try to reject the choice

With all leads hanging, sweep SLOPE to both ends while operating BOUNCE. Reject a snag, hidden legend or unintended change. Require 100,50,25 ms and exactly seven impacts at .5. Reject any event after termination or growing total energy.

[Image assessment](../review.md#p196-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Adjust the return speed between changes of rail. Start at SIZE, then pinch between SLOPE and BOUNCE in the left finger column. Find BOUNCE 15 mm below the centre of SLOPE.

Try SLOPE with SIZE, SLOPE with BOUNCE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBOUNCE / sSLOPE · 0.4 / 0.1.

Patch left to right below the hands. DROP → IN → OUT. Drop leads vertically. Vertical leads cover 51.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set SIZE at the top. Move SLOPE with the left hand, keeping the other hand on BOUNCE, 2 mm above the centre of SLOPE. The low rail takes the leads outside both arcs.

Try SLOPE with SIZE, SLOPE with BOUNCE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBOUNCE / sSLOPE · 2.5 / 0.1.

Patch left to right below the hands. DROP → IN → OUT. Drop leads vertically. Vertical leads cover 31.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P196-Core.md) · [All 175 fitted instances](../../C40/P196-Core.csv) · [BOM](../../C40/P196-Core-bom.md)

Parsed circuit digest `590f318d1f9d66fc849b0a9222837c784800d6fde3f6afce530cfc547f04488e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iDROP | tipDROP | DROP | Start or replace falling marble | 5.2, 104 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 15.0, 108 | 22.66, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 9.1, 19 | 35.82, 20 |
| sSLOPE | partsSLOPE | SLOPE | Increase horizontal travel 0…2 rails per bounce | 24.0, 66 | 6.0, 38 |
| kBOUNCE | partkBOUNCE | BOUNCE | Set restitution 0.2…0.8 | 9.1, 81 | 23.0, 36 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 39 | 35.82, 53 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBOUNCE / neighbour · 0.1 / 0.05 | iDROP / neighbour · 0.2 / 0.05 |
| body | iDROP / iIN · 0.3 / 0.1 | iDROP / support · 0.35 / 0.05 |
| drape | iDROP / kBOUNCE · 12.328309 / 0.1 | kRING / oOUT · 44.167835 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iIN IN / iDROP DROP · 4.8536 / 0.05 | iIN IN / iDROP DROP · 12.5136 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBOUNCE / sSLOPE · 5.55 / 0.1 | kBOUNCE / sSLOPE · 7.65 / 0.1 |
| plug | iDROP / iIN · 0.584895 / 0.1 | iDROP / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBOUNCE / sSLOPE · 0.4 / 0.1 | kBOUNCE / sSLOPE · 2.5 / 0.1 |
| screw | kSIZE / M3-1 · 7.539095 / 0.05 | kSIZE / M3-1 · 5.0 / 0.05 |
| span | sSLOPE / kSIZE · 40.991622 / 0 | sSLOPE / kSIZE · 60.336873 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iDROP / iIN · 4.0 / 13.68 | column · iDROP / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iDROP / iIN · 4.0 / 13.68 | column · iDROP / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iDROP / iIN · 4.0 / 13.68 | reach · kBOUNCE / sSLOPE · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kBOUNCE / sSLOPE · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRING / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRING / neighbour · -0.5523 / 0.05 |
