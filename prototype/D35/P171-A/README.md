# P171-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one gong pulse without detuning its centre? Set BASE 440 Hz, SPLIT 4 Hz, LOSS 1 s. Pulse HIT with IN quiet and listen at OUT. Feed BEAT +5 V, compare EVEN with OUT. Add 6 Hz before symmetric tuning. Route the lower axis separately to the second DAC.

Choose Compact at 9 HP to save 4 HP. Run leads down the left seam. Hold SPLIT with the thumb and roll BASE or LOSS along the right column. Try Play for two independent hands. Put the right hand on SPLIT. Reach across to BASE above the fan of leads. Set LOSS separately before returning to the stroke. Prefer for measuring a moving pair against one branch.

## Try to reject the choice

With all leads hanging, sweep SPLIT to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. Require 435 Hz on EVEN and ten maxima/s on OUT. Reject leakage of the upper tone above −50 dBc.

[Image assessment](../review.md#p171-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold SPLIT with the thumb and roll BASE or LOSS along the right column.

Try SPLIT with BASE, SPLIT with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iVOCT / sSPLIT · 5.32 / 0.1.

Patch top to bottom at left. HIT → IN → VOCT → BEAT → OUT → EVEN. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put the right hand on SPLIT. Reach across to BASE above the fan of leads. Set LOSS separately before returning to the stroke.

Try SPLIT with BASE, SPLIT with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iBEAT / iVOCT · 1.048 / 0.1.

Patch left to right below the hands. HIT → IN → VOCT → BEAT → OUT → EVEN. Drop leads vertically. Vertical leads cover 46.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P171-A.md) · [All 199 fitted instances](../../C35/P171-A.csv) · [BOM](../../C35/P171-A-bom.md)

Parsed circuit digest `107cb05887dce970c9a8e79f95413ead904f7ec34535b9060644c45ec9b91ec3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 37.0 | 16.248, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 5.45, 55.0 | 27.296, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sSPLIT | partsSPLIT | SPLIT | Separate partners by 0…12 Hz | 21.27, 57 | 59.64, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103.0 | 42.64, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 91.0 | 49.392, 108 |
| iBEAT | tipBEAT | BEAT | Add ±6 Hz to separation | 5.45, 73.0 | 38.344, 108 |
| oEVEN | partoEVEN | EVEN | Symmetric component alone (lower partner) | 5.45, 109.0 | 60.44, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iBEAT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iBEAT / iVOCT · 18.0 / 13.68 | — |
| drape | iHIT / sSPLIT · 8.32 / 0.1 | iBEAT / kLOSS · 23.270331 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPLIT SPLIT / oOUT OUT · 4.6788 / 0.05 | iVOCT VOCT / iBEAT BEAT · 4.0556 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kBASE / sSPLIT · 17.763189 / 0.1 | kLOSS / sSPLIT · 8.5961 / 0.1 |
| plug | iVOCT / sSPLIT · 7.47 / 0.1 | iBEAT / iVOCT · 1.048 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iVOCT / sSPLIT · 5.32 / 0.1 | iBEAT / iVOCT · 1.048 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sSPLIT / kLOSS · 41.999008 / 0 | sSPLIT / kBASE · 35.414929 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.24 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | legend · oEVEN EVEN / kLOSS · -6.0 / 0.05 | column · iBEAT / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -4.8959 / 0.05 | column · iBEAT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -3.8698 / 0.05 | column · iBEAT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -2.8438 / 0.05 | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kBASE / neighbour · -1.7849 / 0.05 | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iBEAT / iVOCT · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.2294 / 0.05 |
