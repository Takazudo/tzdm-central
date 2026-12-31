# P183-Core · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a wound string grow brighter without moving its root? Set ROOT 110 Hz, VOCT zero, TIME 2 s and WIND zero. Trigger PLUCK and check OUT. Move WIND to .004 during decay. The fourth rises while the root holds.

Choose Compact at 9 HP to save 1 HP. Check the stretched upper partial before the tail dies. Start at ROOT, then pinch between WIND and TIME in the right finger column. Find TIME 38 mm below the centre of WIND. Try Play for two independent hands. Set ROOT at the top. Move WIND with the right hand, keeping the other hand on TIME, 12 mm above the centre of WIND. The low rail takes the leads outside both arcs. Keep for changes in perceived stiffness without bass drift.

## Try to reject the choice

With all leads hanging, sweep WIND to both ends while operating TIME. Reject a snag, hidden legend or unintended change. Reject root shift above .1 Hz or a fourth outside 452.96±.2 Hz at 110 Hz.

[Image assessment](../review.md#p183-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Check the stretched upper partial before the tail dies. Start at ROOT, then pinch between WIND and TIME in the right finger column. Find TIME 38 mm below the centre of WIND.

Try WIND with ROOT, WIND with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sWIND · 0.504166 / 0.1.

Patch top to bottom at left. IN → PLUCK → VOCT → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move WIND with the right hand, keeping the other hand on TIME, 12 mm above the centre of WIND. The low rail takes the leads outside both arcs.

Try WIND with ROOT, WIND with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / sWIND · 2.5 / 0.1.

Patch left to right below the hands. IN → PLUCK → VOCT → OUT. Drop leads vertically. Vertical leads cover 27.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P183-Core.md) · [All 180 fitted instances](../../C37/P183-Core.csv) · [BOM](../../C37/P183-Core-bom.md)

Parsed circuit digest `01f8aef1a345559c1d33960c5a80aa9d76209aaab168b95efd678d8062baecce`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPLUCK | tipPLUCK | PLUCK | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 5.45, 79.0 | 31.933, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sWIND | partsWIND | WIND | Raise stiffness B from 0…0.004 | 21.27, 37 | 44.5, 64 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75 | 27.5, 52 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kROOT / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPLUCK · 30.0 / 13.68 | — |
| drape | iIN / sWIND · 8.32 / 0.1 | oOUT / sWIND · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIND WIND / iVOCT VOCT · 12.6332 / 0.05 | iVOCT VOCT / iPLUCK PLUCK · 5.2372 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kROOT / sWIND · 5.654166 / 0.1 | kTIME / sWIND · 7.65 / 0.1 |
| plug | iPLUCK / sWIND · 7.47 / 0.1 | iPLUCK / iVOCT · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROOT / sWIND · 0.504166 / 0.1 | kTIME / sWIND · 2.5 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIND / kTIME · 49.74491 / 0 | sWIND / kROOT · 36.184577 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIND · -8.92513 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIND · -7.433637 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIND · -5.911242 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIND · -4.356221 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sWIND · -2.730904 / 0.1 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIND · -1.09871 / 0.1 | adjacent · kROOT / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kROOT / neighbour · -0.4745 / 0.05 |
