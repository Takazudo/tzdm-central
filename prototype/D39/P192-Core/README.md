# P192-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the upper voices vanish gracefully while the floor holds? Set ROOT 880 Hz, PRIME zero and LOSS 1 s. Pulse TRIG or feed IN and listen at OUT. Sweep PRIME slowly to one. At 880 Hz the top reaches 14960 Hz and disappears.

Choose Compact at 6 HP to save 3 HP. Check the top transition with the bass reference in reach. Start at ROOT, then pinch between PRIME and LOSS in the left finger column. Find LOSS 10 mm below the centre of PRIME. Try Play for two independent hands. Set ROOT at the top. Move PRIME with the left hand, keeping the other hand on LOSS, 1 mm below the centre of PRIME. The low rail takes the leads outside both arcs. Keep for changing harmony under a strict ceiling.

## Try to reject the choice

With all leads hanging, sweep PRIME to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. Require weights 1,.5,0 at 12,13,14 kHz. Reject any undamped 14960 Hz component.

[Image assessment](../review.md#p192-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Check the top transition with the bass reference in reach. Start at ROOT, then pinch between PRIME and LOSS in the left finger column. Find LOSS 10 mm below the centre of PRIME.

Try PRIME with ROOT, PRIME with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sPRIME · 0.4 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 52.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set ROOT at the top. Move PRIME with the left hand, keeping the other hand on LOSS, 1 mm below the centre of PRIME. The low rail takes the leads outside both arcs.

Try PRIME with ROOT, PRIME with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sPRIME · 2.5 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 31.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P192-Core.md) · [All 170 fitted instances](../../C39/P192-Core.csv) · [BOM](../../C39/P192-Core-bom.md)

Parsed circuit digest `f5434f5830d27344a71d76a5936160c7b3e3632c4bd1ef3385f0288fd7abecdf`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune base 110…1100 Hz | 9.1, 19 | 35.82, 20 |
| sPRIME | partsPRIME | PRIME | Interpolate harmonic to prime ratios 0…1 | 24.0, 51 | 6.0, 51 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.1, 61 | 23.0, 52 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOSS / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iTRIG · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | oOUT / sPRIME · 30.258476 / 0.1 | iIN / sPRIME · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iTRIG TRIG · 4.063 / 0.05 | sPRIME PRIME / kLOSS LOSS · 10.2832 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLOSS / sPRIME · 5.55 / 0.1 | kLOSS / sPRIME · 7.65 / 0.1 |
| plug | iIN / iTRIG · 0.584895 / 0.1 | iIN / iTRIG · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sPRIME · 0.4 / 0.1 | kLOSS / sPRIME · 2.5 / 0.1 |
| screw | kROOT / M3-1 · 7.539095 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sPRIME / kROOT · 55.456358 / 0 | sPRIME / kROOT · 49.970055 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | reach · kLOSS / sPRIME · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kLOSS / sPRIME · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kROOT / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.5523 / 0.05 |
