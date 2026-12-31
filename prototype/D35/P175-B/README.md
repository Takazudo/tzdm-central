# P175-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a single rim split into long and short petals? Set NOTE 220 Hz, RING 2 s and CUT zero. Pulse TRIG twice 100 ms apart into OUT. Set ANGLE 90° and hold MUTE over TRIG. Use nonnegative cosine weights (1+cos(θ−sector))/2 before injection. MUTE zeros even sectors first and vetoes their feed.

Choose Compact at 9 HP to save 1 HP. Compare the two petal lifetimes at fixed pitch. Start at NOTE, then pinch between CUT and ANGLE in the right finger column. Find ANGLE 18 mm above the centre of CUT. Try Play for two independent hands. Set NOTE at the top. Move CUT with the right hand, keeping the other hand on ANGLE, 15 mm above the centre of CUT. The low rail takes the leads outside both arcs. Reserve for a directional single-petal attack.

## Try to reject the choice

With all leads hanging, sweep CUT to both ends while operating ANGLE. Reject a snag, hidden legend or unintended change. Expect weights .5,0,.5,0 under mute. At zero degrees only petal 1 may respond.

[Image assessment](../review.md#p175-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Compare the two petal lifetimes at fixed pitch. Start at NOTE, then pinch between CUT and ANGLE in the right finger column. Find ANGLE 18 mm above the centre of CUT.

Try CUT with NOTE, CUT with ANGLE. Release the grip to read the marks. Closest simultaneous clearance in mm is kANGLE / sCUT · 0.504166 / 0.1.

Patch top to bottom at left. IN → TRIG → MUTE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set NOTE at the top. Move CUT with the right hand, keeping the other hand on ANGLE, 15 mm above the centre of CUT. The low rail takes the leads outside both arcs.

Try CUT with NOTE, CUT with ANGLE. Release the grip to read the marks. Closest simultaneous clearance in mm is kANGLE / sCUT · 2.5 / 0.1.

Patch left to right below the hands. IN → TRIG → MUTE → OUT. Drop leads vertically. Vertical leads cover 38.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P175-B.md) · [All 181 fitted instances](../../C35/P175-B.csv) · [BOM](../../C35/P175-B-bom.md)

Parsed circuit digest `4fce69da5a0d714469438836ca8057d1fc908414ced080a5ce4ff78a1137f4d9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTRIG | tipTRIG | TRIG | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sCUT | partsCUT | CUT | Deepen cuts from 0…1 | 21.27, 59 | 44.5, 51 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 53 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kANGLE | partkANGLE | ANGLE | Rotate hammer from 0…90 degrees | 36.02, 41 | 27.5, 36 |
| iMUTE | tipMUTE | MUTE | Stop the even pair | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kANGLE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTRIG · 30.0 / 13.68 | — |
| drape | iIN / sCUT · 8.32 / 0.1 | oOUT / sCUT · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCUT CUT / iMUTE MUTE · 5.762 / 0.05 | iTRIG TRIG / iMUTE MUTE · 6.7014 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kANGLE / sCUT · 5.654166 / 0.1 | kANGLE / sCUT · 7.65 / 0.1 |
| plug | iTRIG / sCUT · 7.47 / 0.1 | iMUTE / iTRIG · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kANGLE / sCUT · 0.504166 / 0.1 | kANGLE / sCUT · 2.5 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCUT / kNOTE · 47.814993 / 0 | sCUT / kNOTE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kANGLE / sCUT · -8.92513 / 0.1 | column · iIN / iMUTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kANGLE / sCUT · -7.433637 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kANGLE / sCUT · -5.911242 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kANGLE / sCUT · -4.356221 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kANGLE / sCUT · -2.730904 / 0.1 | column · iIN / iTRIG · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kANGLE / sCUT · -1.09871 / 0.1 | adjacent · kNOTE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kNOTE / neighbour · -0.4745 / 0.05 |
