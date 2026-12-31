# P193-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can repeated notes dull themselves? Set BASE 220 Hz, WEAR .5 and HEAL 1 s. Send two equal narrow bursts at BASE to IN. Use HIT for a broad reference. Monitor OUT. Patch RUST +5 V and listen to AGE after one full-dose band. Clip wear at one and map mean age to pilot amplitude independently of pickup.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold WEAR with the thumb and roll BASE or HEAL along the right column. Try Play for two independent hands. Put the right hand on WEAR. Reach across to BASE above the fan of leads. Set HEAL separately before returning to the stroke. Prefer to hear recovery after the excitation disappears.

## Try to reject the choice

With all leads hanging, sweep WEAR to both ends while operating HEAL. Reject a snag, hidden legend or unintended change. Require initial pilot amplitude 1/6, falling by factor e in one second. Reject a sixfold reading.

[Image assessment](../review.md#p193-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold WEAR with the thumb and roll BASE or HEAL along the right column.

Try WEAR with BASE, WEAR with HEAL. Release the grip to read the marks. Closest simultaneous clearance in mm is iRUST / sWEAR · 5.32 / 0.1.

Patch top to bottom at left. IN → HIT → RUST → OUT → AGE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on WEAR. Reach across to BASE above the fan of leads. Set HEAL separately before returning to the stroke.

Try WEAR with BASE, WEAR with HEAL. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → RUST → OUT → AGE. Drop leads vertically. Vertical leads cover 44.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P193-A.md) · [All 189 fitted instances](../../C39/P193-A.csv) · [BOM](../../C39/P193-A-bom.md)

Parsed circuit digest `2e281db0bd2b4871f165743993b71d1c190c6b2f5a77772ed0c3d47821995878`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sWEAR | partsWEAR | WEAR | Raise fatigue per unit dose 0…1 | 21.27, 57 | 49.48, 53 |
| kHEAL | partkHEAL | HEAL | Set recovery time 0.1…4 s | 36.02, 103.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iRUST | tipRUST | RUST | Offset wear by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oAGE | partoAGE | AGE | Mean fatigue on AC pilot | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 22.5 / 13.68 | — |
| drape | iHIT / sWEAR · 8.32 / 0.1 | iRUST / kHEAL · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWEAR WEAR / oOUT OUT · 3.2772 / 0.05 | oOUT OUT / iRUST RUST · 5.2184 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBASE / sWEAR · 17.763189 / 0.1 | kHEAL / sWEAR · 8.5961 / 0.1 |
| plug | iRUST / sWEAR · 7.47 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRUST / sWEAR · 5.32 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWEAR / kHEAL · 41.999008 / 0 | sWEAR / kBASE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -5.9424 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -4.8959 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -3.8698 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -2.8438 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kBASE / neighbour · -1.7849 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
