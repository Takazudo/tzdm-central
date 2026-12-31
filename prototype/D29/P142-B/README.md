# P142-B · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core with ERROR into the pitch of a second, slightly lower oscillator or into a filter. The thinner the scale, the larger ERROR gets. FINE tunes OUT to a sample or an old synth. Lift SPARSE and listen to ERROR on a filter. The filter moves more as the scale gets thinner.

Build Compact first at 6 HP. It saves 6 HP. Take Play if this move is the centre of the set. Two hands. The right hand stays on SPARSE, the left hand prepares ROOT.

## Try to reject the choice

Turn FINE while SPARSE is held. Reject if SPARSE moves by a zone.

[What the images show](../review.md#p142-b) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand. The thumb rides SPARSE, the same hand moves up to ROOT between two phrases.

Try SPARSE with ROOT, SPARSE with FINE. Closest two grips in mm: bFINE / iIN · 1.764834 / 0.1.

IN → S-CV → OUT → MOVE → ERROR. Cables hang straight down. They cover no control name and 25 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Two hands. The right hand stays on SPARSE, the left hand prepares ROOT.

Try SPARSE with ROOT, SPARSE with FINE. Closest two grips in mm: iIN / iS-CV · 2.15 / 0.1.

IN → S-CV → OUT → MOVE → ERROR. Cables hang straight down. They cover no control name and 46 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P142-B.md) · [All 169 fitted parts](../../C29/P142-B.csv) · [BOM](../../C29/P142-B-bom.md)

Circuit digest `ba81a5f8d0fcb100c10c93e586de4d7d3153a7af259f33e5bb9cc03abef642dc`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| sSPARSE | faderSPARSE | SPARSE | Take notes away in a fixed order | 6.5, 87 | 34.3, 46 |
| kROOT | dialROOT | ROOT | Name of the first note of the scale | 11.5, 26 | 13, 32 |
| iIN | jackIN | IN | Voltage that chooses the note | 24.6, 54.8 | 6.0, 106 |
| iS-CV | jackS-CV | S-CV | Added to SPARSE | 24.6, 68.6 | 18.15, 106 |
| oOUT | jackOUT | OUT | The chosen note | 24.6, 82.4 | 30.3, 106 |
| oMOVE | jackMOVE | MOVE | One pulse when OUT has reached another note | 24.6, 96.2 | 42.45, 106 |
| oERROR | jackERROR | ERROR | OUT minus IN, FINE included | 24.6, 110.0 | 54.6, 106 |
| bFINE | dialFINE | FINE | Shift OUT after the choice | 9.3, 51 | 51.4, 46 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bFINE / neighbour · 0.3 / 0.05 | bFINE / neighbour · 0.2 / 0.05 |
| body | iIN / iS-CV · 0.12 / 0.1 | iIN / support · 1.15 / 0.05 |
| centre | bFINE / label mask · 8.0 / 0.05 | bFINE / label mask · 11.299587 / 0.05 |
| column | iIN / iS-CV · 13.8 / 13.68 | — |
| drape | bFINE / iIN · 4.764834 / 0.1 | oOUT / sSPARSE · 37.428415 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bFINE + / bFINE FINE · 1.7256 / 0.05 | bFINE + / bFINE FINE · 1.7256 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iS-CV S-CV / iS-CV · 0.6044 / 0.05 |
| motion | bFINE / sSPARSE · 11.588063 / 0.1 | bFINE / sSPARSE · 7.75 / 0.1 |
| plug | iIN / iS-CV · 3.8 / 0.1 | iIN / iS-CV · 2.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bFINE / iIN · 1.764834 / 0.1 | iIN / iS-CV · 2.15 / 0.1 |
| screw | kROOT / M3-1 · 12.631367 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 2.140386 / 0.6 | numbers / edge · 3.640386 / 0.6 |
| sector-label | numbers / oERROR ERROR · 2.27 / 0.2 | numbers / kROOT ROOT · 2.595716 / 0.2 |
| sector-lead | numbers / iIN · 9.2672 / 0.15 | numbers / oMOVE · 44.678588 / 0.15 |
| sector-screw | numbers / M3-1 · 12.337346 / 0.1 | numbers / M3-1 · 28.871935 / 0.1 |
| sector-spacing | kROOT.5 / kROOT.6 · 2.19339 / 0.2 | kROOT.5 / kROOT.6 · 2.19339 / 0.2 |
| sector-sweep | numbers / sSPARSE · 0.598 / 0.15 | numbers / sSPARSE · 0.598 / 0.15 |
| sector-title | numbers / title · 8.59077 / 0.2 | numbers / title · 14.59077 / 0.2 |
| span | sSPARSE / kROOT · 28.586241 / 0 | sSPARSE / kROOT · 68.816406 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 55.2 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | reach · bFINE / iIN · -5.503836 / 0.1 | — |
| 4 | 20.0 mm | reach · bFINE / iIN · -3.115148 / 0.1 | — |
| 5 | 25.0 mm | adjacent · bFINE / neighbour · -1.25 / 0.05 | — |
| 6 | 30.0 mm | — | column · iIN / iS-CV · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iIN / iS-CV · 0.0 / 13.68 |
| 8 | 40.3 mm | — | column · iIN / iS-CV · 0.0 / 13.68 |
| 9 | 45.32 mm | — | column · iIN / iS-CV · 0.0 / 13.68 |
| 10 | 50.5 mm | — | adjacent · bFINE / neighbour · -1.3333 / 0.05 |
| 11 | 55.48 mm | — | adjacent · bFINE / neighbour · -0.5773 / 0.05 |
