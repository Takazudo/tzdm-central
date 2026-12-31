# P199-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Set FLEX .6 and clamp over a .8 peak. Release without a fresh crossing. Clamp zeros paper and blocks rotation. Mark any contact during clamp as suppressed through release until d=0, even on a rising stroke.

Choose Compact at 8 HP to save 1 HP. Check the tap threshold against the moving sheet. Start at BASE, then pinch between GAP and FLEX in the left finger column. Find FLEX 3 mm below the centre of GAP. Try Play for two independent hands. Set BASE at the top. Move GAP with the left hand, keeping the other hand on FLEX, 28 mm above the centre of GAP. The low rail takes the leads outside both arcs. Keep for silently discarding a selected accent.

## Try to reject the choice

With all leads hanging, sweep GAP to both ends while operating FLEX. Reject a snag, hidden legend or unintended change. Reject a catch-up tap on release. The next fresh calibrated .8 crest at 220 Hz must accumulate .18 rad within .0001 rad at 96 kHz.

[Image assessment](../review.md#p199-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Check the tap threshold against the moving sheet. Start at BASE, then pinch between GAP and FLEX in the left finger column. Find FLEX 3 mm below the centre of GAP.

Try GAP with BASE, GAP with FLEX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFLEX / sGAP · 0.25 / 0.1.

Patch top to bottom at right. HIT → IN → CLAMP → OUT. Drop leads vertically. Vertical leads cover 20.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move GAP with the left hand, keeping the other hand on FLEX, 28 mm above the centre of GAP. The low rail takes the leads outside both arcs.

Try GAP with BASE, GAP with FLEX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLAMP / iIN · 1.64 / 0.1.

Patch left to right below the hands. HIT → IN → CLAMP → OUT. Drop leads vertically. Vertical leads cover 39.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P199-B.md) · [All 186 fitted instances](../../C40/P199-B.csv) · [BOM](../../C40/P199-B-bom.md)

Parsed circuit digest `ee2f14fbc275a47b55fbca83e2c4ff07089c6477d90d8eee5c76b2397169b5ac`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 34.85, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 34.85, 49.0 | 16.84, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 35.82, 20 |
| sGAP | partsGAP | GAP | Increase sheet clearance 0…1 | 24.05, 37 | 6.0, 64 |
| kPAPER | partkPAPER | PAPER | Tune sheet ratio 1.5…4 | 9.3, 61 | 35.82, 53 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 23.0, 70 |
| oOUT | partoOUT | OUT | Main body mix | 34.85, 109.0 | 40.12, 108 |
| iCLAMP | tipCLAMP | CLAMP | Pin sheet and inhibit taps | 34.85, 79.0 | 28.48, 108 |
| kFLEX | partkFLEX | FLEX | Set exchange angle coefficient 0.1…0.6 | 9.3, 40 | 23.0, 36 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iCLAMP / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iCLAMP / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sGAP · 3.3 / 0.1 | iHIT / sGAP · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGAP GAP / kFLEX FLEX · 8.7908 / 0.05 | oOUT OUT / iCLAMP CLAMP · 4.41 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kFLEX / sGAP · 5.4 / 0.1 | kTAIL / sGAP · 7.65 / 0.1 |
| plug | iIN / sGAP · 2.45 / 0.1 | iCLAMP / iIN · 1.64 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFLEX / sGAP · 0.25 / 0.1 | iCLAMP / iIN · 1.64 / 0.1 |
| screw | iHIT / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sGAP / kBASE · 68.625215 / 0 | sGAP / kBASE · 38.66905 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFLEX / sGAP · -9.0466 / 0.1 | column · iCLAMP / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFLEX / sGAP · -7.1799 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFLEX / sGAP · -5.3498 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFLEX / sGAP · -3.5199 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFLEX / sGAP · -1.6312 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
