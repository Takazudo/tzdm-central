# P193-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can repeated notes dull themselves? Set BASE 220 Hz, WEAR .5 and HEAL 1 s. Send two equal narrow bursts at BASE to IN. Use HIT for a broad reference. Monitor OUT. Repeat one full-dose window immediately, then wait one second. Age rises from .5 to .995 in one band and recovers to .366 at rest.

Choose Compact at 6 HP to save 3 HP. Balance local fatigue against recovery between notes. Start at BASE, then pinch between WEAR and HEAL in the right finger column. Find HEAL 5 mm above the centre of WEAR. Try Play for two independent hands. Set BASE at the top. Move WEAR with the right hand, keeping the other hand on HEAL, 14 mm below the centre of WEAR. The low rail takes the leads outside both arcs. Keep for a memory of repeated pitch.

## Try to reject the choice

With all leads hanging, sweep WEAR to both ends while operating HEAL. Reject a snag, hidden legend or unintended change. Reject a silent neighbour ageing by >.01 under isolated dose or any growth at rest.

[Image assessment](../review.md#p193-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Balance local fatigue against recovery between notes. Start at BASE, then pinch between WEAR and HEAL in the right finger column. Find HEAL 5 mm above the centre of WEAR.

Try WEAR with BASE, WEAR with HEAL. Release the grip to read the marks. Closest simultaneous clearance in mm is kHEAL / sWEAR · 0.4 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 52.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move WEAR with the right hand, keeping the other hand on HEAL, 14 mm below the centre of WEAR. The low rail takes the leads outside both arcs.

Try WEAR with BASE, WEAR with HEAL. Release the grip to read the marks. Closest simultaneous clearance in mm is kHEAL / sWEAR · 2.5 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 31.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P193-Core.md) · [All 170 fitted instances](../../C39/P193-Core.csv) · [BOM](../../C39/P193-Core-bom.md)

Parsed circuit digest `6cd3a4574e5f2ddf64d939d24f20c403a2c3c933dcb2f9192ba5c1cdd8f4ba66`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sWEAR | partsWEAR | WEAR | Raise fatigue per unit dose 0…1 | 6, 66 | 39.32, 38 |
| kHEAL | partkHEAL | HEAL | Set recovery time 0.1…4 s | 20.9, 61 | 22.32, 52 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / sWEAR · 15.264062 / 0.1 | iHIT / kHEAL · 45.001032 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iHIT HIT · 4.9088 / 0.05 | sWEAR WEAR / kHEAL HEAL · 9.4568 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kHEAL / sWEAR · 5.55 / 0.1 | kHEAL / sWEAR · 7.65 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kHEAL / sWEAR · 0.4 / 0.1 | kHEAL / sWEAR · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWEAR / kBASE · 40.991622 / 0 | sWEAR / kBASE · 60.336873 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | reach · kHEAL / sWEAR · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kHEAL / sWEAR · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
