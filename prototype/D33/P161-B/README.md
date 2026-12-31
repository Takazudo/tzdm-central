# P161-B · 6 HP or 9 HP

**On hold. Nothing was printed, cut, fitted or played.**

Ride PULL during a melody. HELD changes just before OUT, so no note slides.

Compact is the choice because it needs 6 HP instead of 9 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p161-b) · [Circuit](../../C33/P161-B.md) · [Parts list](../../C33/P161-B-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

DIV stands above PULL, because the grid is chosen once and the pull is ridden. One hand does both, one after the other. PITCH follows GATE and HELD stands just above OUT, so each pair of leads runs together.

Tightest pair of fingers in mm, found / needed: iGATE / kDIV 3.620726 / 0.1.

From the top: GATE → PITCH → CLK → RESET → WAIT → HELD → OUT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLK, PITCH, RESET, HELD, OUT, WAIT. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 9 HP, 45.32 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

DIV and PULL stand side by side at the same height, one for each hand. The grid can change while the pull is held. PITCH is at the left end of the input row and HELD is between WAIT and OUT.

Tightest pair of fingers in mm, found / needed: iCLK / iRESET 1.373 / 0.1.

From the top: WAIT → HELD → OUT → PITCH → GATE → CLK → RESET. Leads that hang straight down hide no control name or number and 62 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Follow PITCH to HELD and GATE to OUT with a finger on the full patch. Reject the front if one lead is taken for its neighbour.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iGATE | GATE | Start and length of a note | 5.4, 15.8 | 16.973, 110.0 |
| iCLK | CLK | Set the tempo with one rise per beat | 5.4, 56.18 | 28.347, 110.0 |
| iRESET | RESET | Forget what waits and call the next clock line 0 | 5.4, 69.96 | 39.72, 110.0 |
| sPULL | PULL | Apply this share of the wait to the next line | 20, 68 | 35.32, 42 |
| kDIV | DIV with 1/4, 1/2, 1, 2, 3, 4 around the dial | Choose how many lines fall in one clock | 19.4, 26.5 | 11.5, 26 |
| oOUT | OUT | Play the moved gate at its original length | 5.4, 111.3 | 34.033, 95.0 |
| oWAIT | WAIT | Show that a gate is waiting | 5.4, 83.74 | 11.287, 95.0 |
| iPITCH | PITCH | Pitch of the note, read 1 ms after its gate rises | 5.4, 42.4 | 5.6, 110.0 |
| oHELD | HELD | Pitch of the note now on OUT | 5.4, 97.52 | 22.66, 95.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | iPITCH / neighbour 0.6 / 0.05 |
| body | iCLK / iPITCH 0.1 / 0.1 | iPITCH / support 0.75 / 0.05 |
| column | iCLK / iPITCH 13.78 / 13.68 | iCLK / oHELD 15.0 / 13.68 |
| drape | iGATE / kDIV 3.0 / 0.1 | oOUT / sPULL 30.271932 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | kDIV DIV / iPITCH PITCH 1.429 / 0.05 | oWAIT WAIT / oHELD HELD 4.4406 / 0.05 |
| legend | kDIV DIV / kDIV 1.06 / 0.05 | oWAIT WAIT / oWAIT 0.6116 / 0.05 |
| motion | kDIV / sPULL 16.906856 / 0.1 | kDIV / sPULL 14.481804 / 0.1 |
| plug | iCLK / iPITCH 3.78 / 0.1 | iCLK / iRESET 1.373 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | iGATE / kDIV 3.620726 / 0.1 | iCLK / iRESET 1.373 / 0.1 |
| screw | oOUT / M3-2 6.2 / 0.05 | iPITCH / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 1.70449 / 0.6 | numbers / edge 1.07329 / 0.6 |
| sector-label | numbers / iPITCH PITCH 3.383007 / 0.2 | numbers / kDIV DIV 4.190733 / 0.2 |
| sector-lead | numbers / iGATE 1.57329 / 0.15 | numbers / oHELD 62.296999 / 0.15 |
| sector-screw | numbers / M3-1 11.592009 / 0.1 | numbers / M3-1 21.694104 / 0.1 |
| sector-spacing | kDIV.2 / kDIV.3 4.393012 / 0.2 | kDIV.2 / kDIV.3 4.393012 / 0.2 |
| sector-sweep | numbers / kDIV 0.334881 / 0.15 | numbers / kDIV 0.334881 / 0.15 |
| sector-title | numbers / title 9.688141 / 0.2 | numbers / title 9.092041 / 0.2 |
| span | sPULL / kDIV 48.246828 / 0 | sPULL / kDIV 65.706808 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.475 / 0 |
| support | jack shoulders 95.5 / 12 | jack shoulders 34.12 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | sector-edge: numbers / edge -3.63081 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 4 | sector-edge: numbers / edge -1.82881 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 5 | sector-lead: numbers / iGATE -0.76001 / 0.15 | column: iCLK / iGATE 0.0 / 13.68 |
| 6 | drawn above | column: iCLK / iGATE 0.0 / 13.68 |
| 7 | not needed | column: iCLK / iGATE 0.0 / 13.68 |
| 8 | not needed | sector-edge: numbers / edge -0.20051 / 0.6 |
