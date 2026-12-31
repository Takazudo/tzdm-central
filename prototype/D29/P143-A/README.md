# P143-A · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core with a second, slower LFO to L-CV. The swing of the line now breathes over eight bars. Patch a slow sine to L-CV and set LEAN in the middle. The melody leans to and fro.

Build Compact first at 6 HP. It saves 6 HP. Take Play if this move is the centre of the set. Two hands or a wide grip. HYST stands to the right of LEAN, the scale stands to the left.

## Try to reject the choice

Read L-CV and IN with all cables patched. Reject if the wrong jack is taken once in ten tries.

[What the images show](../review.md#p143-a) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand. LEAN moves with the thumb while two fingers turn HYST directly above it.

Try LEAN with HYST. Closest two grips in mm: iIN / kHYST · 1.446682 / 0.1.

IN → L-CV → OUT → UP → DOWN. Cables hang straight down. They cover no control name and 25 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Two hands or a wide grip. HYST stands to the right of LEAN, the scale stands to the left.

Try LEAN with HYST. Closest two grips in mm: iIN / iL-CV · 2.15 / 0.1.

IN → L-CV → OUT → UP → DOWN. Cables hang straight down. They cover no control name and 47 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P143-A.md) · [All 167 fitted parts](../../C29/P143-A.csv) · [BOM](../../C29/P143-A-bom.md)

Circuit digest `64a2839950d7ae21141fd3833ea2079ed35573da734546472643774c3d7487a3`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sLEAN | faderLEAN | LEAN | Move the decision line between two neighbours | 6.5, 89.5 | 30.3, 46 |
| kHYST | dialHYST | HYST | Widen the band around the line | 9.2, 56 | 48.3, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11.5, 26 | 11, 28 |
| tMINOR | fronttMINOR.panel | MINOR · MINOR · MAJOR | Natural minor or major | 25.0, 40 | 11, 58 |
| iIN | jackIN | IN | Voltage that chooses the note | 24.6, 54.8 | 6.0, 106 |
| oOUT | jackOUT | OUT | The chosen note | 24.6, 82.4 | 30.3, 106 |
| oUP | jackUP | UP | One pulse for a step to a higher note | 24.6, 96.2 | 42.45, 106 |
| oDOWN | jackDOWN | DOWN | One pulse for a step to a lower note | 24.6, 110.0 | 54.6, 106 |
| iL-CV | jackL-CV | L-CV | Added to LEAN | 24.6, 68.6 | 18.15, 106 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kHYST / neighbour · 0.2 / 0.05 | iIN / neighbour · 1.0 / 0.05 |
| body | iIN / iL-CV · 0.12 / 0.1 | iIN / support · 1.15 / 0.05 |
| column | iIN / iL-CV · 13.8 / 13.68 | — |
| drape | iIN / kHYST · 4.4 / 0.1 | oOUT / sLEAN · 37.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11475 / 0.05 | tMINOR MINOR / tMINOR · 0.11475 / 0.05 |
| motion | kHYST / sLEAN · 9.098645 / 0.1 | kHYST / sLEAN · 8.65 / 0.1 |
| plug | iIN / iL-CV · 3.8 / 0.1 | iIN / iL-CV · 2.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / kHYST · 1.446682 / 0.1 | iIN / iL-CV · 2.15 / 0.1 |
| screw | sLEAN / M3-2 · 12.25 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 2.140386 / 0.6 | numbers / edge · 1.640386 / 0.6 |
| sector-label | numbers / tMINOR MINOR · 2.337021 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / iIN · 21.326279 / 0.15 | numbers / iIN · 69.714603 / 0.15 |
| sector-screw | numbers / M3-1 · 12.337346 / 0.1 | numbers / M3-1 · 34.647029 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / kROOT · 1.734988 / 0.15 | numbers / kROOT · 1.734988 / 0.15 |
| sector-title | numbers / title · 8.59077 / 0.2 | numbers / title · 10.59077 / 0.2 |
| span | sLEAN / kHYST · 56.175288 / 0 | sLEAN / kHYST · 81.408423 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 55.2 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | reach · iIN / kHYST · -6.257739 / 0.1 | — |
| 4 | 20.0 mm | reach · iIN / kHYST · -3.663408 / 0.1 | — |
| 5 | 25.0 mm | adjacent · kHYST / neighbour · -1.3333 / 0.05 | — |
| 6 | 30.0 mm | — | column · iIN / iL-CV · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iIN / iL-CV · 0.0 / 13.68 |
| 8 | 40.3 mm | — | column · iIN / iL-CV · 0.0 / 13.68 |
| 9 | 45.32 mm | — | column · iIN / iL-CV · 0.0 / 13.68 |
| 10 | 50.5 mm | — | sector-edge · numbers / edge · -0.192914 / 0.6 |
| 11 | 55.48 mm | — | passes the numbers, kept wider for the hands |
