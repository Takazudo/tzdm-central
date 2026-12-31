# P187-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the missing energy in one reed be recovered from its partner? Set BASE 220 Hz, SPLIT 8 Hz, DAMP 2 s and ANGLE zero. Pulse HIT and monitor OUT. Sweep to the upper stop. The reading changes from 220 to 228 Hz through an equal projection.

Choose Compact at 6 HP to save 3 HP. Balance two axes as the pickup rotates. Start at BASE, then pinch between ANGLE and SPLIT in the right finger column. Find SPLIT 13 mm below the centre of ANGLE. Try Play for two independent hands. Set BASE at the top. Move ANGLE with the right hand, keeping the other hand on SPLIT, 12 mm above the centre of ANGLE. The low rail takes the leads outside both arcs. Keep for a single-hand change of polarization.

## Try to reject the choice

With all leads hanging, sweep ANGLE to both ends while operating SPLIT. Reject a snag, hidden legend or unintended change. Reject any lower-mode feed at 90° or upper-mode feed at 0° above −60 dBc.

[Image assessment](../review.md#p187-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Balance two axes as the pickup rotates. Start at BASE, then pinch between ANGLE and SPLIT in the right finger column. Find SPLIT 13 mm below the centre of ANGLE.

Try ANGLE with BASE, ANGLE with SPLIT. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sANGLE · 0.4 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 50.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move ANGLE with the right hand, keeping the other hand on SPLIT, 12 mm above the centre of ANGLE. The low rail takes the leads outside both arcs.

Try ANGLE with BASE, ANGLE with SPLIT. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sANGLE · 2.5 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 32.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P187-Core.md) · [All 175 fitted instances](../../C38/P187-Core.csv) · [BOM](../../C38/P187-Core-bom.md)

Parsed circuit digest `5a002045cce96fe5d3dd7602a7c4f94bd0e7e639299a30ae8eacb42577e686e4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sANGLE | partsANGLE | ANGLE | Rotate pickup 0…90 degrees | 6, 36 | 39.32, 64 |
| kSPLIT | partkSPLIT | SPLIT | Separate vertical mode by 0…20 Hz | 20.9, 49 | 22.32, 52 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 20.9, 81 | 9.5, 82 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kDAMP / oOUT · 12.328309 / 0.1 | iIN / kDAMP · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iHIT HIT · 4.9088 / 0.05 | kDAMP DAMP / iIN IN · 9.786 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSPLIT / sANGLE · 5.55 / 0.1 | kSPLIT / sANGLE · 7.65 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPLIT / sANGLE · 0.4 / 0.1 | kSPLIT / sANGLE · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sANGLE / kBASE · 69.47434 / 0 | sANGLE / kBASE · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | reach · kSPLIT / sANGLE · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kSPLIT / sANGLE · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
