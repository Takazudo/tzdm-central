# P171-Core · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one gong pulse without detuning its centre? Set BASE 440 Hz, SPLIT 4 Hz, LOSS 1 s. Pulse HIT with IN quiet and listen at OUT. Double SPLIT mid-tail. The envelope speeds up from four to eight cycles per second.

Choose Compact at 9 HP to save 1 HP. Count beats against the remaining tail or close it by hand. Start at BASE, then pinch between SPLIT and LOSS in the right finger column. Find LOSS 16 mm below the centre of SPLIT. Try Play for two independent hands. Set BASE at the top. Move SPLIT with the right hand, keeping the other hand on LOSS, 1 mm below the centre of SPLIT. The low rail takes the leads outside both arcs. Keep for a single-finger tremor with a pitch reference.

## Try to reject the choice

With all leads hanging, sweep SPLIT to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. At 438/442 Hz the absolute analytic sum must return in 250 ms and cancel at 125 ms. Reject >1 ms period error or centre movement above 0.2 Hz.

[Image assessment](../review.md#p171-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Count beats against the remaining tail or close it by hand. Start at BASE, then pinch between SPLIT and LOSS in the right finger column. Find LOSS 16 mm below the centre of SPLIT.

Try SPLIT with BASE, SPLIT with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sSPLIT · 0.269055 / 0.1.

Patch top to bottom at left. HIT → IN → VOCT → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set BASE at the top. Move SPLIT with the right hand, keeping the other hand on LOSS, 1 mm below the centre of SPLIT. The low rail takes the leads outside both arcs.

Try SPLIT with BASE, SPLIT with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sSPLIT · 2.5 / 0.1.

Patch left to right below the hands. HIT → IN → VOCT → OUT. Drop leads vertically. Vertical leads cover 29.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P171-Core.md) · [All 180 fitted instances](../../C35/P171-Core.csv) · [BOM](../../C35/P171-Core-bom.md)

Parsed circuit digest `081879f2e296628a2a267b1d5a23a3e42279215ae4c6aed33fab2918d08e818a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 18.567, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 5.45, 79.0 | 31.933, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sSPLIT | partsSPLIT | SPLIT | Separate partners by 0…12 Hz | 21.27, 59 | 44.5, 51 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 75 | 27.5, 52 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sSPLIT · 8.32 / 0.1 | oOUT / sSPLIT · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPLIT SPLIT / iVOCT VOCT · 5.726 / 0.05 | oOUT OUT / iVOCT VOCT · 6.9746 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kLOSS / sSPLIT · 5.419055 / 0.1 | kLOSS / sSPLIT · 7.65 / 0.1 |
| plug | iIN / sSPLIT · 7.47 / 0.1 | iIN / iVOCT · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sSPLIT · 0.269055 / 0.1 | kLOSS / sSPLIT · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sSPLIT / kBASE · 47.814993 / 0 | sSPLIT / kBASE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -9.592946 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -7.947635 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -6.328907 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -4.707337 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sSPLIT · -3.032149 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sSPLIT · -1.362474 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
