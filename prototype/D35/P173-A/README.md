# P173-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can touch alone change the pitch attack? Tune 220 Hz, BEND 100 cents, TIP midway and DEC 1 s. Alternate HIT peaks of 3 and 5 V into OUT. Repeat identical 5 V HIT pulses after full decay, stepping FORCE from 0 to 5 V between them. Monitor ROOT. Replace peak estimate by 0.2+0.16 FORCE. Isolate the lower mode before TIP.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold BEND with the thumb and roll TUNE or TIP along the right column. Try Play for two independent hands. Put the right hand on BEND. Reach across to TUNE above the fan of leads. Set TIP separately before returning to the stroke. Prefer for sequenced accents independent of trigger shape.

## Try to reject the choice

With all leads hanging, sweep BEND to both ends while operating TIP. Reject a snag, hidden legend or unintended change. Require offsets of 4 and 100 cents. Reject a TIP-dependent level on ROOT.

[Image assessment](../review.md#p173-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold BEND with the thumb and roll TUNE or TIP along the right column.

Try BEND with TUNE, BEND with TIP. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sBEND · 0.25 / 0.1.

Patch top to bottom at left. HIT → PITCH → FORCE → OUT → ROOT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on BEND. Reach across to TUNE above the fan of leads. Set TIP separately before returning to the stroke.

Try BEND with TUNE, BEND with TIP. Release the grip to read the marks. Closest simultaneous clearance in mm is iFORCE / iPITCH · 1.27 / 0.1.

Patch left to right below the hands. HIT → PITCH → FORCE → OUT → ROOT. Drop leads vertically. Vertical leads cover 46.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P173-A.md) · [All 194 fitted instances](../../C35/P173-A.csv) · [BOM](../../C35/P173-A-bom.md)

Parsed circuit digest `e97396ffbb7c5079dca3eded83c14eb23993740c821ae7007d26ec44f26918b7`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 5.45, 41.5 | 16.47, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sBEND | partsBEND | BEND | Add up to 120 cents per unit energy | 21.27, 57 | 49.48, 53 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 61.0 | 32.48, 74 |
| kTIP | partkTIP | TIP | Mix upper mode from 0…50 percent | 36.02, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iFORCE | tipFORCE | FORCE | Latch hit amplitude 0.2…1 for 0…5 V | 5.45, 64.0 | 27.74, 108 |
| oROOT | partoROOT | ROOT | Lower mode alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iFORCE / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iFORCE / iPITCH · 22.5 / 13.68 | — |
| drape | iFORCE / sBEND · 8.32 / 0.1 | iFORCE / kDEC · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBEND BEND / oOUT OUT · 3.7524 / 0.05 | iPITCH PITCH / iFORCE FORCE · 3.0836 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kDEC / sBEND · 5.4 / 0.1 | kDEC / sBEND · 8.5961 / 0.1 |
| plug | iFORCE / sBEND · 7.47 / 0.1 | iFORCE / iPITCH · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sBEND · 0.25 / 0.1 | iFORCE / iPITCH · 1.27 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sBEND / kTIP · 41.999008 / 0 | sBEND / kTUNE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -9.6506 / 0.1 | column · iFORCE / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -7.9907 / 0.1 | column · iFORCE / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -6.3634 / 0.1 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -4.7361 / 0.1 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDEC / sBEND · -3.0567 / 0.1 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sBEND · -1.3839 / 0.1 | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFORCE / iPITCH · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTIP / neighbour · -0.3527 / 0.05 |
