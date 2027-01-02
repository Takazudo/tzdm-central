# P244-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Which reference wins when two pulses disagree by half a turn? Patch two periodic ±3 V signals to A and B. Set ROOT 220 Hz, RATIO one, LAG 50 ms and LOCK halfway. Sweep LOCK through halfway. Listen across equal weights while extending loop time.

Choose Compact at 8 HP. It saves 2 HP. Keep LOCK with LAG between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put LOCK with LAG across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, listen across equal weights while extending loop time. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p244-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep LOCK with LAG between the left cable exits and the setup column. Follow the thumb vertically.

Try LOCK with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is iB / sLOCK · 0.3 / 0.1.

Patch top to bottom at left. A → B → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put LOCK with LAG across the centre stroke. Approach from the side and let leads fall below both wrists.

Try LOCK with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sLOCK · 1.55 / 0.1.

Patch left to right below the hands. A → B → OUT. Drop leads vertically. Vertical leads cover 25.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P244-Core.md) · [All 173 fitted instances](../../C49/P244-Core.csv) · [BOM](../../C49/P244-Core-bom.md)

Parsed circuit digest `3d4a505601eedac3770c6ce25e6ac45239404f786ab7b2200add54781c35a602`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iA | tipA | A | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iB | tipB | B | Analysis audio | 5.45, 64.0 | 25.25, 107 |
| kROOT | partkROOT | ROOT | Free frequency | 31.05, 60 | 9.2, 59 |
| sLOCK | partsLOCK | LOCK | Mix A toward B | 16.25, 64 | 25.25, 45 |
| kRATIO | partkRATIO | RATIO | Multiply reference | 31.05, 96 | 41.3, 78 |
| kLAG | partkLAG | LAG | Set loop time | 31.05, 24 | 41.3, 29 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLAG / neighbour · 0.25 / 0.05 | kLAG / neighbour · 0.2 / 0.05 |
| body | iA / support · 0.6 / 0.05 | iA / support · 0.7 / 0.05 |
| column | iA / iB · 45.0 / 13.68 | — |
| drape | iA / sLOCK · 3.3 / 0.1 | kRATIO / oOUT · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / kRATIO RATIO · 13.8948 / 0.05 | sLOCK LOCK / kROOT ROOT · 8.796 / 0.05 |
| legend | iA A / iA · 0.71 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kROOT / sLOCK · 5.45 / 0.1 | kROOT / sLOCK · 6.7 / 0.1 |
| plug | iB / sLOCK · 2.45 / 0.1 | iA / iB · 9.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iB / sLOCK · 0.3 / 0.1 | kROOT / sLOCK · 1.55 / 0.1 |
| screw | oOUT / M3-2 · 8.5 / 0.05 | iA / M3-2 · 10.5 / 0.05 |
| span | sLOCK / kLAG · 47.802076 / 0 | sLOCK / kLAG · 69.869315 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -9.0281 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -7.1551 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -5.3188 / 0.1 | reach · kROOT / sLOCK · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sLOCK · -3.4827 / 0.1 | reach · kROOT / sLOCK · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sLOCK · -1.5876 / 0.1 | reach · kROOT / sLOCK · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kROOT / sLOCK · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLAG / neighbour · -0.7437 / 0.05 |
