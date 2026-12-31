# P195-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one note ignore a fresh hit while its neighbours ring? Set BASE 220 Hz, DEC 1 s, PICK index two and BLUR zero. Feed IN, raise HOLD then repeat the burst. Monitor OUT. Move PICK while holding through the next burst. The original mask stays locked until release.

Choose Compact at 6 HP to save 3 HP. Set the island width before catching or releasing a note. Start at BASE, then pinch between PICK and BLUR in the right finger column. Find BLUR 24 mm below the centre of PICK. Try Play for two independent hands. Set BASE at the top. Move PICK with the right hand, keeping the other hand on BLUR, 11 mm below the centre of PICK. The low rail takes the leads outside both arcs. Keep for protecting a note over changing material.

## Try to reject the choice

With all leads hanging, sweep PICK to both ends while operating BLUR. Reject a snag, hidden legend or unintended change. Reject changed locked magnitudes above 10⁻⁶ or failure of an unlocked neighbour to accept input.

[Image assessment](../review.md#p195-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Set the island width before catching or releasing a note. Start at BASE, then pinch between PICK and BLUR in the right finger column. Find BLUR 24 mm below the centre of PICK.

Try PICK with BASE, PICK with BLUR. Release the grip to read the marks. Closest simultaneous clearance in mm is kBASE / sPICK · 0.502416 / 0.1.

Patch left to right below the hands. IN → HOLD → OUT. Drop leads vertically. Vertical leads cover 52.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move PICK with the right hand, keeping the other hand on BLUR, 11 mm below the centre of PICK. The low rail takes the leads outside both arcs.

Try PICK with BASE, PICK with BLUR. Release the grip to read the marks. Closest simultaneous clearance in mm is kBLUR / sPICK · 2.5 / 0.1.

Patch left to right below the hands. IN → HOLD → OUT. Drop leads vertically. Vertical leads cover 31.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P195-Core.md) · [All 175 fitted instances](../../C39/P195-Core.csv) · [BOM](../../C39/P195-Core-bom.md)

Parsed circuit digest `082526e26a6b8c544d59cf00921c4e010d57761a6b042f4b57ff1d8804491dd5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iHOLD | tipHOLD | HOLD | Latch and protect selected bands | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sPICK | partsPICK | PICK | Select one of six centres | 6, 36 | 39.32, 64 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 81 | 9.5, 45 |
| kBLUR | partkBLUR | BLUR | Include zero to two adjacent bands per side | 20.9, 60 | 22.32, 75 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHOLD / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kDEC / oOUT · 12.328309 / 0.1 | oOUT / sPICK · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iHOLD HOLD · 3.422 / 0.05 | sPICK PICK / kBLUR BLUR · 10.6076 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBASE / sPICK · 5.652416 / 0.1 | kBLUR / sPICK · 7.65 / 0.1 |
| plug | iHOLD / iIN · 0.584895 / 0.1 | iHOLD / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBASE / sPICK · 0.502416 / 0.1 | kBLUR / sPICK · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPICK / kBLUR · 63.016997 / 0 | sPICK / kBASE · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHOLD / iIN · 4.0 / 13.68 | column · iHOLD / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHOLD / iIN · 4.0 / 13.68 | column · iHOLD / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHOLD / iIN · 4.0 / 13.68 | reach · kBLUR / sPICK · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kBLUR / sPICK · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
