# P175-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single rim split into long and short petals? Set NOTE 220 Hz, RING 2 s and CUT zero. Pulse TRIG twice 100 ms apart into OUT. Set CUT .5 and patch +5 V to CUTCV. Listen to ODD separately. Clip depth after modulation. Feed petals 1 and 3 to the second DAC before the overall mix.

Choose Compact at 9 HP to save 2 HP. Compare the two petal lifetimes at fixed pitch. Start at NOTE, then pinch between CUT and RING in the right finger column. Find RING 6 mm above the centre of CUT. Try Play for two independent hands. Set NOTE at the top. Move CUT with the right hand, keeping the other hand on RING, 14 mm below the centre of CUT. The low rail takes the leads outside both arcs. Prefer to split sustained and mixed decays between channels.

## Try to reject the choice

With all leads hanging, sweep CUT to both ends while operating RING. Reject a snag, hidden legend or unintended change. Reject a missing 206.8 or 224.4 Hz line or either even petal above −50 dBc on ODD.

[Image assessment](../review.md#p175-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Compare the two petal lifetimes at fixed pitch. Start at NOTE, then pinch between CUT and RING in the right finger column. Find RING 6 mm above the centre of CUT.

Try CUT with NOTE, CUT with RING. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sCUT · 0.25 / 0.1.

Patch top to bottom at left. IN → TRIG → CUTCV → OUT → ODD. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set NOTE at the top. Move CUT with the right hand, keeping the other hand on RING, 14 mm below the centre of CUT. The low rail takes the leads outside both arcs.

Try CUT with NOTE, CUT with RING. Release the grip to read the marks. Closest simultaneous clearance in mm is iCUTCV / iTRIG · 1.27 / 0.1.

Patch left to right below the hands. IN → TRIG → CUTCV → OUT → ODD. Drop leads vertically. Vertical leads cover 45.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P175-A.md) · [All 189 fitted instances](../../C35/P175-A.csv) · [BOM](../../C35/P175-A-bom.md)

Parsed circuit digest `3bbdee095535d9a02df37586c21f83d8b0074b8b2df085e3fe15452172746cd0`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sCUT | partsCUT | CUT | Deepen cuts from 0…1 | 21.27, 81 | 49.48, 38 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75 | 32.48, 52 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iCUTCV | tipCUTCV | CUTCV | Offset depth ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oODD | partoODD | ODD | Average petals one and three | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCUTCV / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCUTCV / iTRIG · 22.5 / 13.68 | — |
| drape | iCUTCV / sCUT · 8.32 / 0.1 | iCUTCV / kRING · 45.200246 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCUT CUT / oODD ODD · 4.6032 / 0.05 | iTRIG TRIG / iCUTCV CUTCV · 3.7138 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iCUTCV CUTCV / iCUTCV · 0.6044 / 0.05 |
| motion | kRING / sCUT · 5.4 / 0.1 | kRING / sCUT · 7.65 / 0.1 |
| plug | oOUT / sCUT · 7.47 / 0.1 | iCUTCV / iTRIG · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRING / sCUT · 0.25 / 0.1 | iCUTCV / iTRIG · 1.27 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCUT / kNOTE · 26.354434 / 0 | sCUT / kNOTE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -9.6506 / 0.1 | column · iCUTCV / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -7.9907 / 0.1 | column · iCUTCV / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -6.3634 / 0.1 | column · iCUTCV / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -4.7361 / 0.1 | column · iCUTCV / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRING / sCUT · -3.0567 / 0.1 | column · iCUTCV / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -1.3839 / 0.1 | column · iCUTCV / iTRIG · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCUTCV / iTRIG · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.3527 / 0.05 |
