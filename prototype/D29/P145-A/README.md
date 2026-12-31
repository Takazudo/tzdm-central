# P145-A · 6 HP choice

**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**

As Core with DIV at 24 and SKIP at ODD, then DIV at 14. ODD drops every other tile, so two moods sit on one lever. Set 14 steps and change between ALL and ODD. The same knob position gives two related scales.

Build Compact first at 6 HP. It saves 6 HP. Take Play if this move is the centre of the set. Left hand turns DIV, right hand lifts STRETCH beside it at the same time.

## Try to reject the choice

Flip SKIP while the other hand holds DIV. Reject if DIV leaves its zone.

[What the images show](../review.md#p145-a) · [All fronts](../README.md) · [Signal paths, pairs and trials](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

One hand travels down. DIV at the top, FINE below it, STRETCH at the foot.

Try DIV with STRETCH. Closest two grips in mm: bFINE / tSKIP · 2.32024 / 0.1.

IN → D-CV → OUT → MOVE. Cables hang straight down. They cover no control name and 26 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 12 HP · 60.6 × 128.5 mm

Left hand turns DIV, right hand lifts STRETCH beside it at the same time.

Try DIV with STRETCH. Closest two grips in mm: bFINE / sSTRETCH · 2.6 / 0.1.

IN → D-CV → OUT → MOVE. Cables hang straight down. They cover no control name and 26 % of the module name at the foot.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same parts on both fronts

[Circuit](../../C29/P145-A.md) · [All 170 fitted parts](../../C29/P145-A.csv) · [BOM](../../C29/P145-A-bom.md)

Circuit digest `214b50ebe068732c52ba975b06583dc255182f64d3b7e3f026367b57cc7e0b45`. Positions are x, y in mm. States read up, then down.

| ID | Part | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| kDIV | dialDIV | DIV | Number of equal steps in the interval | 11.5, 26 | 14, 34 |
| sSTRETCH | faderSTRETCH | STRETCH | Widen the repeating interval | 6.5, 89.5 | 34.3, 46 |
| bFINE | dialFINE | FINE | Shift OUT after the choice | 9.2, 51 | 51.4, 34 |
| iIN | jackIN | IN | Voltage that chooses the note | 24.6, 68.6 | 6.0, 106 |
| iD-CV | jackD-CV | D-CV | Added to DIV | 24.6, 82.4 | 22.2, 106 |
| oOUT | jackOUT | OUT | The chosen note | 24.6, 96.2 | 38.4, 106 |
| oMOVE | jackMOVE | MOVE | One pulse when OUT has reached another note | 24.6, 110.0 | 54.6, 106 |
| tSKIP | fronttSKIP.panel | SKIP · ALL · ODD | Use every step or only the odd ones | 25.0, 47 | 14, 66 |

## Smallest distances

Actual / required in mm. Span is the reach left of 105 mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bFINE / neighbour · 0.2 / 0.05 | bFINE / neighbour · 0.2 / 0.05 |
| body | iD-CV / iIN · 0.12 / 0.1 | iIN / support · 1.15 / 0.05 |
| centre | bFINE / label mask · 8.0 / 0.05 | bFINE / label mask · 11.299587 / 0.05 |
| column | iD-CV / iIN · 13.8 / 13.68 | — |
| drape | iD-CV / sSTRETCH · 10.6 / 0.1 | iIN / tSKIP · 31.159527 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSKIP ALL / tSKIP SKIP · 0.6559 / 0.05 | tSKIP ALL / tSKIP SKIP · 0.6559 / 0.05 |
| legend | tSKIP ALL / tSKIP · 0.1725 / 0.05 | tSKIP ALL / tSKIP · 0.1725 / 0.05 |
| motion | bFINE / tSKIP · 8.42024 / 0.1 | bFINE / sSTRETCH · 7.75 / 0.1 |
| plug | iD-CV / iIN · 3.8 / 0.1 | iD-CV / iIN · 6.2 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bFINE / tSKIP · 2.32024 / 0.1 | bFINE / sSTRETCH · 2.6 / 0.1 |
| screw | sSTRETCH / M3-2 · 12.25 / 0.05 | iIN / M3-2 · 11.5 / 0.05 |
| sector-edge | numbers / edge · 2.048385 / 0.6 | numbers / edge · 4.548385 / 0.6 |
| sector-label | numbers / kDIV DIV · 2.328279 / 0.2 | numbers / kDIV DIV · 2.328279 / 0.2 |
| sector-lead | numbers / iIN · 34.185818 / 0.15 | numbers / iIN · 63.180614 / 0.15 |
| sector-screw | numbers / M3-1 · 12.174953 / 0.1 | numbers / M3-1 · 35.152945 / 0.1 |
| sector-spacing | kDIV.12 / kDIV.13 · 0.482653 / 0.2 | kDIV.12 / kDIV.13 · 0.482653 / 0.2 |
| sector-sweep | numbers / kDIV · 1.155397 / 0.15 | numbers / kDIV · 1.155397 / 0.15 |
| sector-title | numbers / title · 8.599112 / 0.2 | numbers / title · 16.599112 / 0.2 |
| span | kDIV / sSTRETCH · 26.091429 / 0 | kDIV / sSTRETCH · 71.019822 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 41.4 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The parts alone would fill 3 HP with no space between them. Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach the holes of a threaded strip, so no trial can pass there.

| HP | Width | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm | reach · bFINE / tSKIP · -5.611928 / 0.1 | — |
| 4 | 20.0 mm | reach · bFINE / tSKIP · -2.936264 / 0.1 | — |
| 5 | 25.0 mm | adjacent · bFINE / neighbour · -1.3333 / 0.05 | — |
| 6 | 30.0 mm | — | column · iD-CV / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm | — | column · iD-CV / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm | — | reach · bFINE / sSTRETCH · -3.1283 / 0.1 |
| 9 | 45.32 mm | — | adjacent · bFINE / neighbour · -2.1197 / 0.05 |
| 10 | 50.5 mm | — | adjacent · bFINE / neighbour · -1.3333 / 0.05 |
| 11 | 55.48 mm | — | adjacent · bFINE / neighbour · -0.5773 / 0.05 |
