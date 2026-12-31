# P178-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can air pass between differently tuned jars? Set BASE 220 Hz, DEC 2 s and DIFF 10 Hz. Send TAP to the near jar and monitor OUT. Take FAR and add +5 V LINKV to a 15 Hz setting. Modulate off-diagonal coupling before diagonalization. Read rear pressure independently.

Choose Compact at 9 HP to save 2 HP. Cross unison while watching the remote cavity. Start at BASE, then pinch between LINK and DIFF in the right finger column. Find DIFF 18 mm above the centre of LINK. Try Play for two independent hands. Set BASE at the top. Move LINK with the right hand, keeping the other hand on DIFF, 15 mm above the centre of LINK. The low rail takes the leads outside both arcs. Prefer to expose both sides of the neck.

## Try to reject the choice

With all leads hanging, sweep LINK to both ends while operating DIFF. Reject a snag, hidden legend or unintended change. At unison require first complete near-to-far exchange at 1/120 s. Reject an instantaneous copy of TAP.

[Image assessment](../review.md#p178-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Cross unison while watching the remote cavity. Start at BASE, then pinch between LINK and DIFF in the right finger column. Find DIFF 18 mm above the centre of LINK.

Try LINK with BASE, LINK with DIFF. Release the grip to read the marks. Closest simultaneous clearance in mm is kDIFF / sLINK · 0.504166 / 0.1.

Patch top to bottom at left. IN → TAP → LINKV → OUT → FAR. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move LINK with the right hand, keeping the other hand on DIFF, 15 mm above the centre of LINK. The low rail takes the leads outside both arcs.

Try LINK with BASE, LINK with DIFF. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iTAP · 1.27 / 0.1.

Patch left to right below the hands. IN → TAP → LINKV → OUT → FAR. Drop leads vertically. Vertical leads cover 47.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P178-A.md) · [All 194 fitted instances](../../C36/P178-A.csv) · [BOM](../../C36/P178-A-bom.md)

Parsed circuit digest `b675381d441640c6e9b05b2a65108a4806469beff664a7ed5372f686ca7c3edb`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iTAP | tipTAP | TAP | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sLINK | partsLINK | LINK | Set neck coupling 0…30 Hz | 21.27, 59 | 49.48, 51 |
| kDIFF | partkDIFF | DIFF | Offset far pitch by −50…50 Hz | 36.02, 41 | 32.48, 36 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 53 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iLINKV | tipLINKV | LINKV | Offset coupling ±15 Hz | 5.45, 64.0 | 27.74, 108 |
| oFAR | partoFAR | FAR | Far pressure alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iTAP · 22.5 / 13.68 | — |
| drape | iIN / sLINK · 8.32 / 0.1 | oFAR / sLINK · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLINK LINK / oOUT OUT · 4.296 / 0.05 | oOUT OUT / iLINKV LINKV · 4.4384 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iLINKV LINKV / iLINKV · 0.6044 / 0.05 |
| motion | kDIFF / sLINK · 5.654166 / 0.1 | kDIFF / sLINK · 7.65 / 0.1 |
| plug | iLINKV / sLINK · 7.47 / 0.1 | iIN / iTAP · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDIFF / sLINK · 0.504166 / 0.1 | iIN / iTAP · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sLINK / kBASE · 47.814993 / 0 | sLINK / kBASE · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -8.92513 / 0.1 | column · iIN / iLINKV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -7.433637 / 0.1 | column · iIN / iLINKV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -5.911242 / 0.1 | column · iIN / iTAP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -4.356221 / 0.1 | column · iIN / iTAP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDIFF / sLINK · -2.730904 / 0.1 | column · iIN / iTAP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDIFF / sLINK · -1.09871 / 0.1 | column · iIN / iTAP · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iTAP · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
