# P173-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can touch alone change the pitch attack? Tune 220 Hz, BEND 100 cents, TIP midway and DEC 1 s. Alternate HIT peaks of 3 and 5 V into OUT. Alternate soft and hard strikes after full decay. Tension follows energy down to the same unbent root.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold BEND with the thumb and roll TUNE or TIP along the right column. Try Play for two independent hands. Put the right hand on BEND. Reach across to TUNE above the fan of leads. Set TIP separately before returning to the stroke. Keep for an accent that settles into tune.

## Try to reject the choice

With all leads hanging, sweep BEND to both ends while operating TIP. Reject a snag, hidden legend or unintended change. Initial offsets must be 36 and 100 cents within 3 cents. Reject either above 1 cent at 0.5 s.

[Image assessment](../review.md#p173-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold BEND with the thumb and roll TUNE or TIP along the right column.

Try BEND with TUNE, BEND with TIP. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sBEND · 0.4 / 0.1.

Patch left to right below the hands. HIT → PITCH → OUT. Drop leads vertically. Vertical leads cover 53.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on BEND. Reach across to TUNE above the fan of leads. Set TIP separately before returning to the stroke.

Try BEND with TUNE, BEND with TIP. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sBEND · 3.4461 / 0.1.

Patch left to right below the hands. HIT → PITCH → OUT. Drop leads vertically. Vertical leads cover 32.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P173-Core.md) · [All 183 fitted instances](../../C35/P173-Core.csv) · [BOM](../../C35/P173-Core-bom.md)

Parsed circuit digest `1658e157c0c4942eb44f32be64b04980f600ccbdd320d3ed77cf6fa41e084eb4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.2, 104 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 15.0, 108 | 22.66, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sBEND | partsBEND | BEND | Add up to 120 cents per unit energy | 6, 50 | 39.32, 53 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 49 | 22.32, 74 |
| kTIP | partkTIP | TIP | Mix upper mode from 0…50 percent | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.1 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / iPITCH · 0.3 / 0.1 | iHIT / support · 0.35 / 0.05 |
| drape | kTIP / oOUT · 15.290873 / 0.1 | iPITCH / kDEC · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iPITCH PITCH · 3.248 / 0.05 | oOUT OUT / iPITCH PITCH · 10.908 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kDEC / sBEND · 5.55 / 0.1 | kDEC / sBEND · 8.5961 / 0.1 |
| plug | iHIT / iPITCH · 0.584895 / 0.1 | iHIT / iPITCH · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sBEND · 0.4 / 0.1 | kDEC / sBEND · 3.4461 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sBEND / kTUNE · 56.409132 / 0 | sBEND / kTUNE · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iPITCH · 4.0 / 13.68 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iPITCH · 4.0 / 13.68 | column · iHIT / iPITCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iPITCH · 4.0 / 13.68 | adjacent · kTIP / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTIP / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kTIP / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTIP / neighbour · -0.5523 / 0.05 |
