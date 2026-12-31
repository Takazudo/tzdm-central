# P171-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one gong pulse without detuning its centre? Set BASE 440 Hz, SPLIT 4 Hz, LOSS 1 s. Pulse HIT with IN quiet and listen at OUT. Set SOFT 20 ms and raise KILL with the next HIT. Latch the ramp length, scale both states linearly to zero. Inhibit input until KILL falls.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold SPLIT with the thumb and roll BASE or SOFT along the right column. Try Play for two independent hands. Put the right hand on SPLIT. Reach across to BASE above the fan of leads. Set SOFT separately before returning to the stroke. Keep as a hand choke when a hard cut clicks.

## Try to reject the choice

With all leads hanging, sweep SPLIT to both ends while operating SOFT. Reject a snag, hidden legend or unintended change. Reject new energy while high or residual above −90 dB at 21 ms. Repeat at 1 ms.

[Image assessment](../review.md#p171-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold SPLIT with the thumb and roll BASE or SOFT along the right column.

Try SPLIT with BASE, SPLIT with SOFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sSPLIT · 0.25 / 0.1.

Patch top to bottom at left. HIT → IN → VOCT → KILL → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on SPLIT. Reach across to BASE above the fan of leads. Set SOFT separately before returning to the stroke.

Try SPLIT with BASE, SPLIT with SOFT. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. HIT → IN → VOCT → KILL → OUT. Drop leads vertically. Vertical leads cover 42.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P171-B.md) · [All 191 fitted instances](../../C35/P171-B.csv) · [BOM](../../C35/P171-B-bom.md)

Parsed circuit digest `f197ad1a2b01fb4885744c1fb420715c000701ca78eb57749da8b59b95b98085`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 41.5 | 16.47, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 5.45, 64.0 | 27.74, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sSPLIT | partsSPLIT | SPLIT | Separate partners by 0…12 Hz | 21.27, 57 | 49.48, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 61.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 50.28, 108 |
| iKILL | tipKILL | KILL | Retire both partners | 5.45, 86.5 | 39.01, 108 |
| kSOFT | partkSOFT | SOFT | Set kill ramp 1…40 ms | 36.02, 103.0 | 9.5, 50 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 22.5 / 13.68 | — |
| drape | iHIT / sSPLIT · 8.32 / 0.1 | iVOCT / kLOSS · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPLIT SPLIT / iKILL KILL · 2.7904 / 0.05 | iVOCT VOCT / iKILL KILL · 4.8632 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kLOSS / sSPLIT · 5.4 / 0.1 | kLOSS / sSPLIT · 8.5961 / 0.1 |
| plug | iVOCT / sSPLIT · 7.47 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sSPLIT · 0.25 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sSPLIT / kSOFT · 41.999008 / 0 | sSPLIT / kBASE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -9.6506 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -7.9907 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -6.3634 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -4.7361 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sSPLIT · -3.0567 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -1.3839 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
