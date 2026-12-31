# P162-Core · 6 HP or 10 HP

**On hold. Nothing was printed, cut, fitted or played.**

Sweep SWING over four bars and shorten WIDTH at the hard end, so the late steps stay short.

Compact is the choice because it needs 6 HP instead of 10 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p162-core) · [Circuit](../../C33/P162-Core.md) · [Parts list](../../C33/P162-Core-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

SWING is on top. DIV and WIDTH hang below it under the wrist, in the order in which a groove is set up.

Tightest pair of fingers in mm, found / needed: kWIDTH / oGRID 2.552945 / 0.1.

From the top: HIT → CLK → RESET → GRID → OUT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLK, RESET, GRID, OUT. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 10 HP, 50.5 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

SWING is in the middle with DIV on its left and WIDTH on its right. Each hand has a dial and either thumb can ride the fader.

Tightest pair of fingers in mm, found / needed: kDIV / sSWING 0.15 / 0.1.

From the top: GRID → OUT → HIT → CLK → RESET. Leads that hang straight down hide no control name or number and 43 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Sweep SWING from end to end with one hand and turn DIV with the other. Reject the front if a knuckle turns the dial.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iHIT | HIT | Ask for a trigger on the next line | 5.4, 17 | 6.2, 110.0 |
| iCLK | CLK | Set the tempo with one rise per beat | 5.4, 32 | 25.25, 110.0 |
| iRESET | RESET | Drop a waiting hit and call the next clock line 0 | 5.4, 47 | 44.3, 110.0 |
| sSWING | SWING | Move every second line later | 20, 37 | 25.25, 40 |
| kDIV | DIV with 1, 2, 4, 8 around the dial | Choose how many lines fall in one clock | 19.6, 74 | 10.6, 40 |
| kWIDTH | WIDTH | Set how long OUT stays high | 20.4, 101 | 39.9, 40 |
| oOUT | OUT | Fire once for all hits that waited for this line | 5.4, 110 | 34.775, 95.0 |
| oGRID | GRID | Tick on every swung line | 5.4, 94 | 15.725, 95.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | iHIT / neighbour 1.2 / 0.05 |
| body | iCLK / support 0.55 / 0.05 | iCLK / oGRID 1.32 / 0.1 |
| column | iCLK / iHIT 15.0 / 13.68 | none |
| drape | iCLK / kDIV 3.2 / 0.1 | oGRID / sSWING 33.375275 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | oOUT OUT / kWIDTH WIDTH 3.6164 / 0.05 | sSWING SWING / kDIV DIV 11.2304 / 0.05 |
| legend | kWIDTH WIDTH / kWIDTH 0.976 / 0.05 | oOUT OUT / oOUT 0.6404 / 0.05 |
| motion | kDIV / sSWING 12.403678 / 0.1 | kDIV / sSWING 5.3 / 0.1 |
| plug | iCLK / iHIT 5.0 / 0.1 | iCLK / oGRID 7.76867 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | kWIDTH / oGRID 2.552945 / 0.1 | kDIV / sSWING 0.15 / 0.1 |
| screw | oOUT / M3-2 7.5 / 0.05 | iHIT / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 1.320549 / 0.6 | numbers / edge 1.700549 / 0.6 |
| sector-label | numbers / kDIV DIV 6.907855 / 0.2 | numbers / kDIV DIV 6.907855 / 0.2 |
| sector-lead | numbers / iCLK 3.300549 / 0.15 | numbers / oGRID 49.961816 / 0.15 |
| sector-screw | numbers / M3-2 45.416478 / 0.1 | numbers / M3-1 35.102588 / 0.1 |
| sector-spacing | kDIV.1 / kDIV.2 8.066416 / 0.2 | kDIV.1 / kDIV.2 8.066416 / 0.2 |
| sector-sweep | numbers / kDIV 1.669988 / 0.15 | numbers / kDIV 1.669988 / 0.15 |
| sector-title | numbers / title 46.845294 / 0.2 | numbers / title 23.95882 / 0.2 |
| span | sSWING / kWIDTH 25.748991 / 0 | sSWING / kWIDTH 83.853251 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.525 / 0 |
| support | jack shoulders 93.0 / 12 | jack shoulders 38.1 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | sector-edge: numbers / edge -3.914151 / 0.6 | column: iCLK / iHIT 0.0 / 13.68 |
| 4 | legend: oOUT OUT / kWIDTH -3.35489 / 0.05 | column: iCLK / iHIT 0.0 / 13.68 |
| 5 | legend: oOUT OUT / kWIDTH -1.112812 / 0.05 | column: iCLK / iHIT 0.0 / 13.68 |
| 6 | drawn above | reach: kDIV / sSWING -5.797 / 0.1 |
| 7 | not needed | reach: kDIV / sSWING -4.3001 / 0.1 |
| 8 | not needed | reach: kDIV / sSWING -2.809 / 0.1 |
| 9 | not needed | reach: kDIV / sSWING -1.3527 / 0.1 |
