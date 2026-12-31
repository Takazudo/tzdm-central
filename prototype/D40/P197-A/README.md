# P197-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a stationary hand silence friction without muting the bowl? Set BASE 220 Hz, GRIP .125, SPEED one turn/s and DEC 2 s. Hold RUB and monitor OUT. Add RATE +2.5 V and monitor SLIP. Clamp speed after offset and tap the slip event before injection.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold SPEED with the thumb and roll BASE or DEC along the right column. Try Play for two independent hands. Put the right hand on SPEED. Reach across to BASE above the fan of leads. Set DEC separately before returning to the stroke. Prefer for measuring the cadence independently of pitch.

## Try to reject the choice

With all leads hanging, sweep SPEED to both ends while operating DEC. Reject a snag, hidden legend or unintended change. Require 16 clicks per second at two turns/s and no click for partial strain.

[Image assessment](../review.md#p197-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold SPEED with the thumb and roll BASE or DEC along the right column.

Try SPEED with BASE, SPEED with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is kGRIP / sSPEED · 0.25 / 0.1.

Patch top to bottom at left. IN → RUB → RATE → OUT → SLIP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on SPEED. Reach across to BASE above the fan of leads. Set DEC separately before returning to the stroke.

Try SPEED with BASE, SPEED with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iRUB · 1.27 / 0.1.

Patch left to right below the hands. IN → RUB → RATE → OUT → SLIP. Drop leads vertically. Vertical leads cover 43.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P197-A.md) · [All 194 fitted instances](../../C40/P197-A.csv) · [BOM](../../C40/P197-A-bom.md)

Parsed circuit digest `39028c9e0b2fa24d4f35ba3d334b865896cc13fb417f9869f00e297ab4fef088`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iRUB | tipRUB | RUB | Supply rubbing pressure while high | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sSPEED | partsSPEED | SPEED | Set angular speed 0…4 turns/s | 21.27, 57 | 49.48, 53 |
| kGRIP | partkGRIP | GRIP | Set slip threshold 0.05…0.25 turn | 36.02, 61.0 | 32.48, 74 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iRATE | tipRATE | RATE | Offset speed by ±2 turns/s | 5.45, 64.0 | 27.74, 108 |
| oSLIP | partoSLIP | SLIP | Click at each release | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iRUB · 22.5 / 13.68 | — |
| drape | iIN / sSPEED · 8.32 / 0.1 | iRATE / kGRIP · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPEED SPEED / oOUT OUT · 3.0624 / 0.05 | oOUT OUT / iRATE RATE · 5.3504 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kGRIP / sSPEED · 5.4 / 0.1 | kGRIP / sSPEED · 8.5961 / 0.1 |
| plug | iRATE / sSPEED · 7.47 / 0.1 | iIN / iRUB · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGRIP / sSPEED · 0.25 / 0.1 | iIN / iRUB · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSPEED / kDEC · 41.999008 / 0 | sSPEED / kBASE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kGRIP / sSPEED · -9.6506 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kGRIP / sSPEED · -7.9907 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kGRIP / sSPEED · -6.3634 / 0.1 | column · iIN / iRUB · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kGRIP / sSPEED · -4.7361 / 0.1 | column · iIN / iRUB · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kGRIP / sSPEED · -3.0567 / 0.1 | column · iIN / iRUB · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kGRIP / sSPEED · -1.3839 / 0.1 | column · iIN / iRUB · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRUB · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
