# P144-Core · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

Joystick, touch strip or slow random to IN, OUT to a lead voice, NEW to its envelope. Glide freely over the strip. Only the place where the hand rests becomes a note. Hold DWELL high and WIDTH low until the melody rests. Close both together to let it run.

Build Compact first at 6 HP. It saves 6 HP. Take Play if this move is the centre of the set. Two hands. DWELL left and WIDTH right are 45 mm apart, the scale stands between them.

## Try to reject the choice

Move both strokes in opposite directions. Reject if the fingers touch each other.

[What the images show](../review.md#p144-core) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand. Thumb and finger move DWELL and WIDTH together, 15.5 mm apart.

Try DWELL with WIDTH. Closest two grips in mm: iIN / oOUT · 0.373042 / 0.1.

IN → OUT → NEW. Cables hang straight down. They cover no control name and 53 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Two hands. DWELL left and WIDTH right are 45 mm apart, the scale stands between them.

Try DWELL with WIDTH. Closest two grips in mm: kROOT / sDWELL · 7.812609 / 0.1.

IN → OUT → NEW. Cables hang straight down. They cover no control name and 16 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P144-Core.md) · [All 152 fitted parts](../../C29/P144-Core.csv) · [BOM](../../C29/P144-Core-bom.md)

Circuit digest `1c28d8aeb468d956fe5ada8192603499a8a72effb1b39ed8b2c28da258635bb7`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sDWELL | faderDWELL | DWELL | Time that IN must stay near a new note | 7, 58 | 8, 46 |
| sWIDTH | faderWIDTH | WIDTH | Size of the catch zone around a note | 22.5, 58 | 52.6, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11, 25 | 30.3, 30 |
| tMINOR | fronttMINOR.panel | MINOR · MINOR · MAJOR | Natural minor or major | 25.0, 28 | 30.3, 60 |
| iIN | jackIN | IN | Voltage that chooses the note | 5.2, 110 | 6.0, 106 |
| oOUT | jackOUT | OUT | The chosen note | 15, 106.6 | 30.3, 106 |
| oNEW | jackNEW | NEW | One pulse when a new note is accepted | 24.8, 110 | 54.6, 106 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.2 / 0.05 | iIN / neighbour · 1.0 / 0.05 |
| body | iIN / oOUT · 0.3 / 0.1 | iIN / support · 1.15 / 0.05 |
| drape | oOUT / sWIDTH · 26.682927 / 0.1 | oOUT / tMINOR · 36.3 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11475 / 0.05 | tMINOR MINOR / tMINOR · 0.11475 / 0.05 |
| motion | kROOT / tMINOR · 6.6 / 0.1 | kROOT / sDWELL · 12.962609 / 0.1 |
| pitch | sDWELL / sWIDTH · 15.5 / 9.7 | sDWELL / sWIDTH · 44.6 / 9.7 |
| plug | iIN / oOUT · 0.373042 / 0.1 | iIN / oOUT · 14.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / oOUT · 0.373042 / 0.1 | kROOT / sDWELL · 7.812609 / 0.1 |
| screw | iIN / M3-2 · 7.5 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 1.640386 / 0.6 | numbers / edge · 20.59077 / 0.6 |
| sector-label | numbers / tMINOR MINOR · 1.778846 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / oOUT · 73.366367 / 0.15 | numbers / oOUT · 68.01004 / 0.15 |
| sector-screw | numbers / M3-1 · 11.54604 / 0.1 | numbers / M3-1 · 21.31375 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / kROOT · 1.734988 / 0.15 | numbers / kROOT · 1.734988 / 0.15 |
| sector-title | numbers / title · 7.59077 / 0.2 | numbers / title · 17.075225 / 0.2 |
| span | sDWELL / sWIDTH · 70.787429 / 0 | sDWELL / sWIDTH · 50.968435 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | column · iIN / oOUT · 3.4 / 13.68 | — |
| 4 | 20.0 mm | column · iIN / oOUT · 3.4 / 13.68 | — |
| 5 | 25.0 mm | column · iIN / oOUT · 3.4 / 13.68 | — |
| 6 | 30.0 mm | — | reach · kROOT / sDWELL · -3.434953 / 0.1 |
| 7 | 35.16 mm | — | reach · kROOT / sDWELL · -1.539881 / 0.1 |
| 8 | 40.3 mm | — | adjacent · iIN / neighbour · -1.0099 / 0.05 |
| 9 | 45.32 mm | — | adjacent · iIN / neighbour · -0.5129 / 0.05 |
| 10 | 50.5 mm | — | adjacent · iIN / neighbour · 0.0 / 0.05 |
| 11 | 55.48 mm | — | passes the numbers, kept wider for the hands |
