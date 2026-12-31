# P187-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the missing energy in one reed be recovered from its partner? Set BASE 220 Hz, SPLIT 8 Hz, DAMP 2 s and ANGLE zero. Pulse HIT and monitor OUT. Add +5 V ROT at ANGLE zero. Compare ORTH and OUT. Clamp θ after adding 45°. Send the perpendicular reading to DAC R.

Choose Compact at 8 HP to save 3 HP. Run leads down the left seam. Hold ANGLE with the thumb and roll BASE or DAMP along the right column. Try Play for two independent hands. Put the right hand on ANGLE. Reach across to BASE above the fan of leads. Set DAMP separately before returning to the stroke. Prefer for recovering the rejected axis.

## Try to reject the choice

With all leads hanging, sweep ANGLE to both ends while operating DAMP. Reject a snag, hidden legend or unintended change. Reject a squared sum differing from a²+b² by >10⁻⁶ before conversion over a full sweep.

[Image assessment](../review.md#p187-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run leads down the left seam. Hold ANGLE with the thumb and roll BASE or DAMP along the right column.

Try ANGLE with BASE, ANGLE with DAMP. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sANGLE · 0.25 / 0.1.

Patch top to bottom at left. IN → HIT → ROT → OUT → ORTH. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on ANGLE. Reach across to BASE above the fan of leads. Set DAMP separately before returning to the stroke.

Try ANGLE with BASE, ANGLE with DAMP. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → ROT → OUT → ORTH. Drop leads vertically. Vertical leads cover 44.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P187-A.md) · [All 194 fitted instances](../../C38/P187-A.csv) · [BOM](../../C38/P187-A-bom.md)

Parsed circuit digest `9d4f6b980cf393628ddf8f200a84332a73dd5828fb80ca0aa52689b6b69aafb9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 31.0, 19.0 | 9.5, 20 |
| sANGLE | partsANGLE | ANGLE | Rotate pickup 0…90 degrees | 16.25, 57 | 49.48, 53 |
| kSPLIT | partkSPLIT | SPLIT | Separate vertical mode by 0…20 Hz | 31.0, 61.0 | 32.48, 74 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 31.0, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iROT | tipROT | ROT | Offset angle by ±45 degrees | 5.45, 64.0 | 27.74, 108 |
| oORTH | partoORTH | ORTH | Orthogonal projection | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 22.5 / 13.68 | — |
| drape | iHIT / sANGLE · 3.3 / 0.1 | iROT / kSPLIT · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sANGLE ANGLE / oOUT OUT · 0.1476 / 0.05 | oOUT OUT / oORTH ORTH · 4.8812 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSPLIT / sANGLE · 5.4 / 0.1 | kSPLIT / sANGLE · 8.5961 / 0.1 |
| plug | iROT / sANGLE · 2.45 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPLIT / sANGLE · 0.25 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sANGLE / kDAMP · 41.999008 / 0 | sANGLE / kBASE · 42.338505 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -9.0466 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -7.1799 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -5.3498 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sANGLE · -3.5199 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPLIT / sANGLE · -1.6312 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
