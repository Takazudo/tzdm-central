# P171-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one gong pulse without detuning its centre? Set BASE 440 Hz, SPLIT 4 Hz, LOSS 1 s. Pulse HIT with IN quiet and listen at OUT. Set SOFT 20 ms and raise KILL with the next HIT. Latch the ramp length, scale both states linearly to zero. Inhibit input until KILL falls.

Choose Compact at 9 HP to save 2 HP. Count beats against the remaining tail or close it by hand. Start at BASE, then pinch between SPLIT and SOFT in the left finger column. Find SOFT 22 mm below the centre of SPLIT. Try Play for two independent hands. Set BASE at the top. Move SPLIT with the left hand, keeping the other hand on SOFT, 2 mm above the centre of SPLIT. The low rail takes the leads outside both arcs. Keep as a hand choke when a hard cut clicks.

## Try to reject the choice

With all leads hanging, sweep SPLIT to both ends while operating SOFT. Reject a snag, hidden legend or unintended change. Reject new energy while high or residual above −90 dB at 21 ms. Repeat at 1 ms.

[Image assessment](../review.md#p171-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Count beats against the remaining tail or close it by hand. Start at BASE, then pinch between SPLIT and SOFT in the left finger column. Find SOFT 22 mm below the centre of SPLIT.

Try SPLIT with BASE, SPLIT with SOFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kSOFT / sSPLIT · 1.721128 / 0.1.

Patch top to bottom at right. HIT → IN → VOCT → KILL → OUT. Drop leads vertically. Vertical leads cover 19.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move SPLIT with the left hand, keeping the other hand on SOFT, 2 mm above the centre of SPLIT. The low rail takes the leads outside both arcs.

Try SPLIT with BASE, SPLIT with SOFT. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. HIT → IN → VOCT → KILL → OUT. Drop leads vertically. Vertical leads cover 42.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P171-B.md) · [All 191 fitted instances](../../C35/P171-B.csv) · [BOM](../../C35/P171-B-bom.md)

Parsed circuit digest `674b4482c7c46152a933979af8b2c05dce66af021646412cf0c0c0523841a287`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 19 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 37 | 16.47, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 39.87, 55 | 27.74, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sSPLIT | partsSPLIT | SPLIT | Separate partners by 0…12 Hz | 24.05, 81 | 6.0, 38 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 41 | 45.98, 53 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 50.28, 100 |
| iKILL | tipKILL | KILL | Retire both partners | 39.87, 73 | 39.01, 108 |
| kSOFT | partkSOFT | SOFT | Set kill ramp 1…40 ms | 9.3, 103 | 23.0, 36 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 18.0 / 13.68 | — |
| drape | iHIT / sSPLIT · 8.32 / 0.1 | kLOSS / oOUT · 36.196292 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPLIT SPLIT / oOUT OUT · 3.7008 / 0.05 | iVOCT VOCT / iKILL KILL · 4.8632 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kSOFT / sSPLIT · 6.871128 / 0.1 | kSOFT / sSPLIT · 7.65 / 0.1 |
| plug | iKILL / sSPLIT · 7.47 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSOFT / sSPLIT · 1.721128 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | iHIT / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sSPLIT / kBASE · 26.354434 / 0 | sSPLIT / kBASE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.784347 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sSPLIT · -6.188611 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sSPLIT · -5.122714 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sSPLIT · -3.92802 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -2.8438 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kBASE / neighbour · -1.7849 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
