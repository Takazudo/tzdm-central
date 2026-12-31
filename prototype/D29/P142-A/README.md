# P142-A · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core with a slow envelope to S-CV, so the scale thins out with each phrase. MINOR in the breakdown, MAJOR in the last chorus. Thin the scale out, change to MINOR while one or two notes are left, then fill it again.

Build Compact first at 6 HP. It saves 4 HP. Take Play if this move is the centre of the set. Two hands. The right hand stays on SPARSE, the left hand prepares ROOT.

## Try to reject the choice

Flip MINOR directly after a full SPARSE move. Reject if SPARSE or ROOT is touched.

[What the images show](../review.md#p142-a) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand. The thumb rides SPARSE, the same hand moves up to ROOT between two phrases.

Try SPARSE with ROOT. Closest two grips in mm: iIN / iS-CV · 3.8 / 0.1.

IN → S-CV → OUT → MOVE. Cables hang straight down. They cover no control name and 26 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Two hands. The right hand stays on SPARSE, the left hand prepares ROOT.

Try SPARSE with ROOT. Closest two grips in mm: kROOT / sSPARSE · 1.75 / 0.1.

IN → S-CV → OUT → MOVE. Cables hang straight down. They cover no control name and 44 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P142-A.md) · [All 155 fitted parts](../../C29/P142-A.csv) · [BOM](../../C29/P142-A-bom.md)

Circuit digest `8b7c30ad94ef9481f204dcbd8e197131dbda2cbb187ce76d34dab99ff4f15054`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sSPARSE | faderSPARSE | SPARSE | Take notes away in a fixed order | 6.5, 87 | 29.25, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11.5, 26 | 13, 32 |
| iIN | jackIN | IN | Voltage that chooses the note | 24.6, 68.6 | 6.0, 106 |
| iS-CV | jackS-CV | S-CV | Added to SPARSE | 24.6, 82.4 | 18.833, 106 |
| oOUT | jackOUT | OUT | The chosen note | 24.6, 96.2 | 31.667, 106 |
| oMOVE | jackMOVE | MOVE | One pulse when OUT has reached another note | 24.6, 110.0 | 44.5, 106 |
| tMINOR | fronttMINOR.panel | MINOR · MINOR · MAJOR | Lower the third, sixth and seventh of the order | 11, 50 | 13, 62 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.4 / 0.05 | iIN / neighbour · 1.0 / 0.05 |
| body | iIN / iS-CV · 0.12 / 0.1 | iIN / support · 1.15 / 0.05 |
| column | iIN / iS-CV · 13.8 / 13.68 | — |
| drape | iIN / sSPARSE · 10.6 / 0.1 | iS-CV / tMINOR · 34.71485 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11475 / 0.05 | tMINOR MINOR / tMINOR · 0.11475 / 0.05 |
| motion | kROOT / tMINOR · 13.406009 / 0.1 | kROOT / sSPARSE · 6.9 / 0.1 |
| plug | iIN / iS-CV · 3.8 / 0.1 | iIN / iS-CV · 2.833 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / iS-CV · 3.8 / 0.1 | kROOT / sSPARSE · 1.75 / 0.1 |
| screw | kROOT / M3-1 · 12.631367 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 2.140386 / 0.6 | numbers / edge · 3.640386 / 0.6 |
| sector-label | numbers / oMOVE MOVE · 2.493711 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / iIN · 9.2672 / 0.15 | numbers / oOUT · 44.705513 / 0.15 |
| sector-screw | numbers / M3-1 · 12.337346 / 0.1 | numbers / M3-1 · 27.375881 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / sSPARSE · 0.598 / 0.15 | numbers / sSPARSE · 0.598 / 0.15 |
| sector-title | numbers / title · 8.59077 / 0.2 | numbers / title · 14.59077 / 0.2 |
| span | sSPARSE / kROOT · 28.586241 / 0 | sSPARSE / kROOT · 71.539202 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 41.4 / 12 | jack shoulders · 38.5 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | sector-edge · numbers / edge · -3.647914 / 0.6 | — |
| 4 | 20.0 mm | sector-edge · numbers / edge · -1.692914 / 0.6 | column · iIN / iS-CV · 0.0 / 13.68 |
| 5 | 25.0 mm | adjacent · iIN / neighbour · -0.5 / 0.05 | column · iIN / iS-CV · 0.0 / 13.68 |
| 6 | 30.0 mm | — | column · iIN / iS-CV · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iIN / iS-CV · 0.0 / 13.68 |
| 8 | 40.3 mm | — | reach · kROOT / sSPARSE · -1.5322 / 0.1 |
| 9 | 45.32 mm | — | reach · kROOT / sSPARSE · 0.0832 / 0.1 |
