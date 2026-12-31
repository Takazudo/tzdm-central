# P182-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can pressure turn a quiet string into a buzzing one? Set BASE 220 Hz, FRET 1.5, PRESS .5, NOTE zero and TAIL 1 s. Drive IN with calibrated bursts and follow OUT. Compare normalized peaks .4 and .8. Only the louder pass touches the fret.

Choose Compact at 6 HP to save 3 HP. Find the fret contact boundary and withdraw from it. Start at BASE, then pinch between PRESS and FRET in the left finger column. Find FRET 13 mm below the centre of PRESS. Try Play for two independent hands. Set BASE at the top. Move PRESS with the left hand, keeping the other hand on FRET, 12 mm above the centre of PRESS. The low rail takes the leads outside both arcs. Keep for a discontinuous dynamic threshold.

## Try to reject the choice

With all leads hanging, sweep PRESS to both ends while operating FRET. Reject a snag, hidden legend or unintended change. Reject any contact below .5 or a missed first positive .8 crest. With excitation removed require nonincreasing norm.

[Image assessment](../review.md#p182-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Find the fret contact boundary and withdraw from it. Start at BASE, then pinch between PRESS and FRET in the left finger column. Find FRET 13 mm below the centre of PRESS.

Try PRESS with BASE, PRESS with FRET. Release the grip to read the marks. Closest simultaneous clearance in mm is kFRET / sPRESS · 0.4 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 51.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move PRESS with the left hand, keeping the other hand on FRET, 12 mm above the centre of PRESS. The low rail takes the leads outside both arcs.

Try PRESS with BASE, PRESS with FRET. Release the grip to read the marks. Closest simultaneous clearance in mm is kFRET / sPRESS · 2.5 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 30.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P182-Core.md) · [All 172 fitted instances](../../C37/P182-Core.csv) · [BOM](../../C37/P182-Core-bom.md)

Parsed circuit digest `bb8d24e48f194ac605914f9835c208acd184e43a238335e99974e3e20e8874db`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sPRESS | partsPRESS | PRESS | Reduce clearance from 1 to 0 | 24.0, 36 | 6.0, 64 |
| kFRET | partkFRET | FRET | Increase stopped ratio 1.1…2 | 9.1, 49 | 23.0, 52 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 81 | 35.82, 82 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iNOTE · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kTAIL · 12.328309 / 0.1 | kTAIL / oOUT · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iNOTE NOTE · 3.6008 / 0.05 | kTAIL TAIL / iNOTE NOTE · 9.786 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kFRET / sPRESS · 5.55 / 0.1 | kFRET / sPRESS · 7.65 / 0.1 |
| plug | iIN / iNOTE · 0.584895 / 0.1 | iIN / iNOTE · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFRET / sPRESS · 0.4 / 0.1 | kFRET / sPRESS · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 7.539095 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sPRESS / kBASE · 69.47434 / 0 | sPRESS / kBASE · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iNOTE · 4.0 / 13.68 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iNOTE · 4.0 / 13.68 | column · iIN / iNOTE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iNOTE · 4.0 / 13.68 | reach · kFRET / sPRESS · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kFRET / sPRESS · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
