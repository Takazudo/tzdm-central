# P253-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I repeat a learned bend more slowly and still trigger an answer? Capture 1, 2, 2, 1 V at CLK with REC high. Release REC and repeat with an extra plateau. Set SCALE 0.2 V, MATCH two thirds and GAP three. Reset at the final clock and check DIST. Change tolerance and dead band with separate grips.

Choose Compact at 8 HP. It saves 7 HP. Keep MATCH with SCALE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put MATCH with SCALE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, change tolerance and dead band with separate grips. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p253-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep MATCH with SCALE between the left cable exits and the setup column. Follow the thumb vertically.

Try MATCH with SCALE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sMATCH · 0.3 / 0.1.

Patch top to bottom at left. CV → REC → CLK → RST → CODE → HIT → DIST. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Put MATCH with SCALE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try MATCH with SCALE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iRST · 0.783 / 0.1.

Patch left to right below the hands. CV → REC → CLK → RST → CODE → HIT → DIST. Drop leads vertically. Vertical leads cover 45.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P253-A.md) · [All 177 fitted instances](../../C51/P253-A.csv) · [BOM](../../C51/P253-A-bom.md)

Parsed circuit digest `a9f8cdc89cdd9605f7b15feac2e9974c76aa2f26ef0009ed2c95719a9fe31213`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iCV | tipCV | CV | Sample stroke level | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Record a template | 5.45, 34.0 | 16.333, 107 |
| iCLK | tipCLK | CLK | Sample or end stroke | 5.45, 49.0 | 27.117, 107 |
| kSCALE | partkSCALE | SCALE | Set dead band | 31.05, 32 | 9.2, 35 |
| sMATCH | partsMATCH | MATCH | Require similarity | 16.25, 49 | 37.9, 51 |
| kGAP | partkGAP | GAP | Finish after quiet | 31.05, 88 | 66.6, 59 |
| oCODE | partoCODE | CODE | Last direction | 5.45, 79.0 | 48.683, 107 |
| oHIT | partoHIT | HIT | Accepted phrase | 5.45, 94.0 | 59.467, 107 |
| iRST | tipRST | RST | Forget template | 5.45, 64.0 | 37.9, 107 |
| oDIST | partoDIST | DIST | Edit cost fraction | 5.45, 109.0 | 70.25, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAP / neighbour · 0.25 / 0.05 | kGAP / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iCV / support · 0.7 / 0.05 |
| column | iCLK / iREC · 15.0 / 13.68 | — |
| drape | iCLK / sMATCH · 3.3 / 0.1 | iRST / sMATCH · 33.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sMATCH MATCH / oCODE CODE · 0.6932 / 0.05 | oCODE CODE / iRST RST · 4.6426 / 0.05 |
| legend | iCV CV / iCV · 0.6044 / 0.05 | iCV CV / iCV · 0.6044 / 0.05 |
| motion | kSCALE / sMATCH · 5.553104 / 0.1 | kGAP / sMATCH · 19.35 / 0.1 |
| plug | iCLK / sMATCH · 2.45 / 0.1 | iCLK / iRST · 0.783 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sMATCH · 0.3 / 0.1 | iCLK / iRST · 0.783 / 0.1 |
| screw | oDIST / M3-2 · 8.5 / 0.05 | iCV / M3-2 · 10.5 / 0.05 |
| span | sMATCH / kSCALE · 69.516166 / 0 | sMATCH / kSCALE · 62.570617 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 64.7 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -6.9495 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -5.153507 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -3.34458 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSCALE / sMATCH · -1.469552 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kGAP / neighbour · -0.4069 / 0.05 |
