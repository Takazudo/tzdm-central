# P196-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a roll come to rest without a final burst? Set SIZE 220 Hz, SLOPE one, BOUNCE .5 and RING 2 s. Pulse DROP and follow OUT. Hold TILT +5 V and monitor HIT. Clip stride to two, emit one auxiliary click per accepted impact before the rail mix.

Choose Compact at 8 HP to save 3 HP. Run leads down the left seam. Hold SLOPE with the thumb and roll SIZE or RING along the right column. Try Play for two independent hands. Put the right hand on SLOPE. Reach across to SIZE above the fan of leads. Set RING separately before returning to the stroke. Keep for triggering a separate rhythmic comparison.

## Try to reject the choice

With all leads hanging, sweep SLOPE to both ends while operating RING. Reject a snag, hidden legend or unintended change. Require indices 0,2,1 and seven clicks. Reject any extra click when the speed threshold suppresses a flight.

[Image assessment](../review.md#p196-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run leads down the left seam. Hold SLOPE with the thumb and roll SIZE or RING along the right column.

Try SLOPE with SIZE, SLOPE with RING. Release the grip to read the marks. Closest simultaneous clearance in mm is kBOUNCE / sSLOPE · 0.25 / 0.1.

Patch top to bottom at left. DROP → IN → TILT → OUT → HIT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on SLOPE. Reach across to SIZE above the fan of leads. Set RING separately before returning to the stroke.

Try SLOPE with SIZE, SLOPE with RING. Release the grip to read the marks. Closest simultaneous clearance in mm is iDROP / iIN · 1.27 / 0.1.

Patch left to right below the hands. DROP → IN → TILT → OUT → HIT. Drop leads vertically. Vertical leads cover 42.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P196-A.md) · [All 194 fitted instances](../../C40/P196-A.csv) · [BOM](../../C40/P196-A-bom.md)

Parsed circuit digest `7b8115ca2fd3cd04fce66b6ae852f6bee6f4b3da095d0fc4e291b50ec81c7793`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iDROP | tipDROP | DROP | Start or replace falling marble | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 41.5 | 16.47, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 31.0, 19.0 | 9.5, 20 |
| sSLOPE | partsSLOPE | SLOPE | Increase horizontal travel 0…2 rails per bounce | 16.25, 57 | 49.48, 53 |
| kBOUNCE | partkBOUNCE | BOUNCE | Set restitution 0.2…0.8 | 31.0, 61.0 | 32.48, 74 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 31.0, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iTILT | tipTILT | TILT | Offset travel by ±1 rail | 5.45, 64.0 | 27.74, 108 |
| oHIT | partoHIT | HIT | Click per impact | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBOUNCE / neighbour · 0.3 / 0.05 | iDROP / neighbour · 0.2 / 0.05 |
| body | iDROP / support · 0.6 / 0.05 | iDROP / support · 0.35 / 0.05 |
| column | iDROP / iIN · 22.5 / 13.68 | — |
| drape | iDROP / sSLOPE · 3.3 / 0.1 | iTILT / kBOUNCE · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSLOPE SLOPE / oOUT OUT · 0.1788 / 0.05 | oOUT OUT / iTILT TILT · 5.8952 / 0.05 |
| legend | iDROP DROP / iDROP · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBOUNCE / sSLOPE · 5.4 / 0.1 | kBOUNCE / sSLOPE · 8.5961 / 0.1 |
| plug | iTILT / sSLOPE · 2.45 / 0.1 | iDROP / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBOUNCE / sSLOPE · 0.25 / 0.1 | iDROP / iIN · 1.27 / 0.1 |
| screw | kSIZE / M3-1 · 4.0 / 0.05 | iDROP / M3-2 · 9.5 / 0.05 |
| span | sSLOPE / kRING · 41.999008 / 0 | sSLOPE / kSIZE · 42.338505 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -9.0466 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -7.1799 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -5.3498 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -3.5199 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBOUNCE / sSLOPE · -1.6312 / 0.1 | column · iDROP / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iDROP / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDROP / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRING / neighbour · -0.3527 / 0.05 |
