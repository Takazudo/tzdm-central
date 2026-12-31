# P245-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the orbit sharpen while the mean note stays put? Set ROOT 110 Hz, RATIO two and DEC 250 ms. Trigger GATE while moving DEPTH from zero. Apply DEP 5 V and monitor MOD separately. Increase depth while moving the inner multiple one step.

Choose Compact at 8 HP. It saves 3 HP. Keep DEPTH with RATIO between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put DEPTH with RATIO across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, increase depth while moving the inner multiple one step. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p245-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep DEPTH with RATIO between the left cable exits and the setup column. Follow the thumb vertically.

Try DEPTH with RATIO. Release the grip to read the marks. Closest simultaneous clearance in mm is iDEP / sDEPTH · 0.3 / 0.1.

Patch top to bottom at left. VOCT → GATE → DEP → OUT → MOD. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put DEPTH with RATIO across the centre stroke. Approach from the side and let leads fall below both wrists.

Try DEPTH with RATIO. Release the grip to read the marks. Closest simultaneous clearance in mm is iDEP / iGATE · 1.095 / 0.1.

Patch left to right below the hands. VOCT → GATE → DEP → OUT → MOD. Drop leads vertically. Vertical leads cover 44.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P245-A.md) · [All 192 fitted instances](../../C49/P245-A.csv) · [BOM](../../C49/P245-A-bom.md)

Parsed circuit digest `b4927fa1763f2692a13ae5ab6067117f9cd38304e24b612b99e793a547d09f90`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Pitch outer orbit | 5.45, 19.0 | 5.55, 107 |
| iGATE | tipGATE | GATE | Restart depth decay | 5.45, 41.5 | 16.645, 107 |
| kROOT | partkROOT | ROOT | Carrier | 31.05, 60 | 46.28, 59 |
| sDEPTH | partsDEPTH | DEPTH | Phase deviation | 16.25, 55 | 27.74, 56 |
| kRATIO | partkRATIO | RATIO | Orbital multiple | 31.05, 24 | 9.2, 29 |
| kDEC | partkDEC | DEC | Depth decay | 31.05, 96 | 9.2, 78 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.835, 107 |
| iDEP | tipDEP | DEP | Add deviation | 5.45, 64.0 | 27.74, 107 |
| oMOD | partoMOD | MOD | Resynthesized voice | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDEC / neighbour · 0.25 / 0.05 | kDEC / neighbour · 0.2 / 0.05 |
| body | iDEP / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iDEP / iGATE · 22.5 / 13.68 | — |
| drape | iDEP / sDEPTH · 3.3 / 0.1 | iVOCT / kDEC · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDEPTH DEPTH / oOUT OUT · 2.2316 / 0.05 | iVOCT VOCT / iGATE GATE · 3.8266 / 0.05 |
| legend | iVOCT VOCT / iVOCT · 0.6044 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kROOT / sDEPTH · 5.45 / 0.1 | kROOT / sDEPTH · 9.19 / 0.1 |
| plug | iDEP / sDEPTH · 2.45 / 0.1 | iDEP / iGATE · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iDEP / sDEPTH · 0.3 / 0.1 | iDEP / iGATE · 1.095 / 0.1 |
| screw | oMOD / M3-2 · 8.5 / 0.05 | iVOCT / M3-2 · 10.5 / 0.05 |
| span | sDEPTH / kRATIO · 56.439702 / 0 | sDEPTH / kRATIO · 58.861143 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sDEPTH · -9.0281 / 0.1 | column · iDEP / iGATE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sDEPTH · -7.1551 / 0.1 | column · iDEP / iGATE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sDEPTH · -5.3188 / 0.1 | column · iDEP / iGATE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sDEPTH · -3.4827 / 0.1 | column · iDEP / iGATE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sDEPTH · -1.5876 / 0.1 | column · iDEP / iGATE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iDEP / iGATE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDEP / iGATE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDEC / neighbour · -0.6258 / 0.05 |
