# P245-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the orbit sharpen while the mean note stays put? Set ROOT 110 Hz, RATIO two and DEC 250 ms. Trigger GATE while moving DEPTH from zero. Set TWO and increase SKEW. Increase depth while moving the inner multiple one step.

Choose Compact at 8 HP. It saves 2 HP. Keep DEPTH with RATIO between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put DEPTH with RATIO across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, increase depth while moving the inner multiple one step. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p245-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep DEPTH with RATIO between the left cable exits and the setup column. Follow the thumb vertically.

Try DEPTH with RATIO. Release the grip to read the marks. Closest simultaneous clearance in mm is iVOCT / sDEPTH · 0.3 / 0.1.

Patch top to bottom at left. VOCT → GATE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put DEPTH with RATIO across the centre stroke. Approach from the side and let leads fall below both wrists.

Try DEPTH with RATIO. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sDEPTH · 1.55 / 0.1.

Patch left to right below the hands. VOCT → GATE → OUT. Drop leads vertically. Vertical leads cover 21.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P245-B.md) · [All 183 fitted instances](../../C49/P245-B.csv) · [BOM](../../C49/P245-B-bom.md)

Parsed circuit digest `52f654a15cba01b103154a502d504c6bf1727e20680765d16dd352ba442da7c4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Pitch outer orbit | 5.45, 19.0 | 5.55, 107 |
| iGATE | tipGATE | GATE | Restart depth decay | 5.45, 64.0 | 25.25, 107 |
| kROOT | partkROOT | ROOT | Carrier | 31.05, 39 | 41.3, 59 |
| sDEPTH | partsDEPTH | DEPTH | Phase deviation | 16.25, 34 | 25.25, 56 |
| kRATIO | partkRATIO | RATIO | Orbital multiple | 31.05, 19 | 9.2, 29 |
| kDEC | partkDEC | DEC | Depth decay | 31.05, 60 | 9.2, 78 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tPAIR | swPAIR.panel | PAIR · ONE · TWO | Add opposite satellite | 31.05, 81 | 41.3, 24 |
| kSKEW | partkSKEW | SKEW | Raise eccentricity | 31.05, 102 | 9.2, 55 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.25 / 0.05 | kDEC / neighbour · 0.2 / 0.05 |
| body | iGATE / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iGATE / iVOCT · 45.0 / 13.68 | — |
| drape | iVOCT / sDEPTH · 3.3 / 0.1 | iVOCT / kDEC · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDEPTH DEPTH / iGATE GATE · 0.6644 / 0.05 | tPAIR ONE / tPAIR PAIR · 0.71475 / 0.05 |
| legend | tPAIR ONE / tPAIR · 0.11475 / 0.05 | tPAIR ONE / tPAIR · 0.11475 / 0.05 |
| motion | kRATIO / sDEPTH · 5.45 / 0.1 | kROOT / sDEPTH · 6.7 / 0.1 |
| plug | iVOCT / sDEPTH · 2.45 / 0.1 | iGATE / iVOCT · 9.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iVOCT / sDEPTH · 0.3 / 0.1 | kROOT / sDEPTH · 1.55 / 0.1 |
| screw | kRATIO / M3-1 · 4.0 / 0.05 | tPAIR / M3-1 · 10.3 / 0.05 |
| span | sDEPTH / kRATIO · 71.323562 / 0 | sDEPTH / kRATIO · 59.804148 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATIO / sDEPTH · -9.0281 / 0.1 | column · iGATE / iVOCT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATIO / sDEPTH · -7.1551 / 0.1 | column · iGATE / iVOCT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATIO / sDEPTH · -5.3188 / 0.1 | reach · kROOT / sDEPTH · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATIO / sDEPTH · -3.4827 / 0.1 | reach · kROOT / sDEPTH · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATIO / sDEPTH · -1.5876 / 0.1 | reach · kROOT / sDEPTH · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kROOT / sDEPTH · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDEC / neighbour · -0.7437 / 0.05 |
