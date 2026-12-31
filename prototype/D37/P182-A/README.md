# P182-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can pressure turn a quiet string into a buzzing one? Set BASE 220 Hz, FRET 1.5, PRESS .5, NOTE zero and TAIL 1 s. Drive IN with calibrated bursts and follow OUT. Feed HAND +3 V at the quieter peak. Listen at BUZZ. Reduce the gap to .2. Subtract pre-contact from post-contact upper displacement before decay.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold PRESS with the thumb and roll BASE or TAIL along the right column. Try Play for two independent hands. Put the right hand on PRESS. Reach across to BASE above the fan of leads. Set TAIL separately before returning to the stroke. Prefer as a contact detector for external playing.

## Try to reject the choice

With all leads hanging, sweep PRESS to both ends while operating TAIL. Reject a snag, hidden legend or unintended change. Reject a silent contact monitor at .4 or any monitor feed at zero pressure and .4 peak.

[Image assessment](../review.md#p182-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold PRESS with the thumb and roll BASE or TAIL along the right column.

Try PRESS with BASE, PRESS with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kFRET / sPRESS · 0.25 / 0.1.

Patch top to bottom at left. IN → NOTE → HAND → OUT → BUZZ. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on PRESS. Reach across to BASE above the fan of leads. Set TAIL separately before returning to the stroke.

Try PRESS with BASE, PRESS with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is iHAND / iNOTE · 1.27 / 0.1.

Patch left to right below the hands. IN → NOTE → HAND → OUT → BUZZ. Drop leads vertically. Vertical leads cover 44.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P182-A.md) · [All 193 fitted instances](../../C37/P182-A.csv) · [BOM](../../C37/P182-A-bom.md)

Parsed circuit digest `a0c1d6e7350f44b303186ef6d943de290c55c3c7c876b6e6b130835ad045bc45`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sPRESS | partsPRESS | PRESS | Reduce clearance from 1 to 0 | 21.27, 57 | 49.48, 53 |
| kFRET | partkFRET | FRET | Increase stopped ratio 1.1…2 | 36.02, 61.0 | 32.48, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103.0 | 9.5, 50 |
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
| drape | iHAND / sPRESS · 8.32 / 0.1 | iHAND / kFRET · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPRESS PRESS / oOUT OUT · 3.2376 / 0.05 | iNOTE NOTE / iHAND HAND · 3.8888 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iHAND HAND / iHAND · 0.626 / 0.05 |
| motion | kFRET / sPRESS · 5.4 / 0.1 | kFRET / sPRESS · 8.5961 / 0.1 |
| plug | iHAND / sPRESS · 7.47 / 0.1 | iHAND / iNOTE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFRET / sPRESS · 0.25 / 0.1 | iHAND / iNOTE · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPRESS / kTAIL · 41.999008 / 0 | sPRESS / kBASE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -9.6506 / 0.1 | column · iHAND / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -7.9907 / 0.1 | column · iHAND / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -6.3634 / 0.1 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -4.7361 / 0.1 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFRET / sPRESS · -3.0567 / 0.1 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kFRET / sPRESS · -1.3839 / 0.1 | column · iHAND / iNOTE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHAND / iNOTE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
