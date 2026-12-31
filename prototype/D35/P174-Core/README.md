# P174-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the rim stay bright when the vessel tips? Set BASE 330 Hz, TAIL 1 s, FILL .5 and TILT centre. Strike HIT and monitor OUT. Move TILT fully clockwise then return. Walls diverge with opposing slopes under a fixed lip.

Choose Compact at 6 HP to save 3 HP. Rock the walls and track the return of the liquid. Start at BASE, then pinch between FILL and TILT in the right finger column. Find TILT 2 mm above the centre of FILL. Try Play for two independent hands. Set BASE at the top. Move FILL with the right hand, keeping the other hand on TILT, 1 mm below the centre of FILL. The low rail takes the leads outside both arcs. Keep the delayed lean for one-handed phrases.

## Try to reject the choice

With all leads hanging, sweep FILL to both ends while operating TILT. Reject a snag, hidden legend or unintended change. After one time constant require u=.632±.005. Reject a first wall outside .74…1 times BASE or lip motion above .1 Hz.

[Image assessment](../review.md#p174-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Rock the walls and track the return of the liquid. Start at BASE, then pinch between FILL and TILT in the right finger column. Find TILT 2 mm above the centre of FILL.

Try FILL with BASE, FILL with TILT. Release the grip to read the marks. Closest simultaneous clearance in mm is kTILT / sFILL · 0.4 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 53.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move FILL with the right hand, keeping the other hand on TILT, 1 mm below the centre of FILL. The low rail takes the leads outside both arcs.

Try FILL with BASE, FILL with TILT. Release the grip to read the marks. Closest simultaneous clearance in mm is kTILT / sFILL · 2.5 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 32.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P174-Core.md) · [All 175 fitted instances](../../C35/P174-Core.csv) · [BOM](../../C35/P174-Core-bom.md)

Parsed circuit digest `f4821b1587006a8efc28172d552bec29196408dfdcde5ba910be518a7690534c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sFILL | partsFILL | FILL | Set liquid fraction 0…1 | 6, 51 | 39.32, 51 |
| kTILT | partkTILT | TILT | Move equilibrium from −1 to +1 | 20.9, 49 | 22.32, 52 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 81 | 9.5, 82 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kTAIL / oOUT · 12.328309 / 0.1 | iIN / kTAIL · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iHIT HIT · 4.9088 / 0.05 | kTAIL TAIL / iIN IN · 9.786 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTILT / sFILL · 5.55 / 0.1 | kTILT / sFILL · 7.65 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTILT / sFILL · 0.4 / 0.1 | kTILT / sFILL · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sFILL / kBASE · 55.456358 / 0 | sFILL / kBASE · 49.970055 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | reach · kTILT / sFILL · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kTILT / sFILL · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
