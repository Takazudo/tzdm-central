# P143-Core · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

Triangle LFO to IN, UP to a bright voice, DOWN to a dark one. LEAN at the bottom makes rising notes come early and falling notes late. At the top it is the other way round. The rhythm swings and the notes stay the same. Send UP and DOWN to two voices. Ride LEAN, then widen HYST until the voices slow down.

Build Compact first at 6 HP. It saves 6 HP. Take Play if this move is the centre of the set. Two hands or a wide grip. HYST stands to the right of LEAN, the scale stands to the left.

## Try to reject the choice

Turn HYST while LEAN is held at the top and at the bottom. Reject if either hand has to let go.

[What the images show](../review.md#p143-core) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand. LEAN moves with the thumb while two fingers turn HYST directly above it.

Try LEAN with HYST. Closest two grips in mm: iIN / oOUT · 3.8 / 0.1.

IN → OUT → UP → DOWN. Cables hang straight down. They cover no control name and 24 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Two hands or a wide grip. HYST stands to the right of LEAN, the scale stands to the left.

Try LEAN with HYST. Closest two grips in mm: kHYST / sLEAN · 3.5 / 0.1.

IN → OUT → UP → DOWN. Cables hang straight down. They cover no control name and 36 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P143-Core.md) · [All 155 fitted parts](../../C29/P143-Core.csv) · [BOM](../../C29/P143-Core-bom.md)

Circuit digest `44bd1e4ceb8945d985ef35ca0b8b82d4f2858b1435710ba7f0440164d343b3fa`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sLEAN | faderLEAN | LEAN | Move the decision line between two neighbours | 6.5, 89.5 | 30.3, 46 |
| kHYST | dialHYST | HYST | Widen the band around the line | 9.2, 56 | 48.3, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11.5, 26 | 11, 28 |
| tMINOR | fronttMINOR.panel | MINOR · MINOR · MAJOR | Natural minor or major | 25.0, 42 | 11, 58 |
| iIN | jackIN | IN | Voltage that chooses the note | 24.6, 68.6 | 6.0, 106 |
| oOUT | jackOUT | OUT | The chosen note | 24.6, 82.4 | 22.2, 106 |
| oUP | jackUP | UP | One pulse for a step to a higher note | 24.6, 96.2 | 38.4, 106 |
| oDOWN | jackDOWN | DOWN | One pulse for a step to a lower note | 24.6, 110.0 | 54.6, 106 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kHYST / neighbour · 0.2 / 0.05 | iIN / neighbour · 1.0 / 0.05 |
| body | iIN / oOUT · 0.12 / 0.1 | iIN / support · 1.15 / 0.05 |
| column | iIN / oOUT · 13.8 / 13.68 | — |
| drape | iIN / kHYST · 8.897739 / 0.1 | oOUT / sLEAN · 37.977165 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11475 / 0.05 | tMINOR MINOR / tMINOR · 0.11475 / 0.05 |
| motion | kHYST / sLEAN · 9.098645 / 0.1 | kHYST / sLEAN · 8.65 / 0.1 |
| plug | iIN / oOUT · 3.8 / 0.1 | iIN / oOUT · 6.2 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / oOUT · 3.8 / 0.1 | kHYST / sLEAN · 3.5 / 0.1 |
| screw | sLEAN / M3-2 · 12.25 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 2.140386 / 0.6 | numbers / edge · 1.640386 / 0.6 |
| sector-label | numbers / kROOT ROOT · 2.595716 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / iIN · 34.839111 / 0.15 | numbers / iIN · 69.714603 / 0.15 |
| sector-screw | numbers / M3-1 · 12.337346 / 0.1 | numbers / M3-1 · 34.647029 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / kROOT · 1.734988 / 0.15 | numbers / kROOT · 1.734988 / 0.15 |
| sector-title | numbers / title · 8.59077 / 0.2 | numbers / title · 10.59077 / 0.2 |
| span | sLEAN / kHYST · 56.175288 / 0 | sLEAN / kHYST · 81.408423 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 41.4 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | adjacent · kHYST / neighbour · -4.4307 / 0.05 | — |
| 4 | 20.0 mm | adjacent · kHYST / neighbour · -2.8667 / 0.05 | — |
| 5 | 25.0 mm | adjacent · kHYST / neighbour · -1.3333 / 0.05 | — |
| 6 | 30.0 mm | — | column · iIN / oOUT · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iIN / oOUT · 0.0 / 13.68 |
| 8 | 40.3 mm | — | sector-edge · numbers / edge · -2.044414 / 0.6 |
| 9 | 45.32 mm | — | sector-edge · numbers / edge · -1.133214 / 0.6 |
| 10 | 50.5 mm | — | sector-edge · numbers / edge · -0.192914 / 0.6 |
| 11 | 55.48 mm | — | passes the numbers, kept wider for the hands |
