# P195-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one note ignore a fresh hit while its neighbours ring? Set BASE 220 Hz, DEC 1 s, PICK index two and BLUR zero. Feed IN, raise HOLD then repeat the burst. Monitor OUT. Move PICK while holding through the next burst. The original mask stays locked until release.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold PICK with the thumb and roll BASE or BLUR along the right column. Try Play for two independent hands. Put the right hand on PICK. Reach across to BASE above the fan of leads. Set BLUR separately before returning to the stroke. Keep for protecting a note over changing material.

## Try to reject the choice

With all leads hanging, sweep PICK to both ends while operating BLUR. Reject a snag, hidden legend or unintended change. Reject changed locked magnitudes above 10⁻⁶ or failure of an unlocked neighbour to accept input.

[Image assessment](../review.md#p195-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold PICK with the thumb and roll BASE or BLUR along the right column.

Try PICK with BASE, PICK with BLUR. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sPICK · 0.4 / 0.1.

Patch left to right below the hands. IN → HOLD → OUT. Drop leads vertically. Vertical leads cover 52.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on PICK. Reach across to BASE above the fan of leads. Set BLUR separately before returning to the stroke.

Try PICK with BASE, PICK with BLUR. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sPICK · 3.4461 / 0.1.

Patch left to right below the hands. IN → HOLD → OUT. Drop leads vertically. Vertical leads cover 31.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P195-Core.md) · [All 175 fitted instances](../../C39/P195-Core.csv) · [BOM](../../C39/P195-Core-bom.md)

Parsed circuit digest `372a769d6fbc3f4c89db4a7a83c039309e306f265bf566fe897b59dce09392f4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iHOLD | tipHOLD | HOLD | Latch and protect selected bands | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sPICK | partsPICK | PICK | Select one of six centres | 6, 50 | 39.32, 53 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 49 | 22.32, 74 |
| kBLUR | partkBLUR | BLUR | Include zero to two adjacent bands per side | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHOLD / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kBLUR / oOUT · 15.290873 / 0.1 | iHOLD / kDEC · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iHOLD HOLD · 3.422 / 0.05 | oOUT OUT / iHOLD HOLD · 11.082 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDEC / sPICK · 5.55 / 0.1 | kDEC / sPICK · 8.5961 / 0.1 |
| plug | iHOLD / iIN · 0.584895 / 0.1 | iHOLD / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sPICK · 0.4 / 0.1 | kDEC / sPICK · 3.4461 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPICK / kBASE · 56.409132 / 0 | sPICK / kBASE · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHOLD / iIN · 4.0 / 13.68 | column · iHOLD / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHOLD / iIN · 4.0 / 13.68 | column · iHOLD / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHOLD / iIN · 4.0 / 13.68 | adjacent · kBASE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
