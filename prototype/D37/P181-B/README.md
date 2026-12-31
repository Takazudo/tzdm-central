# P181-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a bridge bend two pitches in opposite directions? Set TUNE 220 Hz, NOTE zero, LOSS 2 s and BRIDGE .6. Pulse PLUCK and monitor OUT. Set FELT ten per second and hold PEDAL during the second pluck. Multiply only the short return by exp(−FELT S/fs) unless the pedal lifts.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold BRIDGE with the thumb and roll TUNE or FELT along the right column. Try Play for two independent hands. Put the right hand on BRIDGE. Reach across to TUNE above the fan of leads. Set FELT separately before returning to the stroke. Keep to articulate the afterlength independently.

## Try to reject the choice

With all leads hanging, sweep BRIDGE to both ends while operating FELT. Reject a snag, hidden legend or unintended change. After 100 ms require short amplitude ratio .368±.01 damped versus lifted. Reject any change in long loss.

[Image assessment](../review.md#p181-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold BRIDGE with the thumb and roll TUNE or FELT along the right column.

Try BRIDGE with TUNE, BRIDGE with FELT. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sBRIDGE · 0.25 / 0.1.

Patch top to bottom at left. IN → PLUCK → NOTE → PEDAL → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on BRIDGE. Reach across to TUNE above the fan of leads. Set FELT separately before returning to the stroke.

Try BRIDGE with TUNE, BRIDGE with FELT. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPLUCK · 1.27 / 0.1.

Patch left to right below the hands. IN → PLUCK → NOTE → PEDAL → OUT. Drop leads vertically. Vertical leads cover 42.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P181-B.md) · [All 191 fitted instances](../../C37/P181-B.csv) · [BOM](../../C37/P181-B-bom.md)

Parsed circuit digest `181530b82a7a949f7d076381661ab55ac66ab048165a72d18695f08f71f964cd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPLUCK | tipPLUCK | PLUCK | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 5.45, 64.0 | 27.74, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sBRIDGE | partsBRIDGE | BRIDGE | Increase playing fraction 0.55…0.85 | 21.27, 57 | 49.48, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 61.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 50.28, 108 |
| kFELT | partkFELT | FELT | Add 0…20 per second loss | 36.02, 103.0 | 9.5, 50 |
| iPEDAL | tipPEDAL | PEDAL | Lift felt while high | 5.45, 86.5 | 39.01, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFELT / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPLUCK · 22.5 / 13.68 | — |
| drape | iIN / sBRIDGE · 8.32 / 0.1 | iNOTE / kLOSS · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBRIDGE BRIDGE / iPEDAL PEDAL · 0.1116 / 0.05 | iPLUCK PLUCK / iNOTE NOTE · 3.368 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLOSS / sBRIDGE · 5.4 / 0.1 | kLOSS / sBRIDGE · 8.5961 / 0.1 |
| plug | iNOTE / sBRIDGE · 7.47 / 0.1 | iIN / iPLUCK · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sBRIDGE · 0.25 / 0.1 | iIN / iPLUCK · 1.27 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sBRIDGE / kFELT · 41.999008 / 0 | sBRIDGE / kTUNE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sBRIDGE · -9.6506 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sBRIDGE · -7.9907 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sBRIDGE · -6.3634 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sBRIDGE · -4.7361 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sBRIDGE · -3.0567 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sBRIDGE · -1.3839 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iPLUCK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFELT / neighbour · -0.3527 / 0.05 |
