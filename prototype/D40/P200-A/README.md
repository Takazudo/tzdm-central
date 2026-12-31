# P200-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a clapper be caught and released after the hand leaves? Set NOTE 220 Hz, CATCH .6 and TIME 2 s. Pulse HIT then FREE and monitor OUT. Pulse LATCH at .4 displacement below the normal threshold. Monitor HELD. Force capture after injection unless FREE is high. Map absolute stored displacement to pilot amplitude.

Choose Compact at 9 HP to save 4 HP. Hold the clapper while setting the loss before release. Start at NOTE, then pinch between CATCH and TIME in the right finger column. Find TIME 43 mm below the centre of CATCH. Try Play for two independent hands. Set NOTE at the top. Move CATCH with the right hand, keeping the other hand on TIME, 24 mm below the centre of CATCH. The low rail takes the leads outside both arcs. Prefer to catch a quiet crossing on command.

## Try to reject the choice

With all leads hanging, sweep CATCH to both ends while operating TIME. Reject a snag, hidden legend or unintended change. Require .4 on the monitor until FREE and zero afterwards. Reject a velocity-dependent stored value.

[Image assessment](../review.md#p200-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Hold the clapper while setting the loss before release. Start at NOTE, then pinch between CATCH and TIME in the right finger column. Find TIME 43 mm below the centre of CATCH.

Try CATCH with NOTE, CATCH with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is iFREE / sCATCH · 5.32 / 0.1.

Patch top to bottom at left. IN → HIT → FREE → LATCH → OUT → HELD. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Set NOTE at the top. Move CATCH with the right hand, keeping the other hand on TIME, 24 mm below the centre of CATCH. The low rail takes the leads outside both arcs.

Try CATCH with NOTE, CATCH with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is iFREE / iHIT · 1.048 / 0.1.

Patch left to right below the hands. IN → HIT → FREE → LATCH → OUT → HELD. Drop leads vertically. Vertical leads cover 42.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P200-A.md) · [All 193 fitted instances](../../C40/P200-A.csv) · [BOM](../../C40/P200-A-bom.md)

Parsed circuit digest `08dd6aee3b226998c9c4d56f795c5070f6c1d332c9862008d04cc13f265ff732`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 37 | 16.248, 108 |
| iFREE | tipFREE | FREE | Release stored deflection | 5.45, 55 | 27.296, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sCATCH | partsCATCH | CATCH | Raise capture threshold 0.1…0.9 | 21.27, 59 | 59.64, 51 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 102 | 42.64, 75 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 91.0 | 49.392, 100 |
| iLATCH | tipLATCH | LATCH | Force capture at current displacement | 5.45, 73 | 38.344, 108 |
| oHELD | partoHELD | HELD | Held magnitude on pilot | 5.45, 109 | 60.44, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iFREE / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iFREE / iHIT · 18.0 / 13.68 | — |
| drape | iFREE / sCATCH · 8.32 / 0.1 | kTIME / oOUT · 14.895743 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCATCH CATCH / oOUT OUT · 2.7084 / 0.05 | iLATCH LATCH / iFREE FREE · 3.6788 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kNOTE / sCATCH · 19.46189 / 0.1 | kTIME / sCATCH · 9.769689 / 0.1 |
| plug | iFREE / sCATCH · 7.47 / 0.1 | iFREE / iHIT · 1.048 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iFREE / sCATCH · 5.32 / 0.1 | iFREE / iHIT · 1.048 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCATCH / kTIME · 44.911524 / 0 | sCATCH / kNOTE · 36.786496 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.24 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | legend · oHELD HELD / kTIME · -6.0 / 0.05 | column · iFREE / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kNOTE / neighbour · -4.8959 / 0.05 | column · iFREE / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kNOTE / neighbour · -3.8698 / 0.05 | column · iFREE / iHIT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kNOTE / neighbour · -2.8438 / 0.05 | column · iFREE / iHIT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kNOTE / neighbour · -1.7849 / 0.05 | column · iFREE / iHIT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kNOTE / neighbour · -0.7301 / 0.05 | column · iFREE / iHIT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFREE / iHIT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iFREE / iHIT · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFREE / iHIT · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.2294 / 0.05 |
