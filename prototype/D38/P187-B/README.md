# P187-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the missing energy in one reed be recovered from its partner? Set BASE 220 Hz, SPLIT 8 Hz, DAMP 2 s and ANGLE zero. Pulse HIT and monitor OUT. Set TWIST 30° then hold LOCK through an ANGLE sweep. Offset θ by TWIST times the clipped difference of modal energies. Latch the composite angle on the rising edge.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold ANGLE with the thumb and roll BASE or TWIST along the right column. Try Play for two independent hands. Put the right hand on ANGLE. Reach across to BASE above the fan of leads. Set TWIST separately before returning to the stroke. Keep for catching a transient balance.

## Try to reject the choice

With all leads hanging, sweep ANGLE to both ends while operating TWIST. Reject a snag, hidden legend or unintended change. At energies 1 and .36 require 19.2° offset. Reject drift while locked or frozen modal decay.

[Image assessment](../review.md#p187-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold ANGLE with the thumb and roll BASE or TWIST along the right column.

Try ANGLE with BASE, ANGLE with TWIST. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sANGLE · 0.25 / 0.1.

Patch top to bottom at left. IN → HIT → LOCK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on ANGLE. Reach across to BASE above the fan of leads. Set TWIST separately before returning to the stroke.

Try ANGLE with BASE, ANGLE with TWIST. Release the grip to read the marks. Closest simultaneous clearance in mm is kTWIST / sANGLE · 2.90869 / 0.1.

Patch left to right below the hands. IN → HIT → LOCK → OUT. Drop leads vertically. Vertical leads cover 37.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P187-B.md) · [All 186 fitted instances](../../C38/P187-B.csv) · [BOM](../../C38/P187-B-bom.md)

Parsed circuit digest `e24a379cc81f21712c65e64c1cd4cabf87604b273216918856fedc9934a02b7f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sANGLE | partsANGLE | ANGLE | Rotate pickup 0…90 degrees | 21.27, 57 | 44.5, 53 |
| kSPLIT | partkSPLIT | SPLIT | Separate vertical mode by 0…20 Hz | 36.02, 47.0 | 27.5, 74 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kTWIST | partkTWIST | TWIST | Add 0…45 degrees differential pickup motion | 36.02, 103.0 | 27.5, 34 |
| iLOCK | tipLOCK | LOCK | Freeze the observation angle | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sANGLE · 8.32 / 0.1 | iLOCK / kSPLIT · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sANGLE ANGLE / iLOCK LOCK · 3.7116 / 0.05 | oOUT OUT / iLOCK LOCK · 7.0478 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSPLIT / sANGLE · 5.4 / 0.1 | kTWIST / sANGLE · 8.05869 / 0.1 |
| plug | iHIT / sANGLE · 7.47 / 0.1 | iHIT / iLOCK · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPLIT / sANGLE · 0.25 / 0.1 | kTWIST / sANGLE · 2.90869 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sANGLE / kTWIST · 41.999008 / 0 | sANGLE / kBASE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -9.6506 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -7.9907 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -6.3634 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -4.7361 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPLIT / sANGLE · -3.0567 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
