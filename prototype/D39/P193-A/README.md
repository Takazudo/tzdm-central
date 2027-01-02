# P193-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can repeated notes dull themselves? Set BASE 220 Hz, WEAR .5 and HEAL 1 s. Send two equal narrow bursts at BASE to IN. Use HIT for a broad reference. Monitor OUT. Patch RUST +5 V and listen to AGE after one full-dose band. Clip wear at one and map mean age to pilot amplitude independently of pickup.

Choose Compact at 9 HP to save 2 HP. Balance local fatigue against recovery between notes. Start at BASE, then pinch between WEAR and HEAL in the left finger column. Find HEAL 33 mm above the centre of WEAR. Try Play for two independent hands. Set BASE at the top. Move WEAR with the left hand, keeping the other hand on HEAL, 2 mm above the centre of WEAR. The low rail takes the leads outside both arcs. Prefer to hear recovery after the excitation disappears.

## Try to reject the choice

With all leads hanging, sweep WEAR to both ends while operating HEAL. Reject a snag, hidden legend or unintended change. Require initial pilot amplitude 1/6, falling by factor e in one second. Reject a sixfold reading.

[Image assessment](../review.md#p193-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Balance local fatigue against recovery between notes. Start at BASE, then pinch between WEAR and HEAL in the left finger column. Find HEAL 33 mm above the centre of WEAR.

Try WEAR with BASE, WEAR with HEAL. Release the grip to read the marks. Closest simultaneous clearance in mm is oOUT / sWEAR · 5.32 / 0.1.

Patch top to bottom at right. IN → HIT → RUST → OUT → AGE. Drop leads vertically. Vertical leads cover 23.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move WEAR with the left hand, keeping the other hand on HEAL, 2 mm above the centre of WEAR. The low rail takes the leads outside both arcs.

Try WEAR with BASE, WEAR with HEAL. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → RUST → OUT → AGE. Drop leads vertically. Vertical leads cover 44.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P193-A.md) · [All 189 fitted instances](../../C39/P193-A.csv) · [BOM](../../C39/P193-A-bom.md)

Parsed circuit digest `b07ec0fd9a52b4f991b41e0022ef18e8cf3fc34c95980bbd2de9e6cb634c2cd2`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sWEAR | partsWEAR | WEAR | Raise fatigue per unit dose 0…1 | 24.05, 81 | 6.0, 38 |
| kHEAL | partkHEAL | HEAL | Set recovery time 0.1…4 s | 9.3, 48 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iRUST | tipRUST | RUST | Offset wear by ±0.5 | 39.87, 64.0 | 27.74, 108 |
| oAGE | partoAGE | AGE | Mean fatigue on AC pilot | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 22.5 / 13.68 | — |
| drape | iHIT / sWEAR · 8.32 / 0.1 | iIN / sWEAR · 47.255844 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWEAR WEAR / oAGE AGE · 3.1848 / 0.05 | oOUT OUT / iRUST RUST · 5.2184 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kHEAL / sWEAR · 13.72867 / 0.1 | kHEAL / sWEAR · 7.65 / 0.1 |
| plug | oOUT / sWEAR · 7.47 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oOUT / sWEAR · 5.32 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sWEAR / kBASE · 26.354434 / 0 | sWEAR / kBASE · 53.000357 / 0 |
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
