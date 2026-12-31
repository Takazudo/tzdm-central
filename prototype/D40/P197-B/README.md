# P197-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a stationary hand silence friction without muting the bowl? Set BASE 220 Hz, GRIP .125, SPEED one turn/s and DEC 2 s. Hold RUB and monitor OUT. Set WET .075 and apply BRAKE at 350 ms. Increase threshold to .2 turns. Brake clears accumulated travel and blocks rubbing while held, leaving stored sound.

Choose Compact at 9 HP to save 1 HP. Keep slide speed and slip threshold under separate fingers. Start at BASE, then pinch between SPEED and WET in the left finger column. Find WET 6 mm above the centre of SPEED. Try Play for two independent hands. Set BASE at the top. Move SPEED with the left hand, keeping the other hand on WET, 14 mm below the centre of SPEED. The low rail takes the leads outside both arcs. Keep for interrupted wet-finger gestures.

## Try to reject the choice

With all leads hanging, sweep SPEED to both ends while operating WET. Reject a snag, hidden legend or unintended change. Require one slip at 200 ms and a full .2 turn before another after release.

[Image assessment](../review.md#p197-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Keep slide speed and slip threshold under separate fingers. Start at BASE, then pinch between SPEED and WET in the left finger column. Find WET 6 mm above the centre of SPEED.

Try SPEED with BASE, SPEED with WET. Release the grip to read the marks. Closest simultaneous clearance in mm is kWET / sSPEED · 0.25 / 0.1.

Patch top to bottom at right. IN → RUB → BRAKE → OUT. Drop leads vertically. Vertical leads cover 19.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set BASE at the top. Move SPEED with the left hand, keeping the other hand on WET, 14 mm below the centre of SPEED. The low rail takes the leads outside both arcs.

Try SPEED with BASE, SPEED with WET. Release the grip to read the marks. Closest simultaneous clearance in mm is kWET / sSPEED · 2.5 / 0.1.

Patch left to right below the hands. IN → RUB → BRAKE → OUT. Drop leads vertically. Vertical leads cover 37.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P197-B.md) · [All 186 fitted instances](../../C40/P197-B.csv) · [BOM](../../C40/P197-B-bom.md)

Parsed circuit digest `bfd167559b42040511342a00e3b3ae488ffb06898adcf092576e4423ff634595`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iRUB | tipRUB | RUB | Supply rubbing pressure while high | 39.87, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sSPEED | partsSPEED | SPEED | Set angular speed 0…4 turns/s | 24.05, 81 | 6.0, 38 |
| kGRIP | partkGRIP | GRIP | Set slip threshold 0.05…0.25 turn | 9.3, 46 | 41.0, 82 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 41.0, 42 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| kWET | partkWET | WET | Increase slip threshold 0…0.1 turn | 9.3, 75 | 23.0, 52 |
| iBRAKE | tipBRAKE | BRAKE | Stop travel and clear strain | 39.87, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iBRAKE / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iBRAKE / iRUB · 30.0 / 13.68 | — |
| drape | iBRAKE / sSPEED · 8.32 / 0.1 | kGRIP / oOUT · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPEED SPEED / oOUT OUT · 3.1392 / 0.05 | oOUT OUT / iBRAKE BRAKE · 6.365 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kWET / sSPEED · 5.4 / 0.1 | kWET / sSPEED · 7.65 / 0.1 |
| plug | iBRAKE / sSPEED · 7.47 / 0.1 | iBRAKE / iRUB · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kWET / sSPEED · 0.25 / 0.1 | kWET / sSPEED · 2.5 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sSPEED / kBASE · 26.354434 / 0 | sSPEED / kBASE · 56.7241 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kWET / sSPEED · -9.6506 / 0.1 | column · iBRAKE / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kWET / sSPEED · -7.9907 / 0.1 | column · iBRAKE / iRUB · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kWET / sSPEED · -6.3634 / 0.1 | column · iBRAKE / iRUB · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kWET / sSPEED · -4.7361 / 0.1 | column · iBRAKE / iRUB · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kWET / sSPEED · -3.0567 / 0.1 | column · iBRAKE / iRUB · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kWET / sSPEED · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
