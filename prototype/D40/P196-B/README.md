# P196-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a roll come to rest without a final burst? Set SIZE 220 Hz, SLOPE one, BOUNCE .5 and RING 2 s. Pulse DROP and follow OUT. Set FELT .1 and send CATCH after 90 ms. Subtract felt before bounding restitution to .05… .8. Catch wins over DROP and removes only flight energy.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold SLOPE with the thumb and roll SIZE or FELT along the right column. Try Play for two independent hands. Put the right hand on SLOPE. Reach across to SIZE above the fan of leads. Set FELT separately before returning to the stroke. Prefer to lift the marble while retaining the struck rails.

## Try to reject the choice

With all leads hanging, sweep SLOPE to both ends while operating FELT. Reject a snag, hidden legend or unintended change. Expect impacts at 0 and 80 ms, none at 112 ms and uninterrupted rail loss.

[Image assessment](../review.md#p196-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold SLOPE with the thumb and roll SIZE or FELT along the right column.

Try SLOPE with SIZE, SLOPE with FELT. Release the grip to read the marks. Closest simultaneous clearance in mm is kBOUNCE / sSLOPE · 0.25 / 0.1.

Patch top to bottom at left. DROP → IN → CATCH → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on SLOPE. Reach across to SIZE above the fan of leads. Set FELT separately before returning to the stroke.

Try SLOPE with SIZE, SLOPE with FELT. Release the grip to read the marks. Closest simultaneous clearance in mm is kFELT / sSLOPE · 2.90869 / 0.1.

Patch left to right below the hands. DROP → IN → CATCH → OUT. Drop leads vertically. Vertical leads cover 38.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P196-B.md) · [All 186 fitted instances](../../C40/P196-B.csv) · [BOM](../../C40/P196-B-bom.md)

Parsed circuit digest `065eb5f15e50b5777d0f96a99ec67f2748d0e30a16dd675e7c9373fd668ea147`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iDROP | tipDROP | DROP | Start or replace falling marble | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 18.567, 108 |
| kSIZE | partkSIZE | SIZE | Shorten rail for 110…550 Hz root | 36.02, 19.0 | 9.5, 20 |
| sSLOPE | partsSLOPE | SLOPE | Increase horizontal travel 0…2 rails per bounce | 21.27, 57 | 44.5, 53 |
| kBOUNCE | partkBOUNCE | BOUNCE | Set restitution 0.2…0.8 | 36.02, 47.0 | 27.5, 74 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iCATCH | tipCATCH | CATCH | Stop future impacts | 5.45, 79.0 | 31.933, 108 |
| kFELT | partkFELT | FELT | Reduce restitution by 0…0.15 | 36.02, 103.0 | 27.5, 34 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBOUNCE / neighbour · 0.3 / 0.05 | iDROP / neighbour · 0.2 / 0.05 |
| body | iCATCH / support · 0.6 / 0.05 | iDROP / support · 0.35 / 0.05 |
| column | iCATCH / iIN · 30.0 / 13.68 | — |
| drape | iDROP / sSLOPE · 8.32 / 0.1 | iCATCH / kBOUNCE · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSLOPE SLOPE / iCATCH CATCH · 3.7932 / 0.05 | oOUT OUT / iCATCH CATCH · 6.2234 / 0.05 |
| legend | iDROP DROP / iDROP · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBOUNCE / sSLOPE · 5.4 / 0.1 | kFELT / sSLOPE · 8.05869 / 0.1 |
| plug | iIN / sSLOPE · 7.47 / 0.1 | iCATCH / iIN · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBOUNCE / sSLOPE · 0.25 / 0.1 | kFELT / sSLOPE · 2.90869 / 0.1 |
| screw | kSIZE / M3-1 · 4.0 / 0.05 | iDROP / M3-2 · 9.5 / 0.05 |
| span | sSLOPE / kFELT · 41.999008 / 0 | sSLOPE / kSIZE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -9.6506 / 0.1 | column · iCATCH / iDROP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -7.9907 / 0.1 | column · iCATCH / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -6.3634 / 0.1 | column · iCATCH / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -4.7361 / 0.1 | column · iCATCH / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBOUNCE / sSLOPE · -3.0567 / 0.1 | column · iCATCH / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kBOUNCE / sSLOPE · -1.3839 / 0.1 | adjacent · kRING / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRING / neighbour · -0.4745 / 0.05 |
