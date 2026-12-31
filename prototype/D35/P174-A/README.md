# P174-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the rim stay bright when the vessel tips? Set BASE 330 Hz, TAIL 1 s, FILL .5 and TILT centre. Strike HIT and monitor OUT. Apply +5 V to FILLV and set WAVE 300 ms. Add fill before clipping, change the relaxation coefficient without resetting u.

Choose Compact at 9 HP to save 1 HP. Rock the walls and track the return of the liquid. Start at BASE, then pinch between FILL and WAVE in the left finger column. Find WAVE 2 mm below the centre of FILL. Try Play for two independent hands. Set BASE at the top. Move FILL with the left hand, keeping the other hand on WAVE, 24 mm below the centre of FILL. The low rail takes the leads outside both arcs. Keep for independently timing fill and rocking.

## Try to reject the choice

With all leads hanging, sweep FILL to both ends while operating WAVE. Reject a snag, hidden legend or unintended change. Fully loaded at 100 ms require u=.2835±.005 and first wall near 269.6 Hz for a positive tilt step.

[Image assessment](../review.md#p174-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Rock the walls and track the return of the liquid. Start at BASE, then pinch between FILL and WAVE in the left finger column. Find WAVE 2 mm below the centre of FILL.

Try FILL with BASE, FILL with WAVE. Release the grip to read the marks. Closest simultaneous clearance in mm is kWAVE / sFILL · 0.25 / 0.1.

Patch top to bottom at right. IN → HIT → FILLV → OUT. Drop leads vertically. Vertical leads cover 21.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set BASE at the top. Move FILL with the left hand, keeping the other hand on WAVE, 24 mm below the centre of FILL. The low rail takes the leads outside both arcs.

Try FILL with BASE, FILL with WAVE. Release the grip to read the marks. Closest simultaneous clearance in mm is kTAIL / sFILL · 2.589836 / 0.1.

Patch left to right below the hands. IN → HIT → FILLV → OUT. Drop leads vertically. Vertical leads cover 39.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P174-A.md) · [All 192 fitted instances](../../C35/P174-A.csv) · [BOM](../../C35/P174-A-bom.md)

Parsed circuit digest `3003e51e773d6f5e5f687aeb981981a741c0d9786a482357827c58f03e5be03e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sFILL | partsFILL | FILL | Set liquid fraction 0…1 | 24.05, 59 | 6.0, 51 |
| kTILT | partkTILT | TILT | Move equilibrium from −1 to +1 | 9.3, 82 | 41.0, 45 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 23.0, 34 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| iFILLV | tipFILLV | FILLV | Offset fill ±0.5 | 39.87, 79.0 | 31.933, 108 |
| kWAVE | partkWAVE | WAVE | Change slosh time constant 20…300 ms | 9.3, 61 | 23.0, 75 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iFILLV / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iFILLV / iHIT · 30.0 / 13.68 | — |
| drape | iHIT / sFILL · 8.32 / 0.1 | iHIT / kWAVE · 22.296419 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFILL FILL / iFILLV FILLV · 5.7644 / 0.05 | oOUT OUT / iFILLV FILLV · 7.0298 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iFILLV FILLV / iFILLV · 0.6044 / 0.05 |
| motion | kWAVE / sFILL · 5.4 / 0.1 | kTAIL / sFILL · 7.739836 / 0.1 |
| plug | iHIT / sFILL · 7.47 / 0.1 | iFILLV / iHIT · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kWAVE / sFILL · 0.25 / 0.1 | kTAIL / sFILL · 2.589836 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sFILL / kBASE · 47.814993 / 0 | sFILL / kBASE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kWAVE / sFILL · -9.6506 / 0.1 | column · iFILLV / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kWAVE / sFILL · -7.9907 / 0.1 | column · iFILLV / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kWAVE / sFILL · -6.3634 / 0.1 | column · iFILLV / iHIT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kWAVE / sFILL · -4.7361 / 0.1 | column · iFILLV / iHIT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kWAVE / sFILL · -3.0567 / 0.1 | column · iFILLV / iHIT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kWAVE / sFILL · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
