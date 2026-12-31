# P171-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one gong pulse without detuning its centre? Set BASE 440 Hz, SPLIT 4 Hz, LOSS 1 s. Pulse HIT with IN quiet and listen at OUT. Feed BEAT +5 V, compare EVEN with OUT. Add 6 Hz before symmetric tuning. Route the lower axis separately to the second DAC.

Choose Compact at 9 HP to save 4 HP. Count beats against the remaining tail or close it by hand. Start at BASE, then pinch between SPLIT and LOSS in the left finger column. Find LOSS 11 mm below the centre of SPLIT. Try Play for two independent hands. Set BASE at the top. Move SPLIT with the left hand, keeping the other hand on LOSS, 28 mm above the centre of SPLIT. The low rail takes the leads outside both arcs. Prefer for measuring a moving pair against one branch.

## Try to reject the choice

With all leads hanging, sweep SPLIT to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. Require 435 Hz on EVEN and ten maxima/s on OUT. Reject leakage of the upper tone above −50 dBc.

[Image assessment](../review.md#p171-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Count beats against the remaining tail or close it by hand. Start at BASE, then pinch between SPLIT and LOSS in the left finger column. Find LOSS 11 mm below the centre of SPLIT.

Try SPLIT with BASE, SPLIT with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sSPLIT · 0.25 / 0.1.

Patch top to bottom at right. HIT → IN → VOCT → BEAT → OUT → EVEN. Drop leads vertically. Vertical leads cover 20.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Set BASE at the top. Move SPLIT with the left hand, keeping the other hand on LOSS, 28 mm above the centre of SPLIT. The low rail takes the leads outside both arcs.

Try SPLIT with BASE, SPLIT with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iBEAT / iVOCT · 1.048 / 0.1.

Patch left to right below the hands. HIT → IN → VOCT → BEAT → OUT → EVEN. Drop leads vertically. Vertical leads cover 46.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P171-A.md) · [All 199 fitted instances](../../C35/P171-A.csv) · [BOM](../../C35/P171-A-bom.md)

Parsed circuit digest `2f301238e9e1e911b07e888ee802182a0be1c1c6d929f6d6cedb3d1ddda00069`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 19 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 37 | 16.248, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 39.87, 55 | 27.296, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 56.14, 20 |
| sSPLIT | partsSPLIT | SPLIT | Separate partners by 0…12 Hz | 24.05, 37 | 6.0, 64 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 48 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 91.0 | 49.392, 100 |
| iBEAT | tipBEAT | BEAT | Add ±6 Hz to separation | 39.87, 73 | 38.344, 108 |
| oEVEN | partoEVEN | EVEN | Symmetric component alone (lower partner) | 39.87, 109 | 60.44, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iBEAT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iBEAT / iVOCT · 18.0 / 13.68 | — |
| drape | iHIT / sSPLIT · 8.32 / 0.1 | iHIT / sSPLIT · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPLIT SPLIT / iBEAT BEAT · 6.6116 / 0.05 | iVOCT VOCT / iBEAT BEAT · 4.0556 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kLOSS / sSPLIT · 5.4 / 0.1 | kLOSS / sSPLIT · 11.9 / 0.1 |
| plug | iIN / sSPLIT · 7.47 / 0.1 | iBEAT / iVOCT · 1.048 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sSPLIT · 0.25 / 0.1 | iBEAT / iVOCT · 1.048 / 0.1 |
| screw | iHIT / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sSPLIT / kBASE · 68.625215 / 0 | sSPLIT / kBASE · 27.381818 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.24 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -9.6506 / 0.1 | column · iBEAT / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -7.9907 / 0.1 | column · iBEAT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -6.3634 / 0.1 | column · iBEAT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -4.7361 / 0.1 | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sSPLIT · -3.0567 / 0.1 | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -1.3839 / 0.1 | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.2294 / 0.05 |
