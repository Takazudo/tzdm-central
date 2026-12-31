# P197-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a stationary hand silence friction without muting the bowl? Set BASE 220 Hz, GRIP .125, SPEED one turn/s and DEC 2 s. Hold RUB and monitor OUT. Add RATE +2.5 V and monitor SLIP. Clamp speed after offset and tap the slip event before injection.

Choose Compact at 9 HP to save 2 HP. Keep slide speed and slip threshold under separate fingers. Start at BASE, then pinch between SPEED and GRIP in the left finger column. Find GRIP level with the centre of SPEED. Try Play for two independent hands. Set BASE at the top. Move SPEED with the left hand, keeping the other hand on GRIP, 37 mm below the centre of SPEED. The low rail takes the leads outside both arcs. Prefer for measuring the cadence independently of pitch.

## Try to reject the choice

With all leads hanging, sweep SPEED to both ends while operating GRIP. Reject a snag, hidden legend or unintended change. Require 16 clicks per second at two turns/s and no click for partial strain.

[Image assessment](../review.md#p197-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Keep slide speed and slip threshold under separate fingers. Start at BASE, then pinch between SPEED and GRIP in the left finger column. Find GRIP level with the centre of SPEED.

Try SPEED with BASE, SPEED with GRIP. Release the grip to read the marks. Closest simultaneous clearance in mm is kGRIP / sSPEED · 0.25 / 0.1.

Patch top to bottom at right. IN → RUB → RATE → OUT → SLIP. Drop leads vertically. Vertical leads cover 21.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move SPEED with the left hand, keeping the other hand on GRIP, 37 mm below the centre of SPEED. The low rail takes the leads outside both arcs.

Try SPEED with BASE, SPEED with GRIP. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iRUB · 1.27 / 0.1.

Patch left to right below the hands. IN → RUB → RATE → OUT → SLIP. Drop leads vertically. Vertical leads cover 43.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P197-A.md) · [All 194 fitted instances](../../C40/P197-A.csv) · [BOM](../../C40/P197-A-bom.md)

Parsed circuit digest `9f75c368929ce1a5c2516d55c4e5beaecf45da080b1915a973fd6c66a963c62e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iRUB | tipRUB | RUB | Supply rubbing pressure while high | 39.87, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sSPEED | partsSPEED | SPEED | Set angular speed 0…4 turns/s | 24.05, 81 | 6.0, 38 |
| kGRIP | partkGRIP | GRIP | Set slip threshold 0.05…0.25 turn | 9.3, 81 | 23.0, 75 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 45.98, 45 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iRATE | tipRATE | RATE | Offset speed by ±2 turns/s | 39.87, 64.0 | 27.74, 108 |
| oSLIP | partoSLIP | SLIP | Click at each release | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iRUB · 22.5 / 13.68 | — |
| drape | iIN / sSPEED · 8.32 / 0.1 | iRATE / kGRIP · 22.33868 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPEED SPEED / oSLIP SLIP · 2.2012 / 0.05 | oOUT OUT / iRATE RATE · 5.3504 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kGRIP / sSPEED · 5.4 / 0.1 | kBASE / kDEC · 13.0 / 0.1 |
| plug | oOUT / sSPEED · 7.47 / 0.1 | iIN / iRUB · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGRIP / sSPEED · 0.25 / 0.1 | iIN / iRUB · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sSPEED / kBASE · 26.354434 / 0 | sSPEED / kGRIP · 50.054004 / 0 |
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
