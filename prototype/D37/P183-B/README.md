# P183-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a wound string grow brighter without moving its root? Set ROOT 110 Hz, VOCT zero, TIME 2 s and WIND zero. Trigger PLUCK and check OUT. Set PICK halfway. Set DAMP to +5 V before the second strike. Replace fixed pick position by the selected fraction. Apply the damper before propagation, including freshly injected energy.

Choose Compact at 9 HP to save 2 HP. Check the stretched upper partial before the tail dies. Start at ROOT, then pinch between WIND and PICK in the right finger column. Find PICK 22 mm below the centre of WIND. Try Play for two independent hands. Set ROOT at the top. Move WIND with the right hand, keeping the other hand on PICK, 24 mm below the centre of WIND. The low rail takes the leads outside both arcs. Prefer for alternating palm and harmonic attacks.

## Try to reject the choice

With all leads hanging, sweep WIND to both ends while operating PICK. Reject a snag, hidden legend or unintended change. At midpoint require no new even energy and −60 dB over the next 100 ms on an isolated odd component.

[Image assessment](../review.md#p183-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Check the stretched upper partial before the tail dies. Start at ROOT, then pinch between WIND and PICK in the right finger column. Find PICK 22 mm below the centre of WIND.

Try WIND with ROOT, WIND with PICK. Release the grip to read the marks. Closest simultaneous clearance in mm is kPICK / sWIND · 1.721128 / 0.1.

Patch top to bottom at left. IN → PLUCK → VOCT → DAMP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move WIND with the right hand, keeping the other hand on PICK, 24 mm below the centre of WIND. The low rail takes the leads outside both arcs.

Try WIND with ROOT, WIND with PICK. Release the grip to read the marks. Closest simultaneous clearance in mm is iDAMP / iVOCT · 1.27 / 0.1.

Patch left to right below the hands. IN → PLUCK → VOCT → DAMP → OUT. Drop leads vertically. Vertical leads cover 40.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P183-B.md) · [All 197 fitted instances](../../C37/P183-B.csv) · [BOM](../../C37/P183-B-bom.md)

Parsed circuit digest `aa46505fe8ff4bc81cb943fd22a3070f577885692a6ec25963f2dfd331a7733b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19 | 5.2, 108 |
| iPLUCK | tipPLUCK | PLUCK | Excite the body on a rising edge | 5.45, 37 | 16.47, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 5.45, 55 | 27.74, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sWIND | partsWIND | WIND | Raise stiffness B from 0…0.004 | 21.27, 59 | 49.48, 51 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 45 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 50.28, 100 |
| iDAMP | tipDAMP | DAMP | Scan positive voltage above 2 V to shorten all T60 to 100 ms, restore below 1 V | 5.45, 73 | 39.01, 108 |
| kPICK | partkPICK | PICK | Move pick fraction 0.05…0.5 | 36.02, 81 | 32.48, 75 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kPICK / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iDAMP / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iDAMP / iVOCT · 18.0 / 13.68 | — |
| drape | iDAMP / sWIND · 8.32 / 0.1 | kPICK / oOUT · 19.689412 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIND WIND / kPICK PICK · 7.9832 / 0.05 | iVOCT VOCT / iPLUCK PLUCK · 3.1412 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kPICK / sWIND · 6.871128 / 0.1 | kPICK / sWIND · 9.769689 / 0.1 |
| plug | iDAMP / sWIND · 7.47 / 0.1 | iDAMP / iVOCT · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPICK / sWIND · 1.721128 / 0.1 | iDAMP / iVOCT · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIND / kROOT · 47.814993 / 0 | sWIND / kROOT · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.784347 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kPICK / sWIND · -6.188611 / 0.1 | column · iDAMP / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kPICK / sWIND · -5.122714 / 0.1 | column · iDAMP / iPLUCK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kPICK / sWIND · -3.92802 / 0.1 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kPICK / neighbour · -2.8438 / 0.05 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kPICK / neighbour · -1.7849 / 0.05 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kPICK / neighbour · -0.7301 / 0.05 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
