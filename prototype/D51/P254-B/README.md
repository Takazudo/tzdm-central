# P254-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

How quickly will two clocks agree after one takes a quarter-cycle knock? Patch A and B to separate clocks and CV to a meter. Start RATE 2 Hz, SPREAD zero, DRAG zero and LINK six. Pulse TAP once. Choose ODD at zero LINK with SPLIT half a hertz. Push coupling while keeping the clock rate within reach.

Choose Compact at 8 HP. It saves 3 HP. Keep LINK with RATE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put LINK with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, push coupling while keeping the clock rate within reach. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p254-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep LINK with RATE between the left cable exits and the setup column. Follow the thumb vertically.

Try LINK with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iRST / sLINK · 0.3 / 0.1.

Patch top to bottom at left. TAP → RST → A → B → CV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put LINK with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try LINK with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iRST / iTAP · 1.095 / 0.1.

Patch left to right below the hands. TAP → RST → A → B → CV. Drop leads vertically. Vertical leads cover 40.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P254-B.md) · [All 170 fitted instances](../../C51/P254-B.csv) · [BOM](../../C51/P254-B-bom.md)

Parsed circuit digest `625bb7efff8505026a5accfa5f311008e552c31f1ee3085e342a740f07d052e3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iTAP | tipTAP | TAP | Advance node zero by a quarter | 5.45, 19.0 | 5.55, 107 |
| iRST | tipRST | RST | Align all phases | 5.45, 41.5 | 16.645, 107 |
| kRATE | partkRATE | RATE | Set natural frequency | 31.05, 19 | 46.28, 30 |
| sLINK | partsLINK | LINK | Couple neighbours | 16.25, 49 | 27.74, 48 |
| kDRAG | partkDRAG | DRAG | Set coupling smoothing | 31.05, 39 | 9.2, 59 |
| kSPREAD | partkSPREAD | SPREAD | Detune nodes | 31.05, 60 | 46.28, 78 |
| oA | partoA | A | Node zero wrap | 5.45, 64.0 | 27.74, 107 |
| oB | partoB | B | Node two wrap | 5.45, 86.5 | 38.835, 107 |
| oCV | partoCV | CV | Coherence | 5.45, 109.0 | 49.93, 107 |
| tODD | swODD.panel | ODD · EVEN · ODD | Choose B source | 31.05, 81 | 9.2, 24 |
| kSPLIT | partkSPLIT | SPLIT | Separate odd nodes | 31.05, 102 | 46.28, 55 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.25 / 0.05 | kDRAG / neighbour · 0.2 / 0.05 |
| body | iRST / support · 0.6 / 0.05 | iTAP / support · 0.7 / 0.05 |
| column | iRST / iTAP · 22.5 / 13.68 | — |
| drape | iRST / sLINK · 3.3 / 0.1 | kSPREAD / oCV · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tODD EVEN / tODD ODD · 0.67075 / 0.05 | tODD EVEN / tODD ODD · 0.67075 / 0.05 |
| legend | tODD EVEN / tODD · 0.0999 / 0.05 | tODD EVEN / tODD · 0.0999 / 0.05 |
| motion | kDRAG / sLINK · 5.45 / 0.1 | kDRAG / sLINK · 9.19 / 0.1 |
| plug | iRST / sLINK · 2.45 / 0.1 | iRST / iTAP · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRST / sLINK · 0.3 / 0.1 | iRST / iTAP · 1.095 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | iTAP / M3-2 · 10.5 / 0.05 |
| span | sLINK / kRATE · 57.391151 / 0 | sLINK / kRATE · 66.930405 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sLINK · -7.1551 / 0.1 | column · iRST / iTAP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sLINK · -5.3188 / 0.1 | column · iRST / iTAP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sLINK · -3.4827 / 0.1 | column · iRST / iTAP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDRAG / sLINK · -1.5876 / 0.1 | column · iRST / iTAP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iRST / iTAP · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iRST / iTAP · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRAG / neighbour · -0.6258 / 0.05 |
