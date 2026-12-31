# P161-A · 6 HP or 8 HP

**On hold. Nothing was printed, cut, fitted or played.**

Leave PULL at the top and flip DROP down to KEEP one bar before the fill. Saved gates leave line by line after the flip.

Compact is the choice because it needs 6 HP instead of 8 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p161-a) · [Circuit](../../C33/P161-A.md) · [Parts list](../../C33/P161-A-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

DIV stands above PULL, because the grid is chosen once and the pull is ridden. One hand does both, one after the other. DROP is below PULL, where the thumb lands after a pull.

Tightest pair of fingers in mm, found / needed: iGATE / kDIV 3.620726 / 0.1.

From the top: GATE → CLK → RESET → WAIT → OUT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLK, RESET, OUT, WAIT. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 8 HP, 40.3 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

DIV and PULL stand side by side at the same height, one for each hand. The grid can change while the pull is held. DROP is below DIV, away from the fader hand.

Tightest pair of fingers in mm, found / needed: iCLK / iGATE 3.95 / 0.1.

From the top: WAIT → OUT → GATE → CLK → RESET. Leads that hang straight down hide no control name or number and 50 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Flip DROP ten times without looking while PULL stays at the top. Reject the front if the fader slips below full pull once.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iGATE | GATE | Start and length of a note | 5.4, 15.8 | 6.2, 110.0 |
| iCLK | CLK | Set the tempo with one rise per beat | 5.4, 43.5 | 20.15, 110.0 |
| iRESET | RESET | Forget what waits and call the next clock line 0 | 5.4, 58.5 | 34.1, 110.0 |
| sPULL | PULL | Apply this share of the wait to the next line | 20, 65 | 30.3, 42 |
| kDIV | DIV with 1/4, 1/2, 1, 2, 3, 4 around the dial | Choose how many lines fall in one clock | 19.4, 26.5 | 11.5, 26 |
| oOUT | OUT | Play the moved gate at its original length | 5.4, 109 | 27.125, 95.0 |
| oWAIT | WAIT | Show that a gate is waiting | 5.4, 92 | 13.175, 95.0 |
| tDROP | DROP / DROP / KEEP | Ignore a second gate, or queue it for the following line | 20, 98 | 13, 58 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | iGATE / neighbour 1.2 / 0.05 |
| body | iGATE / support 0.15 / 0.05 | iCLK / oOUT 1.32 / 0.1 |
| column | iCLK / iRESET 15.0 / 13.68 | iCLK / oOUT 15.0 / 13.68 |
| drape | iGATE / kDIV 3.0 / 0.1 | oWAIT / tDROP 27.300453 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | tDROP DROP / tDROP DROP 0.7021 / 0.05 | tDROP DROP / tDROP DROP 0.7021 / 0.05 |
| legend | tDROP DROP / tDROP 0.1362 / 0.05 | tDROP DROP / tDROP 0.1362 / 0.05 |
| motion | sPULL / tDROP 9.8 / 0.1 | kDIV / sPULL 9.464954 / 0.1 |
| plug | iCLK / iRESET 5.0 / 0.1 | iCLK / iGATE 3.95 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | iGATE / kDIV 3.620726 / 0.1 | iCLK / iGATE 3.95 / 0.1 |
| screw | oOUT / M3-2 8.5 / 0.05 | iGATE / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 1.70449 / 0.6 | numbers / edge 1.07329 / 0.6 |
| sector-label | numbers / kDIV DIV 4.190733 / 0.2 | numbers / kDIV DIV 4.190733 / 0.2 |
| sector-lead | numbers / iGATE 1.57329 / 0.15 | numbers / oWAIT 62.531026 / 0.15 |
| sector-screw | numbers / M3-1 11.592009 / 0.1 | numbers / M3-1 17.818861 / 0.1 |
| sector-spacing | kDIV.2 / kDIV.3 4.393012 / 0.2 | kDIV.2 / kDIV.3 4.393012 / 0.2 |
| sector-sweep | numbers / kDIV 0.334881 / 0.15 | numbers / kDIV 0.334881 / 0.15 |
| sector-title | numbers / title 9.688141 / 0.2 | numbers / title 9.092041 / 0.2 |
| span | sPULL / kDIV 51.246651 / 0 | sPULL / tDROP 66.45013 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.505 / 0 |
| support | jack shoulders 93.2 / 12 | jack shoulders 27.9 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | sector-edge: numbers / edge -3.63081 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 4 | sector-edge: numbers / edge -1.82881 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 5 | sector-lead: numbers / iGATE -0.76001 / 0.15 | column: iCLK / iGATE 0.0 / 13.68 |
| 6 | drawn above | sector-edge: numbers / edge -1.86591 / 0.6 |
| 7 | not needed | sector-edge: numbers / edge -0.39341 / 0.6 |
