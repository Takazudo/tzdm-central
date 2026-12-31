# P244-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Which reference wins when two pulses disagree by half a turn? Patch two periodic ±3 V signals to A and B. Set ROOT 220 Hz, RATIO one, LAG 50 ms and LOCK halfway. Reset at the second edge and monitor ERROR. Listen across equal weights while extending loop time.

Choose Compact at 8 HP. It saves 3 HP. Keep LOCK with LAG between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put LOCK with LAG across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, listen across equal weights while extending loop time. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p244-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep LOCK with LAG between the left cable exits and the setup column. Follow the thumb vertically.

Try LOCK with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is iRST / sLOCK · 0.3 / 0.1.

Patch top to bottom at left. A → B → RST → OUT → ERROR. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put LOCK with LAG across the centre stroke. Approach from the side and let leads fall below both wrists.

Try LOCK with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is iA / iB · 1.095 / 0.1.

Patch left to right below the hands. A → B → RST → OUT → ERROR. Drop leads vertically. Vertical leads cover 43.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P244-A.md) · [All 193 fitted instances](../../C49/P244-A.csv) · [BOM](../../C49/P244-A-bom.md)

Parsed circuit digest `4a19d28bf7d3e2bffd61a6af21bd88ef404474f6f70c5b5b9c27cc2c6051c1f0`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iA | tipA | A | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iB | tipB | B | Analysis audio | 5.45, 41.5 | 16.645, 107 |
| kROOT | partkROOT | ROOT | Free frequency | 31.05, 60 | 9.2, 59 |
| sLOCK | partsLOCK | LOCK | Mix A toward B | 16.25, 64 | 27.74, 45 |
| kRATIO | partkRATIO | RATIO | Multiply reference | 31.05, 96 | 46.28, 78 |
| kLAG | partkLAG | LAG | Set loop time | 31.05, 24 | 46.28, 29 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.835, 107 |
| iRST | tipRST | RST | Clear reference intervals | 5.45, 64.0 | 27.74, 107 |
| oERROR | partoERROR | ERROR | Report absolute phase error | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLAG / neighbour · 0.25 / 0.05 | kLAG / neighbour · 0.2 / 0.05 |
| body | iA / support · 0.6 / 0.05 | iA / support · 0.7 / 0.05 |
| column | iA / iB · 22.5 / 13.68 | — |
| drape | iA / sLOCK · 3.3 / 0.1 | kRATIO / oERROR · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOCK LOCK / oOUT OUT · 3.262 / 0.05 | oOUT OUT / oERROR ERROR · 4.0222 / 0.05 |
| legend | iA A / iA · 0.71 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kROOT / sLOCK · 5.45 / 0.1 | kROOT / sLOCK · 9.19 / 0.1 |
| plug | iRST / sLOCK · 2.45 / 0.1 | iA / iB · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRST / sLOCK · 0.3 / 0.1 | iA / iB · 1.095 / 0.1 |
| screw | oERROR / M3-2 · 8.5 / 0.05 | iA / M3-2 · 10.5 / 0.05 |
| span | sLOCK / kLAG · 47.802076 / 0 | sLOCK / kLAG · 68.664149 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -9.0281 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -7.1551 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -5.3188 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -3.4827 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sLOCK · -1.5876 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLAG / neighbour · -0.6258 / 0.05 |
