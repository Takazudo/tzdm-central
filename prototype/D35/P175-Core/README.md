# P175-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single rim split into long and short petals? Set NOTE 220 Hz, RING 2 s and CUT zero. Pulse TRIG twice 100 ms apart into OUT. Set CUT to one before the second strike. Four rotations preserve the first tail while even petals die sooner.

Choose Compact at 6 HP to save 3 HP. Compare the two petal lifetimes at fixed pitch. Start at NOTE, then pinch between CUT and RING in the left finger column. Find RING 9 mm below the centre of CUT. Try Play for two independent hands. Set NOTE at the top. Move CUT with the left hand, keeping the other hand on RING, 28 mm above the centre of CUT. The low rail takes the leads outside both arcs. Keep for a chord whose inner balance changes after impact.

## Try to reject the choice

With all leads hanging, sweep CUT to both ends while operating RING. Reject a snag, hidden legend or unintended change. Measure from the post-hit state. Over 250 ms require losses of 7.5 and 30 dB within .1 dB in their respective groups.

[Image assessment](../review.md#p175-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Compare the two petal lifetimes at fixed pitch. Start at NOTE, then pinch between CUT and RING in the left finger column. Find RING 9 mm below the centre of CUT.

Try CUT with NOTE, CUT with RING. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sCUT · 0.4 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 52.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set NOTE at the top. Move CUT with the left hand, keeping the other hand on RING, 28 mm above the centre of CUT. The low rail takes the leads outside both arcs.

Try CUT with NOTE, CUT with RING. Release the grip to read the marks. Closest simultaneous clearance in mm is kNOTE / kRING · 2.502497 / 0.1.

Patch left to right below the hands. IN → TRIG → OUT. Drop leads vertically. Vertical leads cover 32.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P175-Core.md) · [All 170 fitted instances](../../C35/P175-Core.csv) · [BOM](../../C35/P175-Core-bom.md)

Parsed circuit digest `35f73c938e72c9d46766fd744ba1cd5ce3d5c73c8f62440b387c704da93153ed`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sCUT | partsCUT | CUT | Deepen cuts from 0…1 | 24.0, 36 | 6.0, 64 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 45 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iTRIG · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | oOUT / sCUT · 45.256066 / 0.1 | iIN / sCUT · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iTRIG TRIG · 4.063 / 0.05 | oOUT OUT / iTRIG TRIG · 11.723 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRING / sCUT · 5.55 / 0.1 | kNOTE / kRING · 8.502497 / 0.1 |
| plug | iIN / iTRIG · 0.584895 / 0.1 | iIN / iTRIG · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRING / sCUT · 0.4 / 0.1 | kNOTE / kRING · 2.502497 / 0.1 |
| screw | kNOTE / M3-1 · 7.539095 / 0.05 | kNOTE / M3-1 · 5.0 / 0.05 |
| span | sCUT / kNOTE · 69.47434 / 0 | sCUT / kNOTE · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | column · iIN / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTRIG · 4.0 / 13.68 | adjacent · kNOTE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kNOTE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.5523 / 0.05 |
