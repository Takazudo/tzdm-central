# P182-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can pressure turn a quiet string into a buzzing one? Set BASE 220 Hz, FRET 1.5, PRESS .5, NOTE zero and TAIL 1 s. Drive IN with calibrated bursts and follow OUT. Feed HAND +3 V at the quieter peak. Listen at BUZZ. Reduce the gap to .2. Subtract pre-contact from post-contact upper displacement before decay.

Choose Compact at 9 HP to save 2 HP. Find the fret contact boundary and withdraw from it. Start at BASE, then pinch between PRESS and FRET in the right finger column. Find FRET 22 mm below the centre of PRESS. Try Play for two independent hands. Set BASE at the top. Move PRESS with the right hand, keeping the other hand on FRET, 2 mm above the centre of PRESS. The low rail takes the leads outside both arcs. Prefer as a contact detector for external playing.

## Try to reject the choice

With all leads hanging, sweep PRESS to both ends while operating FRET. Reject a snag, hidden legend or unintended change. Reject a silent contact monitor at .4 or any monitor feed at zero pressure and .4 peak.

[Image assessment](../review.md#p182-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Find the fret contact boundary and withdraw from it. Start at BASE, then pinch between PRESS and FRET in the right finger column. Find FRET 22 mm below the centre of PRESS.

Try PRESS with BASE, PRESS with FRET. Release the grip to read the marks. Closest simultaneous clearance in mm is kFRET / sPRESS · 1.721128 / 0.1.

Patch top to bottom at left. IN → NOTE → HAND → OUT → BUZZ. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move PRESS with the right hand, keeping the other hand on FRET, 2 mm above the centre of PRESS. The low rail takes the leads outside both arcs.

Try PRESS with BASE, PRESS with FRET. Release the grip to read the marks. Closest simultaneous clearance in mm is iHAND / iNOTE · 1.27 / 0.1.

Patch left to right below the hands. IN → NOTE → HAND → OUT → BUZZ. Drop leads vertically. Vertical leads cover 44.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P182-A.md) · [All 193 fitted instances](../../C37/P182-A.csv) · [BOM](../../C37/P182-A-bom.md)

Parsed circuit digest `2017baec04f5d3eb202c15540c76d575be4637883cade87d75de8b591ffa3b9e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sPRESS | partsPRESS | PRESS | Reduce clearance from 1 to 0 | 21.27, 81 | 49.48, 38 |
| kFRET | partkFRET | FRET | Increase stopped ratio 1.1…2 | 36.02, 103 | 32.48, 36 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 41 | 9.5, 53 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iHAND | tipHAND | HAND | Offset pressure by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oBUZZ | partoBUZZ | BUZZ | Contact transient alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHAND / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHAND / iNOTE · 22.5 / 13.68 | — |
| drape | iHAND / sPRESS · 8.32 / 0.1 | iIN / kTAIL · 44.167835 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPRESS PRESS / oBUZZ BUZZ · 1.7176 / 0.05 | iNOTE NOTE / iHAND HAND · 3.8888 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iHAND HAND / iHAND · 0.626 / 0.05 |
| motion | kFRET / sPRESS · 6.871128 / 0.1 | kFRET / sPRESS · 7.65 / 0.1 |
| plug | oOUT / sPRESS · 7.47 / 0.1 | iHAND / iNOTE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFRET / sPRESS · 1.721128 / 0.1 | iHAND / iNOTE · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPRESS / kBASE · 26.354434 / 0 | sPRESS / kBASE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -6.188611 / 0.1 | column · iHAND / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -5.122714 / 0.1 | column · iHAND / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -3.92802 / 0.1 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -2.8438 / 0.05 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kBASE / neighbour · -1.7849 / 0.05 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBASE / neighbour · -0.7301 / 0.05 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHAND / iNOTE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
