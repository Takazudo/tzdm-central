# P178-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can air pass between differently tuned jars? Set BASE 220 Hz, DEC 2 s and DIFF 10 Hz. Send TAP to the near jar and monitor OUT. Sweep DIFF through zero first with LINK closed then at 30 Hz. Eigenfrequencies f+d/2±√((d/2)²+g²) separate.

Choose Compact at 6 HP to save 3 HP. Cross unison while watching the remote cavity. Start at BASE, then pinch between LINK and DIFF in the left finger column. Find DIFF 2 mm above the centre of LINK. Try Play for two independent hands. Set BASE at the top. Move LINK with the left hand, keeping the other hand on DIFF, 1 mm below the centre of LINK. The low rail takes the leads outside both arcs. Keep for a two-note crossing without a clock.

## Try to reject the choice

With all leads hanging, sweep LINK to both ends while operating DIFF. Reject a snag, hidden legend or unintended change. At unison require zero far response when closed and a 60 Hz split at full coupling. Reject growth with both drives removed.

[Image assessment](../review.md#p178-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Cross unison while watching the remote cavity. Start at BASE, then pinch between LINK and DIFF in the left finger column. Find DIFF 2 mm above the centre of LINK.

Try LINK with BASE, LINK with DIFF. Release the grip to read the marks. Closest simultaneous clearance in mm is kDIFF / sLINK · 0.4 / 0.1.

Patch left to right below the hands. IN → TAP → OUT. Drop leads vertically. Vertical leads cover 51.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move LINK with the left hand, keeping the other hand on DIFF, 1 mm below the centre of LINK. The low rail takes the leads outside both arcs.

Try LINK with BASE, LINK with DIFF. Release the grip to read the marks. Closest simultaneous clearance in mm is kDIFF / sLINK · 2.5 / 0.1.

Patch left to right below the hands. IN → TAP → OUT. Drop leads vertically. Vertical leads cover 32.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P178-Core.md) · [All 175 fitted instances](../../C36/P178-Core.csv) · [BOM](../../C36/P178-Core-bom.md)

Parsed circuit digest `c738f13def66aa5caf9e4c993d5b789e22149a1ce0e0028c2e853405f1b34a4f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iTAP | tipTAP | TAP | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sLINK | partsLINK | LINK | Set neck coupling 0…30 Hz | 24.0, 51 | 6.0, 51 |
| kDIFF | partkDIFF | DIFF | Offset far pitch by −50…50 Hz | 9.1, 49 | 23.0, 52 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 81 | 35.82, 82 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iTAP · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kDEC · 12.328309 / 0.1 | kDEC / oOUT · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iTAP TAP · 4.6808 / 0.05 | kDEC DEC / iTAP TAP · 9.726 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDIFF / sLINK · 5.55 / 0.1 | kDIFF / sLINK · 7.65 / 0.1 |
| plug | iIN / iTAP · 0.584895 / 0.1 | iIN / iTAP · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDIFF / sLINK · 0.4 / 0.1 | kDIFF / sLINK · 2.5 / 0.1 |
| screw | kBASE / M3-1 · 7.539095 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sLINK / kBASE · 55.456358 / 0 | sLINK / kBASE · 49.970055 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTAP · 4.0 / 13.68 | column · iIN / iTAP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTAP · 4.0 / 13.68 | column · iIN / iTAP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iTAP · 4.0 / 13.68 | reach · kDIFF / sLINK · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kDIFF / sLINK · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
