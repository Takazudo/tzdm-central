# P192-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the upper voices vanish gracefully while the floor holds? Set ROOT 880 Hz, PRIME zero and LOSS 1 s. Pulse TRIG or feed IN and listen at OUT. Set PRIME .5 then feed MORPH +5 V. Compare HIGH and OUT. Clip blend and isolate the last four components with the same guard and divisor.

Choose Compact at 9 HP to save 2 HP. Check the top transition with the bass reference in reach. Start at ROOT, then pinch between PRIME and LOSS in the right finger column. Find LOSS 16 mm below the centre of PRIME. Try Play for two independent hands. Set ROOT at the top. Move PRIME with the right hand, keeping the other hand on LOSS, 1 mm below the centre of PRIME. The low rail takes the leads outside both arcs. Keep for isolating the most mobile part of the chord.

## Try to reject the choice

With all leads hanging, sweep PRIME to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. At maximum require 6160,9680,11440 Hz on HIGH, no low root and no top.

[Image assessment](../review.md#p192-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Check the top transition with the bass reference in reach. Start at ROOT, then pinch between PRIME and LOSS in the right finger column. Find LOSS 16 mm below the centre of PRIME.

Try PRIME with ROOT, PRIME with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sPRIME · 0.269055 / 0.1.

Patch top to bottom at left. IN → TRIG → MORPH → OUT → HIGH. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move PRIME with the right hand, keeping the other hand on LOSS, 1 mm below the centre of PRIME. The low rail takes the leads outside both arcs.

Try PRIME with ROOT, PRIME with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iTRIG · 1.27 / 0.1.

Patch left to right below the hands. IN → TRIG → MORPH → OUT → HIGH. Drop leads vertically. Vertical leads cover 43.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P192-A.md) · [All 189 fitted instances](../../C39/P192-A.csv) · [BOM](../../C39/P192-A-bom.md)

Parsed circuit digest `9bb7ba763e75b2a3d78d48dfff50aa411411ff99500c93aaade2cf3fb64b7cd8`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune base 110…1100 Hz | 36.02, 19 | 9.5, 20 |
| sPRIME | partsPRIME | PRIME | Interpolate harmonic to prime ratios 0…1 | 21.27, 59 | 49.48, 51 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 75 | 32.48, 52 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iMORPH | tipMORPH | MORPH | Offset blend by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oHIGH | partoHIGH | HIGH | Upper four modes | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOSS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 22.5 / 13.68 | — |
| drape | iIN / sPRIME · 8.32 / 0.1 | oHIGH / sPRIME · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPRIME PRIME / oOUT OUT · 3.2844 / 0.05 | iTRIG TRIG / iMORPH MORPH · 3.271 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLOSS / sPRIME · 5.419055 / 0.1 | kLOSS / sPRIME · 7.65 / 0.1 |
| plug | iMORPH / sPRIME · 7.47 / 0.1 | iIN / iTRIG · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sPRIME · 0.269055 / 0.1 | iIN / iTRIG · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPRIME / kROOT · 47.814993 / 0 | sPRIME / kROOT · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -9.592946 / 0.1 | column · iIN / iMORPH · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -7.947635 / 0.1 | column · iIN / iMORPH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -6.328907 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -4.707337 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sPRIME · -3.032149 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -1.362474 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iTRIG · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
