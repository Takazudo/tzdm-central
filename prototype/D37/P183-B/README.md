# P183-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a wound string grow brighter without moving its root? Set ROOT 110 Hz, VOCT zero, TIME 2 s and WIND zero. Trigger PLUCK and check OUT. Set PICK halfway. Set DAMP to +5 V before the second strike. Replace fixed pick position by the selected fraction. Apply the damper before propagation, including freshly injected energy.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold WIND with the thumb and roll ROOT or PICK along the right column. Try Play for two independent hands. Put the right hand on WIND. Reach across to ROOT above the fan of leads. Set PICK separately before returning to the stroke. Prefer for alternating palm and harmonic attacks.

## Try to reject the choice

With all leads hanging, sweep WIND to both ends while operating PICK. Reject a snag, hidden legend or unintended change. At midpoint require no new even energy and −60 dB over the next 100 ms on an isolated odd component.

[Image assessment](../review.md#p183-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold WIND with the thumb and roll ROOT or PICK along the right column.

Try WIND with ROOT, WIND with PICK. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / sWIND · 0.25 / 0.1.

Patch top to bottom at left. IN → PLUCK → VOCT → DAMP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on WIND. Reach across to ROOT above the fan of leads. Set PICK separately before returning to the stroke.

Try WIND with ROOT, WIND with PICK. Release the grip to read the marks. Closest simultaneous clearance in mm is iDAMP / iVOCT · 1.27 / 0.1.

Patch left to right below the hands. IN → PLUCK → VOCT → DAMP → OUT. Drop leads vertically. Vertical leads cover 40.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P183-B.md) · [All 197 fitted instances](../../C37/P183-B.csv) · [BOM](../../C37/P183-B-bom.md)

Parsed circuit digest `df0319752aaba35979805c207b35e1975f19cc81533d61d97bf50593c105d0ec`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPLUCK | tipPLUCK | PLUCK | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 5.45, 64.0 | 27.74, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sWIND | partsWIND | WIND | Raise stiffness B from 0…0.004 | 21.27, 57 | 49.48, 53 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 61.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 50.28, 108 |
| iDAMP | tipDAMP | DAMP | Scan positive voltage above 2 V to shorten all T60 to 100 ms, restore below 1 V | 5.45, 86.5 | 39.01, 108 |
| kPICK | partkPICK | PICK | Move pick fraction 0.05…0.5 | 36.02, 103.0 | 9.5, 50 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kPICK / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iDAMP / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iDAMP / iVOCT · 22.5 / 13.68 | — |
| drape | iIN / sWIND · 8.32 / 0.1 | iVOCT / kTIME · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIND WIND / iDAMP DAMP · 1.5184 / 0.05 | iVOCT VOCT / iPLUCK PLUCK · 3.1412 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kTIME / sWIND · 5.4 / 0.1 | kTIME / sWIND · 8.5961 / 0.1 |
| plug | iVOCT / sWIND · 7.47 / 0.1 | iDAMP / iVOCT · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTIME / sWIND · 0.25 / 0.1 | iDAMP / iVOCT · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIND / kPICK · 41.999008 / 0 | sWIND / kROOT · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sWIND · -9.6506 / 0.1 | column · iDAMP / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sWIND · -7.9907 / 0.1 | column · iDAMP / iPLUCK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sWIND · -6.3634 / 0.1 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sWIND · -4.7361 / 0.1 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTIME / sWIND · -3.0567 / 0.1 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sWIND · -1.3839 / 0.1 | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDAMP / iVOCT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kPICK / neighbour · -0.3527 / 0.05 |
