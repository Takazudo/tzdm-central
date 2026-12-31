# P180-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a flare shorten a ring by radiating it? Set LEN 220 Hz, WALL 1 s, FLARE .1 and pulse HIT. Follow OUT at the bell. Modulate FLRCV +5 V from .5 while comparing THR and OUT. Tap the reflected branch after wall loss on a separate converter.

Choose Compact at 9 HP to save 2 HP. Change radiation without retuning the tube. Start at LEN, then pinch between FLARE and WALL in the left finger column. Find WALL 21 mm below the centre of FLARE. Try Play for two independent hands. Set LEN at the top. Move FLARE with the left hand, keeping the other hand on WALL, 37 mm below the centre of FLARE. The low rail takes the leads outside both arcs. Prefer when patching the reflected wave separately.

## Try to reject the choice

With all leads hanging, sweep FLARE to both ends while operating WALL. Reject a snag, hidden legend or unintended change. At .9 require THR/OUT=r^L/3. Reject a dry hit on THR before the first transit.

[Image assessment](../review.md#p180-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Change radiation without retuning the tube. Start at LEN, then pinch between FLARE and WALL in the left finger column. Find WALL 21 mm below the centre of FLARE.

Try FLARE with LEN, FLARE with WALL. Release the grip to read the marks. Closest simultaneous clearance in mm is kWALL / sFLARE · 1.33114 / 0.1.

Patch top to bottom at right. IN → HIT → FLRCV → OUT → THR. Drop leads vertically. Vertical leads cover 24.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set LEN at the top. Move FLARE with the left hand, keeping the other hand on WALL, 37 mm below the centre of FLARE. The low rail takes the leads outside both arcs.

Try FLARE with LEN, FLARE with WALL. Release the grip to read the marks. Closest simultaneous clearance in mm is iFLRCV / iHIT · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → FLRCV → OUT → THR. Drop leads vertically. Vertical leads cover 44.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P180-A.md) · [All 189 fitted instances](../../C36/P180-A.csv) · [BOM](../../C36/P180-A-bom.md)

Parsed circuit digest `e5d4f64b61adf4729a46223704e03a212f444630759159b34dc1f9ca8ad71135`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 41.5 | 16.47, 108 |
| kLEN | partkLEN | LEN | Shorten horn from 110 to 550 Hz | 9.3, 19 | 45.98, 20 |
| sFLARE | partsFLARE | FLARE | Raise radiated power fraction 0.1…0.9 | 24.05, 81 | 6.0, 38 |
| kWALL | partkWALL | WALL | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 102 | 23.0, 75 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iFLRCV | tipFLRCV | FLRCV | Offset radiation by ±0.4 | 39.87, 64.0 | 27.74, 108 |
| oTHR | partoTHR | THR | Throat return before injection | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iFLRCV / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iFLRCV / iHIT · 22.5 / 13.68 | — |
| drape | iFLRCV / sFLARE · 8.32 / 0.1 | iFLRCV / kWALL · 22.33868 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFLARE FLARE / oTHR THR · 3.3912 / 0.05 | oOUT OUT / iFLRCV FLRCV · 4.3328 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iFLRCV FLRCV / iFLRCV · 0.6044 / 0.05 |
| motion | kWALL / sFLARE · 6.48114 / 0.1 | kWALL / sFLARE · 18.25548 / 0.1 |
| plug | oOUT / sFLARE · 7.47 / 0.1 | iFLRCV / iHIT · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kWALL / sFLARE · 1.33114 / 0.1 | iFLRCV / iHIT · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kLEN / M3-1 · 5.0 / 0.05 |
| span | sFLARE / kLEN · 26.354434 / 0 | sFLARE / kWALL · 50.054004 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kWALL / sFLARE · -6.978087 / 0.1 | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kWALL / sFLARE · -5.814755 / 0.1 | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kWALL / sFLARE · -4.536729 / 0.1 | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kWALL / sFLARE · -3.168793 / 0.1 | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kLEN / neighbour · -1.7849 / 0.05 | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -0.7301 / 0.05 | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFLRCV / iHIT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.3527 / 0.05 |
