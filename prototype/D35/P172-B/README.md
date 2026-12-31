# P172-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single partial survive a heavy load? Set TUNE 220 Hz, TIME 2 s and LOAD halfway. Send TRIG to excite OUT. Raise WASH 100 ms into a strike. Monitor HIGH. Bypass only the extra losses without resetting state. Tap m=3 before summing.

Choose Compact at 9 HP to save 2 HP. Move the footprint without losing the plate reference. Start at TUNE, then pinch between LOAD and TIME in the left finger column. Find TIME 38 mm below the centre of LOAD. Try Play for two independent hands. Set TUNE at the top. Move LOAD with the left hand, keeping the other hand on TIME, 12 mm above the centre of LOAD. The low rail takes the leads outside both arcs. Reserve for patches that need to recover the remaining bright tail.

## Try to reject the choice

With all leads hanging, sweep LOAD to both ends while operating TIME. Reject a snag, hidden legend or unintended change. Over the next 100 ms HIGH must fall by 3±.1 dB and never jump up. Check absence of m=2.

[Image assessment](../review.md#p172-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Move the footprint without losing the plate reference. Start at TUNE, then pinch between LOAD and TIME in the left finger column. Find TIME 38 mm below the centre of LOAD.

Try LOAD with TUNE, LOAD with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is kTUNE / sLOAD · 0.504166 / 0.1.

Patch top to bottom at right. IN → TRIG → WASH → OUT → HIGH. Drop leads vertically. Vertical leads cover 20.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set TUNE at the top. Move LOAD with the left hand, keeping the other hand on TIME, 12 mm above the centre of LOAD. The low rail takes the leads outside both arcs.

Try LOAD with TUNE, LOAD with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iTRIG · 1.27 / 0.1.

Patch left to right below the hands. IN → TRIG → WASH → OUT → HIGH. Drop leads vertically. Vertical leads cover 39.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P172-B.md) · [All 185 fitted instances](../../C35/P172-B.csv) · [BOM](../../C35/P172-B-bom.md)

Parsed circuit digest `7d3034f2dd2a716b1fb7e1c99aeb8a4614ad26d7bf3ae54182d63831255662b8`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 39.87, 41.5 | 16.47, 108 |
| kTUNE | partkTUNE | TUNE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sLOAD | partsLOAD | LOAD | Slide weight over 0…1 plate width | 24.05, 37 | 6.0, 64 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 75 | 23.0, 52 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| oHIGH | partoHIGH | HIGH | Third mode alone | 39.87, 109.0 | 50.28, 108 |
| iWASH | tipWASH | WASH | Lift all grains while high | 39.87, 64.0 | 27.74, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kTIME / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 22.5 / 13.68 | — |
| drape | iIN / sLOAD · 8.32 / 0.1 | iIN / sLOAD · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOAD LOAD / iWASH WASH · 1.3576 / 0.05 | iWASH WASH / iTRIG TRIG · 3.9874 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iWASH WASH / iWASH · 0.6116 / 0.05 |
| motion | kTUNE / sLOAD · 5.654166 / 0.1 | kTIME / sLOAD · 7.65 / 0.1 |
| plug | iTRIG / sLOAD · 7.47 / 0.1 | iIN / iTRIG · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTUNE / sLOAD · 0.504166 / 0.1 | iIN / iTRIG · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kTUNE / M3-1 · 5.0 / 0.05 |
| span | sLOAD / kTIME · 49.74491 / 0 | sLOAD / kTUNE · 33.52299 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sLOAD · -8.92513 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sLOAD · -7.433637 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sLOAD · -5.911242 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sLOAD · -4.356221 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTUNE / sLOAD · -2.730904 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sLOAD · -1.09871 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iTRIG · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kTUNE / neighbour · -0.3527 / 0.05 |
