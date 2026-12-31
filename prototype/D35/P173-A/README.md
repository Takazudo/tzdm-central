# P173-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can touch alone change the pitch attack? Tune 220 Hz, BEND 100 cents, TIP midway and DEC 1 s. Alternate HIT peaks of 3 and 5 V into OUT. Repeat identical 5 V HIT pulses after full decay, stepping FORCE from 0 to 5 V between them. Monitor ROOT. Replace peak estimate by 0.2+0.16 FORCE. Isolate the lower mode before TIP.

Choose Compact at 9 HP to save 2 HP. Balance the attack against the falling pitch. Start at TUNE, then pinch between BEND and DEC in the left finger column. Find DEC 22 mm below the centre of BEND. Try Play for two independent hands. Set TUNE at the top. Move BEND with the left hand, keeping the other hand on DEC, 2 mm above the centre of BEND. The low rail takes the leads outside both arcs. Prefer for sequenced accents independent of trigger shape.

## Try to reject the choice

With all leads hanging, sweep BEND to both ends while operating DEC. Reject a snag, hidden legend or unintended change. Require offsets of 4 and 100 cents. Reject a TIP-dependent level on ROOT.

[Image assessment](../review.md#p173-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Balance the attack against the falling pitch. Start at TUNE, then pinch between BEND and DEC in the left finger column. Find DEC 22 mm below the centre of BEND.

Try BEND with TUNE, BEND with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sBEND · 1.721128 / 0.1.

Patch top to bottom at right. HIT → PITCH → FORCE → OUT → ROOT. Drop leads vertically. Vertical leads cover 23.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set TUNE at the top. Move BEND with the left hand, keeping the other hand on DEC, 2 mm above the centre of BEND. The low rail takes the leads outside both arcs.

Try BEND with TUNE, BEND with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is iFORCE / iPITCH · 1.27 / 0.1.

Patch left to right below the hands. HIT → PITCH → FORCE → OUT → ROOT. Drop leads vertically. Vertical leads cover 46.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P173-A.md) · [All 194 fitted instances](../../C35/P173-A.csv) · [BOM](../../C35/P173-A-bom.md)

Parsed circuit digest `9c152ec1cbd74ec44f194d923b8d532f421c3306d6c38f3559d6b9328f45b769`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 19.0 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 39.87, 41.5 | 16.47, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sBEND | partsBEND | BEND | Add up to 120 cents per unit energy | 24.05, 81 | 6.0, 38 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 23.0, 36 |
| kTIP | partkTIP | TIP | Mix upper mode from 0…50 percent | 9.3, 41 | 45.98, 53 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iFORCE | tipFORCE | FORCE | Latch hit amplitude 0.2…1 for 0…5 V | 39.87, 64.0 | 27.74, 108 |
| oROOT | partoROOT | ROOT | Lower mode alone | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iFORCE / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iFORCE / iPITCH · 22.5 / 13.68 | — |
| drape | iFORCE / sBEND · 8.32 / 0.1 | kTIP / oROOT · 44.167835 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBEND BEND / oROOT ROOT · 1.9864 / 0.05 | iPITCH PITCH / iFORCE FORCE · 3.0836 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kDEC / sBEND · 6.871128 / 0.1 | kDEC / sBEND · 7.65 / 0.1 |
| plug | oOUT / sBEND · 7.47 / 0.1 | iFORCE / iPITCH · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sBEND · 1.721128 / 0.1 | iFORCE / iPITCH · 1.27 / 0.1 |
| screw | iHIT / M3-1 · 8.0 / 0.05 | kTUNE / M3-1 · 5.0 / 0.05 |
| span | sBEND / kTUNE · 26.354434 / 0 | sBEND / kTUNE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -6.188611 / 0.1 | column · iFORCE / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -5.122714 / 0.1 | column · iFORCE / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -3.92802 / 0.1 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kDEC / neighbour · -2.8438 / 0.05 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kDEC / neighbour · -1.7849 / 0.05 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kDEC / neighbour · -0.7301 / 0.05 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTIP / neighbour · -0.3527 / 0.05 |
