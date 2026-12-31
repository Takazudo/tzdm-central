# P173-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can touch alone change the pitch attack? Tune 220 Hz, BEND 100 cents, TIP midway and DEC 1 s. Alternate HIT peaks of 3 and 5 V into OUT. Turn SAG to 120 ms and bring STOP high at 200 ms. Peak-follow squared magnitude with an exponential release floor. STOP clears discs and memory before accepting any strike.

Choose Compact at 9 HP to save 1 HP. Balance the attack against the falling pitch. Start at TUNE, then pinch between BEND and SAG in the right finger column. Find SAG 13 mm above the centre of BEND. Try Play for two independent hands. Set TUNE at the top. Move BEND with the right hand, keeping the other hand on SAG, 1 mm below the centre of BEND. The low rail takes the leads outside both arcs. Reserve for notes whose pitch should outlast their loudness.

## Try to reject the choice

With all leads hanging, sweep BEND to both ends while operating SAG. Reject a snag, hidden legend or unintended change. At 100 ms expect 43.46±1 cents after a full strike. Reject any held pitch residue after STOP.

[Image assessment](../review.md#p173-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Balance the attack against the falling pitch. Start at TUNE, then pinch between BEND and SAG in the right finger column. Find SAG 13 mm above the centre of BEND.

Try BEND with TUNE, BEND with SAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kSAG / sBEND · 0.25 / 0.1.

Patch top to bottom at left. HIT → PITCH → STOP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set TUNE at the top. Move BEND with the right hand, keeping the other hand on SAG, 1 mm below the centre of BEND. The low rail takes the leads outside both arcs.

Try BEND with TUNE, BEND with SAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kSAG / sBEND · 2.5 / 0.1.

Patch left to right below the hands. HIT → PITCH → STOP → OUT. Drop leads vertically. Vertical leads cover 38.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P173-B.md) · [All 196 fitted instances](../../C35/P173-B.csv) · [BOM](../../C35/P173-B-bom.md)

Parsed circuit digest `993a59f6b2fa8c7d4e5af11fa83c96d44fdeb5ad02de889454ed8967a7e7d990`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 5.45, 49.0 | 18.567, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sBEND | partsBEND | BEND | Add up to 120 cents per unit energy | 21.27, 59 | 44.5, 51 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75 | 9.5, 82 |
| kTIP | partkTIP | TIP | Mix upper mode from 0…50 percent | 36.02, 103 | 9.5, 42 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iSTOP | tipSTOP | STOP | Silence and inhibit both modes | 5.45, 79.0 | 31.933, 108 |
| kSAG | partkSAG | SAG | Stretch tension memory by 0…120 ms | 36.02, 46 | 27.5, 52 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iPITCH · 30.0 / 13.68 | — |
| drape | iHIT / sBEND · 8.32 / 0.1 | iHIT / kDEC · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBEND BEND / iSTOP STOP · 5.7332 / 0.05 | iSTOP STOP / iPITCH PITCH · 6.0352 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kSAG / sBEND · 5.4 / 0.1 | kSAG / sBEND · 7.65 / 0.1 |
| plug | iPITCH / sBEND · 7.47 / 0.1 | iPITCH / iSTOP · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSAG / sBEND · 0.25 / 0.1 | kSAG / sBEND · 2.5 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sBEND / kTUNE · 47.814993 / 0 | sBEND / kTUNE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sBEND · -9.6506 / 0.1 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sBEND · -7.9907 / 0.1 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sBEND · -6.3634 / 0.1 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sBEND · -4.7361 / 0.1 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSAG / sBEND · -3.0567 / 0.1 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSAG / sBEND · -1.3839 / 0.1 | adjacent · kDEC / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDEC / neighbour · -0.4745 / 0.05 |
