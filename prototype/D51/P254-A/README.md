# P254-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

How quickly will two clocks agree after one takes a quarter-cycle knock? Patch A and B to separate clocks and CV to a meter. Start RATE 2 Hz, SPREAD zero, DRAG zero and LINK six. Pulse TAP once. Apply 5 V PULL from LINK zero after TAP. Push coupling while keeping the clock rate within reach.

Choose Compact at 8 HP. It saves 7 HP. Keep LINK with RATE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put LINK with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, push coupling while keeping the clock rate within reach. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p254-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep LINK with RATE between the left cable exits and the setup column. Follow the thumb vertically.

Try LINK with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iPULL / sLINK · 0.3 / 0.1.

Patch top to bottom at left. TAP → RST → PULL → A → B → CV → LOCK. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Put LINK with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try LINK with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iPULL / oA · 0.783 / 0.1.

Patch left to right below the hands. TAP → RST → PULL → A → B → CV → LOCK. Drop leads vertically. Vertical leads cover 43.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P254-A.md) · [All 178 fitted instances](../../C51/P254-A.csv) · [BOM](../../C51/P254-A-bom.md)

Parsed circuit digest `04cf42ce7d83afd35f546ab7c37de64e528f9c627ff743b9cdc556766ea535fe`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iTAP | tipTAP | TAP | Advance node zero by a quarter | 5.45, 19.0 | 5.55, 107 |
| iRST | tipRST | RST | Align all phases | 5.45, 34.0 | 16.333, 107 |
| kRATE | partkRATE | RATE | Set natural frequency | 31.05, 24 | 66.6, 30 |
| sLINK | partsLINK | LINK | Couple neighbours | 16.25, 49 | 37.9, 48 |
| kDRAG | partkDRAG | DRAG | Set coupling smoothing | 31.05, 60 | 9.2, 59 |
| kSPREAD | partkSPREAD | SPREAD | Detune nodes | 31.05, 96 | 66.6, 78 |
| oA | partoA | A | Node zero wrap | 5.45, 64.0 | 37.9, 107 |
| oB | partoB | B | Node two wrap | 5.45, 79.0 | 48.683, 107 |
| oCV | partoCV | CV | Coherence | 5.45, 94.0 | 59.467, 107 |
| iPULL | tipPULL | PULL | Increase coupling | 5.45, 49.0 | 27.117, 107 |
| oLOCK | partoLOCK | LOCK | Report sustained coherence | 5.45, 109.0 | 70.25, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.25 / 0.05 | kDRAG / neighbour · 0.2 / 0.05 |
| body | iPULL / support · 0.6 / 0.05 | iTAP / support · 0.7 / 0.05 |
| column | iPULL / iRST · 15.0 / 13.68 | — |
| drape | iPULL / sLINK · 3.3 / 0.1 | kSPREAD / oLOCK · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLINK LINK / oB B · 4.0904 / 0.05 | iRST RST / iPULL PULL · 5.3132 / 0.05 |
| legend | iTAP TAP / iTAP · 0.71 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kDRAG / sLINK · 5.45 / 0.1 | kDRAG / sLINK · 19.35 / 0.1 |
| plug | iPULL / sLINK · 2.45 / 0.1 | iPULL / oA · 0.783 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iPULL / sLINK · 0.3 / 0.1 | iPULL / oA · 0.783 / 0.1 |
| screw | oLOCK / M3-2 · 8.5 / 0.05 | iTAP / M3-2 · 10.5 / 0.05 |
| span | sLINK / kRATE · 62.115242 / 0 | sLINK / kRATE · 61.076743 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 64.7 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sLINK · -7.1551 / 0.1 | column · iPULL / iRST · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sLINK · -5.3188 / 0.1 | column · iPULL / iRST · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sLINK · -3.4827 / 0.1 | column · iPULL / iRST · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDRAG / sLINK · -1.5876 / 0.1 | column · iPULL / iRST · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iPULL / iRST · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iPULL / iRST · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iPULL / iRST · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iPULL / iRST · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iPULL / iRST · 0.0 / 13.68 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iPULL / iRST · 0.0 / 13.68 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRAG / neighbour · -0.4069 / 0.05 |
