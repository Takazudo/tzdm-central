# P144-B · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core with an envelope follower or a pedal to D-CV. Loud playing makes the module patient, soft playing lets every note through. Patch an envelope to D-CV so that the melody rests at the start of each phrase.

Build Compact first at 6 HP. It saves 6 HP. Take Play if this move is the centre of the set. Two hands. DWELL left and WIDTH right are 45 mm apart, the scale stands between them.

## Try to reject the choice

Follow the cable of D-CV with the other hand on both strokes. Reject if it pulls on another plug.

[What the images show](../review.md#p144-b) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand. Thumb and finger move DWELL and WIDTH together, 15.5 mm apart.

Try DWELL with WIDTH. Closest two grips in mm: iIN / oOUT · 0.373042 / 0.1.

IN → OUT → NEW → D-CV. Cables hang straight down. They cover no control name and 52 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Two hands. DWELL left and WIDTH right are 45 mm apart, the scale stands between them.

Try DWELL with WIDTH. Closest two grips in mm: iD-CV / iIN · 6.2 / 0.1.

IN → D-CV → OUT → NEW. Cables hang straight down. They cover no control name and 28 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P144-B.md) · [All 164 fitted parts](../../C29/P144-B.csv) · [BOM](../../C29/P144-B-bom.md)

Circuit digest `ac5858958bb1be1d86cfd53ba1bfb2a1b94f940bf70d8f4995335e8966d42ddf`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sDWELL | faderDWELL | DWELL | Time that IN must stay near a new note | 7, 58 | 8, 46 |
| sWIDTH | faderWIDTH | WIDTH | Size of the catch zone around a note | 22.5, 58 | 52.6, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11, 25 | 30.3, 30 |
| tMINOR | fronttMINOR.panel | MINOR · MINOR · MAJOR | Natural minor or major | 25.0, 28 | 30.3, 60 |
| iIN | jackIN | IN | Voltage that chooses the note | 5.2, 110 | 6.0, 106 |
| oOUT | jackOUT | OUT | The chosen note | 15, 106.6 | 38.4, 106 |
| oNEW | jackNEW | NEW | One pulse when a new note is accepted | 24.8, 110 | 54.6, 106 |
| iD-CV | jackD-CV | D-CV | Added to DWELL | 9.9, 91 | 22.2, 106 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.2 / 0.05 | iIN / neighbour · 1.0 / 0.05 |
| body | iIN / oOUT · 0.3 / 0.1 | iIN / support · 1.15 / 0.05 |
| column | iD-CV / oOUT · 15.6 / 13.68 | — |
| drape | iD-CV / sDWELL · 10.485341 / 0.1 | iD-CV / tMINOR · 37.059729 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 | tMINOR MINOR / tMINOR MINOR · 0.64475 / 0.05 |
| legend | tMINOR MINOR / tMINOR · 0.11475 / 0.05 | tMINOR MINOR / tMINOR · 0.11475 / 0.05 |
| motion | kROOT / tMINOR · 6.6 / 0.1 | kROOT / sDWELL · 12.962609 / 0.1 |
| pitch | sDWELL / sWIDTH · 15.5 / 9.7 | sDWELL / sWIDTH · 44.6 / 9.7 |
| plug | iIN / oOUT · 0.373042 / 0.1 | iD-CV / iIN · 6.2 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / oOUT · 0.373042 / 0.1 | iD-CV / iIN · 6.2 / 0.1 |
| screw | iIN / M3-2 · 7.5 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 1.640386 / 0.6 | numbers / edge · 20.59077 / 0.6 |
| sector-label | numbers / tMINOR MINOR · 1.778846 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / iD-CV · 57.951107 / 0.15 | numbers / iD-CV · 67.708567 / 0.15 |
| sector-screw | numbers / M3-1 · 11.54604 / 0.1 | numbers / M3-1 · 21.31375 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / kROOT · 1.734988 / 0.15 | numbers / kROOT · 1.734988 / 0.15 |
| sector-title | numbers / title · 7.59077 / 0.2 | numbers / title · 17.075225 / 0.2 |
| span | sDWELL / sWIDTH · 70.787429 / 0 | sDWELL / sWIDTH · 50.968435 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 24.1456 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | column · iIN / oOUT · 3.4 / 13.68 | — |
| 4 | 20.0 mm | column · iIN / oOUT · 3.4 / 13.68 | — |
| 5 | 25.0 mm | column · iIN / oOUT · 3.4 / 13.68 | — |
| 6 | 30.0 mm | — | column · iD-CV / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iD-CV / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm | — | adjacent · iIN / neighbour · -1.0099 / 0.05 |
| 9 | 45.32 mm | — | adjacent · iIN / neighbour · -0.5129 / 0.05 |
| 10 | 50.5 mm | — | adjacent · iIN / neighbour · 0.0 / 0.05 |
| 11 | 55.48 mm | — | passes the numbers, kept wider for the hands |
