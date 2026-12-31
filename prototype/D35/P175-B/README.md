# P175-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single rim split into long and short petals? Set NOTE 220 Hz, RING 2 s and CUT zero. Pulse TRIG twice 100 ms apart into OUT. Set ANGLE 90° and hold MUTE over TRIG. Use nonnegative cosine weights (1+cos(θ−sector))/2 before injection. MUTE zeros even sectors first and vetoes their feed.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold CUT with the thumb and roll NOTE or ANGLE along the right column. Try Play for two independent hands. Put the right hand on CUT. Reach across to NOTE above the fan of leads. Set ANGLE separately before returning to the stroke. Reserve for a directional single-petal attack.

## Try to reject the choice

With all leads hanging, sweep CUT to both ends while operating ANGLE. Reject a snag, hidden legend or unintended change. Expect weights .5,0,.5,0 under mute. At zero degrees only petal 1 may respond.

[Image assessment](../review.md#p175-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold CUT with the thumb and roll NOTE or ANGLE along the right column.

Try CUT with NOTE, CUT with ANGLE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sCUT · 0.25 / 0.1.

Patch top to bottom at left. IN → TRIG → MUTE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on CUT. Reach across to NOTE above the fan of leads. Set ANGLE separately before returning to the stroke.

Try CUT with NOTE, CUT with ANGLE. Release the grip to read the marks. Closest simultaneous clearance in mm is iMUTE / iTRIG · 3.366 / 0.1.

Patch left to right below the hands. IN → TRIG → MUTE → OUT. Drop leads vertically. Vertical leads cover 38.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P175-B.md) · [All 181 fitted instances](../../C35/P175-B.csv) · [BOM](../../C35/P175-B-bom.md)

Parsed circuit digest `c6684e6c8471baf8c702043cba6c56f04a5c1b144802ddf8e89fe24377cc28f4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sCUT | partsCUT | CUT | Deepen cuts from 0…1 | 21.27, 57 | 44.5, 53 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 61.0 | 27.5, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kANGLE | partkANGLE | ANGLE | Rotate hammer from 0…90 degrees | 36.02, 103.0 | 9.5, 50 |
| iMUTE | tipMUTE | MUTE | Stop the even pair | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kANGLE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 30.0 / 13.68 | — |
| drape | iIN / sCUT · 8.32 / 0.1 | iMUTE / kRING · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCUT CUT / iMUTE MUTE · 3.762 / 0.05 | iTRIG TRIG / iMUTE MUTE · 6.7014 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRING / sCUT · 5.4 / 0.1 | kRING / sCUT · 8.5961 / 0.1 |
| plug | iTRIG / sCUT · 7.47 / 0.1 | iMUTE / iTRIG · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRING / sCUT · 0.25 / 0.1 | iMUTE / iTRIG · 3.366 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCUT / kANGLE · 41.999008 / 0 | sCUT / kNOTE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -9.6506 / 0.1 | column · iIN / iMUTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -7.9907 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -6.3634 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -4.7361 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRING / sCUT · -3.0567 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sCUT · -1.3839 / 0.1 | adjacent · kANGLE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kANGLE / neighbour · -0.4745 / 0.05 |
