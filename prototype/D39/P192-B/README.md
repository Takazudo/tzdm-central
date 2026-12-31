# P192-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the upper voices vanish gracefully while the floor holds? Set ROOT 880 Hz, PRIME zero and LOSS 1 s. Pulse TRIG or feed IN and listen at OUT. Select FOLD and set BASS zero before a new trigger. For each mode approaching the ceiling, use half the normal phase increment after a fresh strike. Latch octave selection at strike above 13 kHz. Suppress the original if folded.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold PRIME with the thumb and roll ROOT or BASS along the right column. Try Play for two independent hands. Put the right hand on PRIME. Reach across to ROOT above the fan of leads. Set BASS separately before returning to the stroke. Reserve for retaining high events as lower notes.

## Try to reject the choice

With all leads hanging, sweep PRIME to both ends while operating BASS. Reject a snag, hidden legend or unintended change. At maximum require a 7480 Hz return and no 880 Hz fundamental. Reject a duplicate high voice or retuning of a sustained folded note.

[Image assessment](../review.md#p192-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold PRIME with the thumb and roll ROOT or BASS along the right column.

Try PRIME with ROOT, PRIME with BASS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sPRIME · 0.25 / 0.1.

Patch top to bottom at left. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on PRIME. Reach across to ROOT above the fan of leads. Set BASS separately before returning to the stroke.

Try PRIME with ROOT, PRIME with BASS. Release the grip to read the marks. Closest simultaneous clearance in mm is kBASS / sPRIME · 2.90869 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 18.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P192-B.md) · [All 178 fitted instances](../../C39/P192-B.csv) · [BOM](../../C39/P192-B-bom.md)

Parsed circuit digest `84abf15f49980e6747e7d5af8ea5ca8c2cbb2fd933b84dd14466255e59b0e60f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 5.45, 64.0 | 25.25, 108 |
| kROOT | partkROOT | ROOT | Tune base 110…1100 Hz | 36.02, 19.0 | 9.5, 20 |
| sPRIME | partsPRIME | PRIME | Interpolate harmonic to prime ratios 0…1 | 21.27, 57 | 44.5, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 47.0 | 27.5, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tFOLD | swFOLD.panel | FOLD · PASS · FOLD | Select fade or octave return | 36.02, 75.0 | 9.5, 50 |
| kBASS | partkBASS | BASS | Scale lowest mode 0…1 | 36.02, 103.0 | 27.5, 34 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 45.0 / 13.68 | — |
| drape | iIN / sPRIME · 8.32 / 0.1 | iTRIG / kLOSS · 23.074367 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFOLD PASS / tFOLD FOLD · 0.6559 / 0.05 | tFOLD PASS / tFOLD FOLD · 0.6559 / 0.05 |
| legend | tFOLD PASS / tFOLD · 0.1362 / 0.05 | tFOLD PASS / tFOLD · 0.1362 / 0.05 |
| motion | kLOSS / sPRIME · 5.4 / 0.1 | kBASS / sPRIME · 8.05869 / 0.1 |
| plug | iTRIG / sPRIME · 7.47 / 0.1 | iIN / iTRIG · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sPRIME · 0.25 / 0.1 | kBASS / sPRIME · 2.90869 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPRIME / kBASS · 41.999008 / 0 | sPRIME / kROOT · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -9.6506 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -7.9907 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -6.3634 / 0.1 | reach · kBASS / sPRIME · -5.286521 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -4.7361 / 0.1 | reach · kBASS / sPRIME · -3.727243 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sPRIME · -3.0567 / 0.1 | adjacent · kROOT / neighbour · -2.3857 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sPRIME · -1.3839 / 0.1 | adjacent · kROOT / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kROOT / neighbour · -0.4745 / 0.05 |
