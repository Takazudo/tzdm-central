# P186-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a stereo image circulate after one strike? Set NOTE 220 Hz, WALK one turn/s, ROUND zero and TAIL 3 s. Trigger HIT and compare L and R. Walk through one revolution while holding tuning. Quadrature readings exchange signs, then realign with the stationary trajectory.

Choose Compact at 8 HP to save 1 HP. Follow the moving pair through a complete lap. Start at NOTE, then pinch between WALK and ROUND in the right finger column. Find ROUND 24 mm below the centre of WALK. Try Play for two independent hands. Set NOTE at the top. Move WALK with the right hand, keeping the other hand on ROUND, 12 mm above the centre of WALK. The low rail takes the leads outside both arcs. Keep for a stereo orbit independent of damping.

## Try to reject the choice

With all leads hanging, sweep WALK to both ends while operating ROUND. Reject a snag, hidden legend or unintended change. For mode one require L²+R²=|z|² within 10⁻⁶. Reject any rotation-dependent state change or residual angle after one second.

[Image assessment](../review.md#p186-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Follow the moving pair through a complete lap. Start at NOTE, then pinch between WALK and ROUND in the right finger column. Find ROUND 24 mm below the centre of WALK.

Try WALK with NOTE, WALK with ROUND. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sWALK · 0.3 / 0.1.

Patch top to bottom at left. HIT → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set NOTE at the top. Move WALK with the right hand, keeping the other hand on ROUND, 12 mm above the centre of WALK. The low rail takes the leads outside both arcs.

Try WALK with NOTE, WALK with ROUND. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.64 / 0.1.

Patch left to right below the hands. HIT → IN → L → R. Drop leads vertically. Vertical leads cover 28.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P186-Core.md) · [All 184 fitted instances](../../C38/P186-Core.csv) · [BOM](../../C38/P186-Core-bom.md)

Parsed circuit digest `cff914680dc5dc26be7d8d24257382c6bad7e825fe533157753a7432b82f18e8`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 16.84, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 31.0, 19 | 9.5, 20 |
| sWALK | partsWALK | WALK | Set travel rate 0…2 turns/s | 16.25, 37 | 39.32, 64 |
| kROUND | partkROUND | ROUND | Add second circumferential mode from 0…50 percent | 31.0, 61 | 22.32, 52 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 31.0, 103 | 9.5, 82 |
| oL | partoL | L | Left pickup | 5.45, 79.0 | 28.48, 108 |
| oR | partoR | R | Right pickup | 5.45, 109.0 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sWALK · 3.3 / 0.1 | iHIT / kTAIL · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWALK WALK / kROUND ROUND · 9.0376 / 0.05 | iIN IN / iHIT HIT · 8.1276 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kNOTE / sWALK · 5.654166 / 0.1 | kROUND / sWALK · 7.65 / 0.1 |
| plug | iIN / sWALK · 2.45 / 0.1 | iHIT / iIN · 1.64 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sWALK · 0.3 / 0.1 | iHIT / iIN · 1.64 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sWALK / kROUND · 63.069999 / 0 | sWALK / kNOTE · 38.66905 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -8.392458 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -6.680386 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -4.94549 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -3.180764 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kNOTE / sWALK · -1.340649 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.5523 / 0.05 |
