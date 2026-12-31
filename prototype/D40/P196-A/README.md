# P196-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a roll come to rest without a final burst? Set SIZE 220 Hz, SLOPE one, BOUNCE .5 and RING 2 s. Pulse DROP and follow OUT. Hold TILT +5 V and monitor HIT. Clip stride to two, emit one auxiliary click per accepted impact before the rail mix.

Choose Compact at 9 HP to save 2 HP. Adjust the return speed between changes of rail. Start at SIZE, then pinch between SLOPE and BOUNCE in the left finger column. Find BOUNCE 4 mm below the centre of SLOPE. Try Play for two independent hands. Set SIZE at the top. Move SLOPE with the left hand, keeping the other hand on BOUNCE, 28 mm above the centre of SLOPE. The low rail takes the leads outside both arcs. Keep for triggering a separate rhythmic comparison.

## Try to reject the choice

With all leads hanging, sweep SLOPE to both ends while operating BOUNCE. Reject a snag, hidden legend or unintended change. Require indices 0,2,1 and seven clicks. Reject any extra click when the speed threshold suppresses a flight.

[Image assessment](../review.md#p196-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Adjust the return speed between changes of rail. Start at SIZE, then pinch between SLOPE and BOUNCE in the left finger column. Find BOUNCE 4 mm below the centre of SLOPE.

Try SLOPE with SIZE, SLOPE with BOUNCE. Release the grip to read the marks. Closest simultaneous clearance in mm is kBOUNCE / sSLOPE · 0.25 / 0.1.

Patch top to bottom at right. DROP → IN → TILT → OUT → HIT. Drop leads vertically. Vertical leads cover 22.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set SIZE at the top. Move SLOPE with the left hand, keeping the other hand on BOUNCE, 28 mm above the centre of SLOPE. The low rail takes the leads outside both arcs.

Try SLOPE with SIZE, SLOPE with BOUNCE. Release the grip to read the marks. Closest simultaneous clearance in mm is iDROP / iIN · 1.27 / 0.1.

Patch left to right below the hands. DROP → IN → TILT → OUT → HIT. Drop leads vertically. Vertical leads cover 42.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P196-A.md) · [All 194 fitted instances](../../C40/P196-A.csv) · [BOM](../../C40/P196-A-bom.md)

Parsed circuit digest `e74b0c7104afef7bffd98a4d97c5f79f1c26fbdd8e40ae9b23dcbf4cd29af0f0`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iDROP | tipDROP | DROP | Start or replace falling marble | 39.87, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 41.5 | 16.47, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 9.3, 19 | 45.98, 20 |
| sSLOPE | partsSLOPE | SLOPE | Increase horizontal travel 0…2 rails per bounce | 24.05, 37 | 6.0, 64 |
| kBOUNCE | partkBOUNCE | BOUNCE | Set restitution 0.2…0.8 | 9.3, 41 | 23.0, 36 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 45.98, 53 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iTILT | tipTILT | TILT | Offset travel by ±1 rail | 39.87, 64.0 | 27.74, 108 |
| oHIT | partoHIT | HIT | Click per impact | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBOUNCE / neighbour · 0.3 / 0.05 | iDROP / neighbour · 0.2 / 0.05 |
| body | iDROP / support · 0.6 / 0.05 | iDROP / support · 0.35 / 0.05 |
| column | iDROP / iIN · 22.5 / 13.68 | — |
| drape | iDROP / sSLOPE · 8.32 / 0.1 | iDROP / sSLOPE · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSLOPE SLOPE / iTILT TILT · 3.2392 / 0.05 | oOUT OUT / iTILT TILT · 5.8952 / 0.05 |
| legend | iDROP DROP / iDROP · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBOUNCE / sSLOPE · 5.4 / 0.1 | kBOUNCE / sSLOPE · 11.9 / 0.1 |
| plug | iIN / sSLOPE · 7.47 / 0.1 | iDROP / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBOUNCE / sSLOPE · 0.25 / 0.1 | iDROP / iIN · 1.27 / 0.1 |
| screw | iDROP / M3-1 · 8.0 / 0.05 | kSIZE / M3-1 · 5.0 / 0.05 |
| span | sSLOPE / kSIZE · 68.625215 / 0 | sSLOPE / kSIZE · 33.52299 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -9.6506 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -7.9907 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -6.3634 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -4.7361 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBOUNCE / sSLOPE · -3.0567 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -1.3839 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDROP / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRING / neighbour · -0.3527 / 0.05 |
