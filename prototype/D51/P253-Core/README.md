# P253-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I repeat a learned bend more slowly and still trigger an answer? Capture 1, 2, 2, 1 V at CLK with REC high. Release REC and repeat with an extra plateau. Set SCALE 0.2 V, MATCH two thirds and GAP three. Repeat with one extra flat then one omitted flat. Change tolerance and dead band with separate grips.

Choose Compact at 8 HP. It saves 3 HP. Keep MATCH with SCALE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put MATCH with SCALE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, change tolerance and dead band with separate grips. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p253-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep MATCH with SCALE between the left cable exits and the setup column. Follow the thumb vertically.

Try MATCH with SCALE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sMATCH · 0.3 / 0.1.

Patch top to bottom at left. CV → REC → CLK → CODE → HIT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put MATCH with SCALE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try MATCH with SCALE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iREC · 1.095 / 0.1.

Patch left to right below the hands. CV → REC → CLK → CODE → HIT. Drop leads vertically. Vertical leads cover 28.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P253-Core.md) · [All 156 fitted instances](../../C51/P253-Core.csv) · [BOM](../../C51/P253-Core-bom.md)

Parsed circuit digest `bab186650c633e02f2604cdf818b556693513259ff8c700144c29d420304ff7c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iCV | tipCV | CV | Sample stroke level | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Record a template | 5.45, 41.5 | 16.645, 107 |
| iCLK | tipCLK | CLK | Sample or end stroke | 5.45, 64.0 | 27.74, 107 |
| kSCALE | partkSCALE | SCALE | Set dead band | 31.05, 48 | 9.2, 35 |
| sMATCH | partsMATCH | MATCH | Require similarity | 16.25, 55 | 27.74, 51 |
| kGAP | partkGAP | GAP | Finish after quiet | 31.05, 88 | 46.28, 59 |
| oCODE | partoCODE | CODE | Last direction | 5.45, 86.5 | 38.835, 107 |
| oHIT | partoHIT | HIT | Accepted phrase | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAP / neighbour · 0.25 / 0.05 | kGAP / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iCV / support · 0.7 / 0.05 |
| column | iCLK / iREC · 22.5 / 13.68 | — |
| drape | iCLK / sMATCH · 3.3 / 0.1 | iCLK / sMATCH · 33.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sMATCH MATCH / oCODE CODE · 2.1932 / 0.05 | oCODE CODE / iCLK CLK · 4.831 / 0.05 |
| legend | iCV CV / iCV · 0.6044 / 0.05 | iCV CV / iCV · 0.6044 / 0.05 |
| motion | kSCALE / sMATCH · 5.45 / 0.1 | kGAP / sMATCH · 9.19 / 0.1 |
| plug | iCLK / sMATCH · 2.45 / 0.1 | iCLK / iREC · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sMATCH · 0.3 / 0.1 | iCLK / iREC · 1.095 / 0.1 |
| screw | oHIT / M3-2 · 8.5 / 0.05 | iCV / M3-2 · 10.5 / 0.05 |
| span | sMATCH / kSCALE · 78.277304 / 0 | sMATCH / kSCALE · 68.664149 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -9.0281 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -7.1551 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -5.3188 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSCALE / sMATCH · -3.4827 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSCALE / sMATCH · -1.5876 / 0.1 | column · iCLK / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iREC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kGAP / neighbour · -0.6258 / 0.05 |
