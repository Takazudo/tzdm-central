# P143-B · 7 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core with GLIDE near 60 ms on a bass line. Each step slides and lands on the beat. UP and DOWN still mark the moment of the decision. Ride LEAN and open GLIDE for the long notes only. Bring it back before the next run.

Build Compact first at 7 HP. It saves 5 HP. Take Play if this move is the centre of the set. Two hands or a wide grip. HYST stands to the right of LEAN, the scale stands to the left.

## Try to reject the choice

Change from HYST to GLIDE five times without looking. Reject if the wrong dial moves.

[What the images show](../review.md#p143-b) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 7 HP · 35.16 × 128.5 mm

One hand. LEAN moves with the thumb while two fingers turn HYST directly above it.

Try LEAN with HYST, LEAN with GLIDE. Closest two grips in mm: kGLIDE / kHYST · 1.516598 / 0.1.

IN → OUT → UP → DOWN. Cables hang straight down. They cover no control name and 22 % of the module name at the foot.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Two hands or a wide grip. HYST stands to the right of LEAN, the scale stands to the left.

Try LEAN with HYST, LEAN with GLIDE. Closest two grips in mm: kHYST / sLEAN · 3.5 / 0.1.

IN → OUT → UP → DOWN. Cables hang straight down. They cover no control name and 26 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P143-B.md) · [All 162 fitted parts](../../C29/P143-B.csv) · [BOM](../../C29/P143-B-bom.md)

Circuit digest `68250893e44bb64cc413aca96fc3494866e8b57ac1c494f324d630d23c7db83c`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sLEAN | faderLEAN | LEAN | Move the decision line between two neighbours | 6.5, 89.5 | 30.3, 46 |
| kHYST | dialHYST | HYST | Widen the band around the line | 9.2, 56 | 48.3, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11.5, 26 | 11, 28 |
| tMINOR | fronttMINOR.panel | MINOR · MINOR · MAJOR | Natural minor or major | 29.76, 27 | 11, 58 |
| iIN | jackIN | IN | Voltage that chooses the note | 29.76, 68.6 | 6.0, 106 |
| oOUT | jackOUT | OUT | The chosen note | 29.76, 82.4 | 22.2, 106 |
| oUP | jackUP | UP | One pulse for a step to a higher note | 29.76, 96.2 | 38.4, 106 |
| oDOWN | jackDOWN | DOWN | One pulse for a step to a lower note | 29.76, 110.0 | 54.6, 106 |
| kGLIDE | dialGLIDE | GLIDE | Time of every move, the same for all sizes | 25.96, 46 | 48.3, 74 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kGLIDE / neighbour · 0.2 / 0.05 | iIN / neighbour · 1.0 / 0.05 |
| body | iIN / oOUT · 0.12 / 0.1 | iIN / support · 1.15 / 0.05 |
| column | iIN / oOUT · 13.8 / 13.68 | — |
| drape | iIN / kGLIDE · 11.917242 / 0.1 | kGLIDE / oDOWN · 21.614261 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11475 / 0.05 | tMINOR MINOR / tMINOR · 0.11475 / 0.05 |
| motion | kGLIDE / kHYST · 7.516598 / 0.1 | kHYST / sLEAN · 8.65 / 0.1 |
| plug | iIN / oOUT · 3.8 / 0.1 | iIN / oOUT · 6.2 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGLIDE / kHYST · 1.516598 / 0.1 | kHYST / sLEAN · 3.5 / 0.1 |
| screw | sLEAN / M3-2 · 12.25 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 2.140386 / 0.6 | numbers / edge · 1.640386 / 0.6 |
| sector-label | numbers / kROOT ROOT · 2.595716 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / iIN · 36.012264 / 0.15 | numbers / iIN · 69.714603 / 0.15 |
| sector-screw | numbers / M3-1 · 14.280156 / 0.1 | numbers / M3-1 · 34.647029 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / kROOT · 1.734988 / 0.15 | numbers / kROOT · 1.734988 / 0.15 |
| sector-title | numbers / title · 8.59077 / 0.2 | numbers / title · 10.59077 / 0.2 |
| span | sLEAN / kGLIDE · 43.110953 / 0 | sLEAN / kGLIDE · 58.153842 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 41.4 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | reach · kROOT / tMINOR · -5.7618 / 0.1 | — |
| 4 | 20.0 mm | reach · kGLIDE / kHYST · -4.183722 / 0.1 | — |
| 5 | 25.0 mm | reach · kGLIDE / kHYST · -2.443172 / 0.1 | — |
| 6 | 30.0 mm | adjacent · kGLIDE / neighbour · -1.1502 / 0.05 | column · iIN / oOUT · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iIN / oOUT · 0.0 / 13.68 |
| 8 | 40.3 mm | — | sector-edge · numbers / edge · -2.044414 / 0.6 |
| 9 | 45.32 mm | — | sector-edge · numbers / edge · -1.133214 / 0.6 |
| 10 | 50.5 mm | — | sector-edge · numbers / edge · -0.192914 / 0.6 |
| 11 | 55.48 mm | — | passes the numbers, kept wider for the hands |
