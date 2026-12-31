# P192-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the upper voices vanish gracefully while the floor holds? Set ROOT 880 Hz, PRIME zero and LOSS 1 s. Pulse TRIG or feed IN and listen at OUT. Set PRIME to one, select FOLD and set BASS zero before a new trigger. For each mode approaching the ceiling, use half the normal phase increment after a fresh strike. Latch octave selection at strike above 13 kHz. Suppress the original if folded.

Choose Compact at 9 HP to save 1 HP. Check the top transition with the bass reference in reach. Start at ROOT, then pinch between PRIME and BASS in the left finger column. Find BASS 24 mm below the centre of PRIME. Try Play for two independent hands. Set ROOT at the top. Move PRIME with the left hand, keeping the other hand on BASS, 11 mm below the centre of PRIME. The low rail takes the leads outside both arcs. Reserve for retaining high events as lower notes.

## Try to reject the choice

With all leads hanging, sweep PRIME to both ends while operating BASS. Reject a snag, hidden legend or unintended change. At maximum require a 7480 Hz return and no 880 Hz fundamental. Reject a duplicate high voice or retuning of a sustained folded note.

[Image assessment](../review.md#p192-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Check the top transition with the bass reference in reach. Start at ROOT, then pinch between PRIME and BASS in the left finger column. Find BASS 24 mm below the centre of PRIME.

Try PRIME with ROOT, PRIME with BASS. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sPRIME · 0.504166 / 0.1.

Patch top to bottom at right. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 20.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move PRIME with the left hand, keeping the other hand on BASS, 11 mm below the centre of PRIME. The low rail takes the leads outside both arcs.

Try PRIME with ROOT, PRIME with BASS. Release the grip to read the marks. Closest simultaneous clearance in mm is kBASS / sPRIME · 2.5 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 18.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P192-B.md) · [All 178 fitted instances](../../C39/P192-B.csv) · [BOM](../../C39/P192-B-bom.md)

Parsed circuit digest `19aad2e56977c95cfb714cd59793fed1683b7023811addd17bff2af25300e564`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 39.87, 64.0 | 25.25, 108 |
| kROOT | partkROOT | ROOT | Tune base 110…1100 Hz | 9.3, 19 | 41.0, 20 |
| sPRIME | partsPRIME | PRIME | Interpolate harmonic to prime ratios 0…1 | 24.05, 37 | 6.0, 64 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 82 | 41.0, 45 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| tFOLD | swFOLD.panel | FOLD · PASS · FOLD | Select fade or octave return | 9.3, 103 | 23.0, 34 |
| kBASS | partkBASS | BASS | Scale lowest mode 0…1 | 9.3, 61 | 23.0, 75 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 45.0 / 13.68 | — |
| drape | iIN / sPRIME · 8.32 / 0.1 | iIN / sPRIME · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFOLD PASS / tFOLD FOLD · 0.6559 / 0.05 | tFOLD PASS / tFOLD FOLD · 0.6559 / 0.05 |
| legend | tFOLD PASS / tFOLD · 0.1362 / 0.05 | tFOLD PASS / tFOLD · 0.1362 / 0.05 |
| motion | kROOT / sPRIME · 5.654166 / 0.1 | kBASS / sPRIME · 7.65 / 0.1 |
| plug | iIN / sPRIME · 7.707238 / 0.1 | iIN / iTRIG · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROOT / sPRIME · 0.504166 / 0.1 | kBASS / sPRIME · 2.5 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sPRIME / kBASS · 63.069999 / 0 | sPRIME / kROOT · 36.184577 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sPRIME · -8.92513 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sPRIME · -7.433637 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sPRIME · -5.911242 / 0.1 | reach · kBASS / sPRIME · -6.0842 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sPRIME · -4.356221 / 0.1 | reach · kBASS / sPRIME · -4.401 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sPRIME · -2.730904 / 0.1 | reach · kBASS / sPRIME · -2.6639 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sPRIME · -1.09871 / 0.1 | adjacent · kLOSS / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLOSS / neighbour · -0.4745 / 0.05 |
