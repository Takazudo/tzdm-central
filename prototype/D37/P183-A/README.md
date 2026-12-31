# P183-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a wound string grow brighter without moving its root? Set ROOT 110 Hz, VOCT zero, TIME 2 s and WIND zero. Trigger PLUCK and check OUT. Set WIND .002 and patch −5 V WINDV. Monitor AIR. Clip B before compensation and isolate the fourth component on DAC R.

Choose Compact at 9 HP to save 4 HP. Check the stretched upper partial before the tail dies. Start at ROOT, then pinch between WIND and TIME in the left finger column. Find TIME 33 mm above the centre of WIND. Try Play for two independent hands. Set ROOT at the top. Move WIND with the left hand, keeping the other hand on TIME, 2 mm above the centre of WIND. The low rail takes the leads outside both arcs. Keep for separating upper string motion.

## Try to reject the choice

With all leads hanging, sweep WIND to both ends while operating TIME. Reject a snag, hidden legend or unintended change. Require 440 Hz on AIR and no fundamental above −50 dBc. Reversing CV must restore stretch.

[Image assessment](../review.md#p183-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Check the stretched upper partial before the tail dies. Start at ROOT, then pinch between WIND and TIME in the left finger column. Find TIME 33 mm above the centre of WIND.

Try WIND with ROOT, WIND with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is iWINDV / sWIND · 5.32 / 0.1.

Patch top to bottom at right. IN → PLUCK → VOCT → WINDV → OUT → AIR. Drop leads vertically. Vertical leads cover 24.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Set ROOT at the top. Move WIND with the left hand, keeping the other hand on TIME, 2 mm above the centre of WIND. The low rail takes the leads outside both arcs.

Try WIND with ROOT, WIND with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPLUCK · 1.048 / 0.1.

Patch left to right below the hands. IN → PLUCK → VOCT → WINDV → OUT → AIR. Drop leads vertically. Vertical leads cover 43.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P183-A.md) · [All 199 fitted instances](../../C37/P183-A.csv) · [BOM](../../C37/P183-A-bom.md)

Parsed circuit digest `e54fbdae3a2e44019cd1109884bef1ba1224674953082bfdc49dcbc4da698e76`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19 | 5.2, 108 |
| iPLUCK | tipPLUCK | PLUCK | Excite the body on a rising edge | 39.87, 37 | 16.248, 108 |
| iVOCT | tipVOCT | VOCT | Transpose root before tuning compensation | 39.87, 55 | 27.296, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 56.14, 20 |
| sWIND | partsWIND | WIND | Raise stiffness B from 0…0.004 | 24.05, 81 | 6.0, 38 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 48 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 91.0 | 49.392, 100 |
| iWINDV | tipWINDV | WINDV | Offset B by ±0.002 | 39.87, 73 | 38.344, 108 |
| oAIR | partoAIR | AIR | Fourth partial alone | 39.87, 109 | 60.44, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kROOT / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPLUCK · 18.0 / 13.68 | — |
| drape | iIN / sWIND · 8.32 / 0.1 | iIN / sWIND · 47.255844 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIND WIND / oAIR AIR · 3.9624 / 0.05 | iWINDV WINDV / iVOCT VOCT · 2.4668 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kTIME / sWIND · 13.72867 / 0.1 | kTIME / sWIND · 7.65 / 0.1 |
| plug | iWINDV / sWIND · 7.47 / 0.1 | iIN / iPLUCK · 1.048 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iWINDV / sWIND · 5.32 / 0.1 | iIN / iPLUCK · 1.048 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sWIND / kROOT · 26.354434 / 0 | sWIND / kROOT · 44.837037 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.24 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | legend · iVOCT VOCT / kTIME · -6.0 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kROOT / neighbour · -4.8959 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kROOT / neighbour · -3.8698 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kROOT / neighbour · -2.8438 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kROOT / neighbour · -1.7849 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kROOT / neighbour · -0.7301 / 0.05 | column · iIN / iPLUCK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iPLUCK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iPLUCK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iPLUCK · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.2294 / 0.05 |
