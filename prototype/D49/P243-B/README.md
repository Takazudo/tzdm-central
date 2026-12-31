# P243-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a counter change a single partial even on wrap? Set ROOT 110 Hz, RATE 4 Hz and BITS three. Pulse SEED and count the succeeding changes. Choose BIN and raise SLEW. Reduce RATE while raising the number of partials.

Choose Compact at 8 HP. It saves 2 HP. Keep BITS with RATE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put BITS with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, reduce RATE while raising the number of partials. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p243-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep BITS with RATE between the left cable exits and the setup column. Follow the thumb vertically.

Try BITS with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iVOCT / sBITS · 0.3 / 0.1.

Patch top to bottom at left. VOCT → SEED → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put BITS with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try BITS with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sBITS · 1.55 / 0.1.

Patch left to right below the hands. VOCT → SEED → OUT. Drop leads vertically. Vertical leads cover 21.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P243-B.md) · [All 178 fitted instances](../../C49/P243-B.csv) · [BOM](../../C49/P243-B-bom.md)

Parsed circuit digest `20cfc657f80aebe07dd9d12131687cb4f45d46e7c602e89224999d581d0930c5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Transpose bank | 5.45, 19.0 | 5.55, 107 |
| iSEED | tipSEED | SEED | Restart counter | 5.45, 64.0 | 25.25, 107 |
| kROOT | partkROOT | ROOT | Fundamental | 31.05, 47 | 41.3, 59 |
| sBITS | partsBITS | BITS | Set word length | 16.25, 34 | 25.25, 51 |
| kRATE | partkRATE | RATE | Internal advance | 31.05, 21 | 9.2, 33 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tGRAY | swGRAY.panel | GRAY · GRAY · BIN | Select encoding | 31.05, 73 | 9.2, 78 |
| kSLEW | partkSLEW | SLEW | Lengthen partial fade | 31.05, 99 | 41.3, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.25 / 0.05 | kRATE / neighbour · 0.2 / 0.05 |
| body | iSEED / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iSEED / iVOCT · 45.0 / 13.68 | — |
| drape | iVOCT / sBITS · 3.3 / 0.1 | iVOCT / tGRAY · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tGRAY GRAY / tGRAY GRAY · 0.6559 / 0.05 | tGRAY GRAY / tGRAY GRAY · 0.6559 / 0.05 |
| legend | tGRAY GRAY / tGRAY · 0.1362 / 0.05 | tGRAY GRAY / tGRAY · 0.1362 / 0.05 |
| motion | kRATE / sBITS · 5.45 / 0.1 | kROOT / sBITS · 6.7 / 0.1 |
| plug | iVOCT / sBITS · 2.45 / 0.1 | iSEED / iVOCT · 9.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iVOCT / sBITS · 0.3 / 0.1 | kROOT / sBITS · 1.55 / 0.1 |
| screw | kRATE / M3-1 · 6.0 / 0.05 | kSLEW / M3-1 · 9.0 / 0.05 |
| span | sBITS / kRATE · 73.107956 / 0 | sBITS / kRATE · 68.078936 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBITS · -9.0281 / 0.1 | column · iSEED / iVOCT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBITS · -7.1551 / 0.1 | column · iSEED / iVOCT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBITS · -5.3188 / 0.1 | reach · kROOT / sBITS · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBITS · -3.4827 / 0.1 | reach · kROOT / sBITS · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sBITS · -1.5876 / 0.1 | reach · kROOT / sBITS · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kROOT / sBITS · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRATE / neighbour · -0.7437 / 0.05 |
