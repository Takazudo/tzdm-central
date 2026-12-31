# P187-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the missing energy in one reed be recovered from its partner? Set BASE 220 Hz, SPLIT 8 Hz, DAMP 2 s and ANGLE zero. Pulse HIT and monitor OUT. Add +5 V ROT at ANGLE zero. Compare ORTH and OUT. Clamp θ after adding 45°. Send the perpendicular reading to DAC R.

Choose Compact at 9 HP to save 2 HP. Balance two axes as the pickup rotates. Start at BASE, then pinch between ANGLE and SPLIT in the left finger column. Find SPLIT 20 mm above the centre of ANGLE. Try Play for two independent hands. Set BASE at the top. Move ANGLE with the left hand, keeping the other hand on SPLIT, 14 mm below the centre of ANGLE. The low rail takes the leads outside both arcs. Prefer for recovering the rejected axis.

## Try to reject the choice

With all leads hanging, sweep ANGLE to both ends while operating SPLIT. Reject a snag, hidden legend or unintended change. Reject a squared sum differing from a²+b² by >10⁻⁶ before conversion over a full sweep.

[Image assessment](../review.md#p187-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Balance two axes as the pickup rotates. Start at BASE, then pinch between ANGLE and SPLIT in the left finger column. Find SPLIT 20 mm above the centre of ANGLE.

Try ANGLE with BASE, ANGLE with SPLIT. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sANGLE · 0.995967 / 0.1.

Patch top to bottom at right. IN → HIT → ROT → OUT → ORTH. Drop leads vertically. Vertical leads cover 23.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move ANGLE with the left hand, keeping the other hand on SPLIT, 14 mm below the centre of ANGLE. The low rail takes the leads outside both arcs.

Try ANGLE with BASE, ANGLE with SPLIT. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → ROT → OUT → ORTH. Drop leads vertically. Vertical leads cover 44.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P187-A.md) · [All 194 fitted instances](../../C38/P187-A.csv) · [BOM](../../C38/P187-A-bom.md)

Parsed circuit digest `f0dec9bb1f03b5ac1bb58b7d603dcc3eb4f4552244cf395e050d64128f97c171`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sANGLE | partsANGLE | ANGLE | Rotate pickup 0…90 degrees | 24.05, 81 | 6.0, 38 |
| kSPLIT | partkSPLIT | SPLIT | Separate vertical mode by 0…20 Hz | 9.3, 61 | 23.0, 52 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 103 | 45.98, 82 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iROT | tipROT | ROT | Offset angle by ±45 degrees | 39.87, 64.0 | 27.74, 108 |
| oORTH | partoORTH | ORTH | Orthogonal projection | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 22.5 / 13.68 | — |
| drape | iHIT / sANGLE · 8.32 / 0.1 | kDAMP / oORTH · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sANGLE ANGLE / oORTH ORTH · 1.0684 / 0.05 | oOUT OUT / oORTH ORTH · 4.8812 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSPLIT / sANGLE · 6.145967 / 0.1 | kSPLIT / sANGLE · 7.65 / 0.1 |
| plug | oOUT / sANGLE · 7.47 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPLIT / sANGLE · 0.995967 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sANGLE / kBASE · 26.354434 / 0 | sANGLE / kBASE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -7.711835 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -6.441868 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -5.078389 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -3.641996 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPLIT / sANGLE · -2.11002 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
