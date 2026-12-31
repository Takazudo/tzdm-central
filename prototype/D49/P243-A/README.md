# P243-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a counter change a single partial even on wrap? Set ROOT 110 Hz, RATE 4 Hz and BITS three. Pulse SEED and count the succeeding changes. Patch CLK and use CARRY as a downbeat. Reduce RATE while raising the number of partials.

Choose Compact at 8 HP. It saves 3 HP. Keep BITS with RATE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put BITS with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, reduce RATE while raising the number of partials. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p243-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep BITS with RATE between the left cable exits and the setup column. Follow the thumb vertically.

Try BITS with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sBITS · 0.3 / 0.1.

Patch top to bottom at left. VOCT → SEED → CLK → OUT → CARRY. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put BITS with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try BITS with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iSEED · 1.095 / 0.1.

Patch left to right below the hands. VOCT → SEED → CLK → OUT → CARRY. Drop leads vertically. Vertical leads cover 44.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P243-A.md) · [All 182 fitted instances](../../C49/P243-A.csv) · [BOM](../../C49/P243-A-bom.md)

Parsed circuit digest `6b34744b92e5584ff60d07472132268a6d81d3f91fd38068d3a9c99399faf8ac`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Transpose bank | 5.45, 19.0 | 5.55, 107 |
| iSEED | tipSEED | SEED | Restart counter | 5.45, 41.5 | 16.645, 107 |
| kROOT | partkROOT | ROOT | Fundamental | 31.05, 88 | 46.28, 59 |
| sBITS | partsBITS | BITS | Set word length | 16.25, 55 | 27.74, 51 |
| kRATE | partkRATE | RATE | Internal advance | 31.05, 32 | 9.2, 33 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.835, 107 |
| iCLK | tipCLK | CLK | Advance externally | 5.45, 64.0 | 27.74, 107 |
| oCARRY | partoCARRY | CARRY | Wrap pulse | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.25 / 0.05 | kRATE / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iCLK / iSEED · 22.5 / 13.68 | — |
| drape | iCLK / sBITS · 3.3 / 0.1 | iCLK / sBITS · 33.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBITS BITS / oOUT OUT · 2.1788 / 0.05 | oOUT OUT / oCARRY CARRY · 3.8962 / 0.05 |
| legend | iVOCT VOCT / iVOCT · 0.6044 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kRATE / sBITS · 7.356361 / 0.1 | kROOT / sBITS · 9.19 / 0.1 |
| plug | iCLK / sBITS · 2.45 / 0.1 | iCLK / iSEED · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sBITS · 0.3 / 0.1 | iCLK / iSEED · 1.095 / 0.1 |
| screw | oCARRY / M3-2 · 8.5 / 0.05 | iVOCT / M3-2 · 10.5 / 0.05 |
| span | sBITS / kRATE · 63.986557 / 0 | sBITS / kRATE · 66.930405 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · iCLK / sBITS · -6.5069 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · iCLK / sBITS · -5.1402 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · iCLK / sBITS · -3.8003 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · iCLK / sBITS · -2.4603 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · iCLK / sBITS · -1.0775 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iSEED · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iSEED · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRATE / neighbour · -0.6258 / 0.05 |
