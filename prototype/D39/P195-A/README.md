# P195-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one note ignore a fresh hit while its neighbours ring? Set BASE 220 Hz, DEC 1 s, PICK index two and BLUR zero. Feed IN, raise HOLD then repeat the burst. Monitor OUT. Patch PICKV +5 V before HOLD and listen to FREE. Clamp shifted centre to five. Route the unlocked sum separately at the same gain.

Choose Compact at 9 HP to save 2 HP. Set the island width before catching or releasing a note. Start at BASE, then pinch between PICK and BLUR in the right finger column. Find BLUR 20 mm above the centre of PICK. Try Play for two independent hands. Set BASE at the top. Move PICK with the right hand, keeping the other hand on BLUR, 14 mm below the centre of PICK. The low rail takes the leads outside both arcs. Prefer to process only incoming notes.

## Try to reject the choice

With all leads hanging, sweep PICK to both ends while operating BLUR. Reject a snag, hidden legend or unintended change. Require no sixth harmonic on FREE while held. Reject any change of the mask under later CV motion.

[Image assessment](../review.md#p195-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Set the island width before catching or releasing a note. Start at BASE, then pinch between PICK and BLUR in the right finger column. Find BLUR 20 mm above the centre of PICK.

Try PICK with BASE, PICK with BLUR. Release the grip to read the marks. Closest simultaneous clearance in mm is kBLUR / sPICK · 0.995967 / 0.1.

Patch top to bottom at left. IN → HOLD → PICKV → OUT → FREE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move PICK with the right hand, keeping the other hand on BLUR, 14 mm below the centre of PICK. The low rail takes the leads outside both arcs.

Try PICK with BASE, PICK with BLUR. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLD / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → HOLD → PICKV → OUT → FREE. Drop leads vertically. Vertical leads cover 43.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P195-A.md) · [All 194 fitted instances](../../C39/P195-A.csv) · [BOM](../../C39/P195-A-bom.md)

Parsed circuit digest `e5859190c9dfb52efd78cc0c9c545d1f48943a9681137d1aecf8b1e9bad6862d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHOLD | tipHOLD | HOLD | Latch and protect selected bands | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sPICK | partsPICK | PICK | Select one of six centres | 21.27, 81 | 49.48, 38 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 82 |
| kBLUR | partkBLUR | BLUR | Include zero to two adjacent bands per side | 36.02, 61 | 32.48, 52 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iPICKV | tipPICKV | PICKV | Offset selection by ±3 positions | 5.45, 64.0 | 27.74, 108 |
| oFREE | partoFREE | FREE | Only unlocked bands | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHOLD / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHOLD / iIN · 22.5 / 13.68 | — |
| drape | iHOLD / sPICK · 8.32 / 0.1 | iIN / kDEC · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPICK PICK / oFREE FREE · 3.1324 / 0.05 | iPICKV PICKV / iHOLD HOLD · 3.554 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iPICKV PICKV / iPICKV · 0.6044 / 0.05 |
| motion | kBLUR / sPICK · 6.145967 / 0.1 | kBLUR / sPICK · 7.65 / 0.1 |
| plug | oOUT / sPICK · 7.47 / 0.1 | iHOLD / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBLUR / sPICK · 0.995967 / 0.1 | iHOLD / iIN · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPICK / kBASE · 26.354434 / 0 | sPICK / kBASE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBLUR / sPICK · -7.711835 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBLUR / sPICK · -6.441868 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBLUR / sPICK · -5.078389 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBLUR / sPICK · -3.641996 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBLUR / sPICK · -2.11002 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | column · iHOLD / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOLD / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
