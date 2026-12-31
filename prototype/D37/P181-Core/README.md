# P181-Core · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a bridge bend two pitches in opposite directions? Set TUNE 220 Hz, NOTE zero, LOSS 2 s and BRIDGE .6. Pulse PLUCK and monitor OUT. Move BRIDGE from .6 to .75. Playing frequency drops from 366.67 to 293.33 Hz while the short string rises from 550 to 880 Hz.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold BRIDGE with the thumb and roll TUNE or LOSS along the right column. Try Play for two independent hands. Put the right hand on BRIDGE. Reach across to TUNE above the fan of leads. Set LOSS separately before returning to the stroke. Keep for contrary motion without extra CV.

## Try to reject the choice

With all leads hanging, sweep BRIDGE to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. Reject |L+S−T| above 10⁻⁹ samples or S below 6.39 samples at the highest allowed root.

[Image assessment](../review.md#p181-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold BRIDGE with the thumb and roll TUNE or LOSS along the right column.

Try BRIDGE with TUNE, BRIDGE with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iPLUCK / sBRIDGE · 5.32 / 0.1.

Patch top to bottom at left. IN → PLUCK → NOTE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on BRIDGE. Reach across to TUNE above the fan of leads. Set LOSS separately before returning to the stroke.

Try BRIDGE with TUNE, BRIDGE with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iNOTE / iPLUCK · 3.366 / 0.1.

Patch left to right below the hands. IN → PLUCK → NOTE → OUT. Drop leads vertically. Vertical leads cover 27.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P181-Core.md) · [All 180 fitted instances](../../C37/P181-Core.csv) · [BOM](../../C37/P181-Core-bom.md)

Parsed circuit digest `f410cad0181c9ad3177037e0ffb01d07fc3d889fe5331814229a22c27964b067`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPLUCK | tipPLUCK | PLUCK | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 5.45, 79.0 | 31.933, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sBRIDGE | partsBRIDGE | BRIDGE | Increase playing fraction 0.55…0.85 | 21.27, 57 | 44.5, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103.0 | 27.5, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOSS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPLUCK · 30.0 / 13.68 | — |
| drape | iIN / sBRIDGE · 8.32 / 0.1 | iNOTE / kLOSS · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBRIDGE BRIDGE / iNOTE NOTE · 3.7476 / 0.05 | iPLUCK PLUCK / iNOTE NOTE · 5.464 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTUNE / sBRIDGE · 17.763189 / 0.1 | kLOSS / sBRIDGE · 8.5961 / 0.1 |
| plug | iPLUCK / sBRIDGE · 7.47 / 0.1 | iNOTE / iPLUCK · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iPLUCK / sBRIDGE · 5.32 / 0.1 | iNOTE / iPLUCK · 3.366 / 0.1 |
| screw | kTUNE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sBRIDGE / kLOSS · 41.999008 / 0 | sBRIDGE / kTUNE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | adjacent · kLOSS / neighbour · -5.9424 / 0.05 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLOSS / neighbour · -4.8959 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLOSS / neighbour · -3.8698 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLOSS / neighbour · -2.8438 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kLOSS / neighbour · -1.7849 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kLOSS / neighbour · -0.7301 / 0.05 | adjacent · kTUNE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kTUNE / neighbour · -0.4745 / 0.05 |
