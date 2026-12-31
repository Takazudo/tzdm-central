# P187-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the missing energy in one reed be recovered from its partner? Set BASE 220 Hz, SPLIT 8 Hz, DAMP 2 s and ANGLE zero. Pulse HIT and monitor OUT. Set TWIST 30° then hold LOCK through an ANGLE sweep. Offset θ by TWIST times the clipped difference of modal energies. Latch the composite angle on the rising edge.

Choose Compact at 9 HP to save 1 HP. Balance two axes as the pickup rotates. Start at BASE, then pinch between ANGLE and TWIST in the right finger column. Find TWIST 20 mm above the centre of ANGLE. Try Play for two independent hands. Set BASE at the top. Move ANGLE with the right hand, keeping the other hand on TWIST, 2 mm above the centre of ANGLE. The low rail takes the leads outside both arcs. Keep for catching a transient balance.

## Try to reject the choice

With all leads hanging, sweep ANGLE to both ends while operating TWIST. Reject a snag, hidden legend or unintended change. At energies 1 and .36 require 19.2° offset. Reject drift while locked or frozen modal decay.

[Image assessment](../review.md#p187-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Balance two axes as the pickup rotates. Start at BASE, then pinch between ANGLE and TWIST in the right finger column. Find TWIST 20 mm above the centre of ANGLE.

Try ANGLE with BASE, ANGLE with TWIST. Release the grip to read the marks. Closest simultaneous clearance in mm is kTWIST / sANGLE · 0.995967 / 0.1.

Patch top to bottom at left. IN → HIT → LOCK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set BASE at the top. Move ANGLE with the right hand, keeping the other hand on TWIST, 2 mm above the centre of ANGLE. The low rail takes the leads outside both arcs.

Try ANGLE with BASE, ANGLE with TWIST. Release the grip to read the marks. Closest simultaneous clearance in mm is kTWIST / sANGLE · 2.5 / 0.1.

Patch left to right below the hands. IN → HIT → LOCK → OUT. Drop leads vertically. Vertical leads cover 37.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P187-B.md) · [All 186 fitted instances](../../C38/P187-B.csv) · [BOM](../../C38/P187-B-bom.md)

Parsed circuit digest `9cd6d80e9d6eb5beff313e55dbe457c226f6a836336754c9d2ed3fd8aa014a40`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sANGLE | partsANGLE | ANGLE | Rotate pickup 0…90 degrees | 21.27, 81 | 44.5, 38 |
| kSPLIT | partkSPLIT | SPLIT | Separate vertical mode by 0…20 Hz | 36.02, 40 | 9.5, 53 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103 | 27.5, 70 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kTWIST | partkTWIST | TWIST | Add 0…45 degrees differential pickup motion | 36.02, 61 | 27.5, 36 |
| iLOCK | tipLOCK | LOCK | Freeze the observation angle | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sANGLE · 8.32 / 0.1 | iLOCK / kDAMP · 27.257698 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sANGLE ANGLE / oOUT OUT · 2.6364 / 0.05 | oOUT OUT / iLOCK LOCK · 7.0478 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTWIST / sANGLE · 6.145967 / 0.1 | kTWIST / sANGLE · 7.65 / 0.1 |
| plug | iLOCK / sANGLE · 7.47 / 0.1 | iHIT / iLOCK · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTWIST / sANGLE · 0.995967 / 0.1 | kTWIST / sANGLE · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sANGLE / kBASE · 26.354434 / 0 | sANGLE / kBASE · 56.7241 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTWIST / sANGLE · -7.711835 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTWIST / sANGLE · -6.441868 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTWIST / sANGLE · -5.078389 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTWIST / sANGLE · -3.641996 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTWIST / sANGLE · -2.11002 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
