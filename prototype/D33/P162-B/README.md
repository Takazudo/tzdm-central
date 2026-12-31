# P162-B · 6 HP or 10 HP

**On hold. Nothing was printed, cut, fitted or played.**

Play early on purpose, then flip LATE down and listen for MISS when a hit comes too late.

Compact is the choice because it needs 6 HP instead of 10 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p162-b) · [Circuit](../../C33/P162-B.md) · [Parts list](../../C33/P162-B-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

SWING is on top. DIV and WIDTH hang below it under the wrist, in the order in which a groove is set up. LATE is directly under SWING. MISS is the fourth jack, next to the switch that makes it work.

Tightest pair of fingers in mm, found / needed: kDIV / tLATE 1.105478 / 0.1.

From the top: HIT → CLK → RESET → MISS → GRID → OUT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLK, RESET, GRID, MISS, OUT. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 10 HP, 50.5 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

SWING is in the middle with DIV on its left and WIDTH on its right. Each hand has a dial and either thumb can ride the fader. LATE is under DIV. MISS takes the upper place beside OUT and GRID moves to the end of the lower row.

Tightest pair of fingers in mm, found / needed: kDIV / sSWING 0.15 / 0.1.

From the top: MISS → OUT → HIT → CLK → RESET → GRID. Leads that hang straight down hide no control name or number and 64 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Flip LATE between two beats at 120 BPM while SWING stays in place. Reject the front if the fader is touched.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iHIT | HIT | Ask for a trigger on the next line | 5.4, 17 | 6.2, 110.0 |
| iCLK | CLK | Set the tempo with one rise per beat | 5.4, 31 | 18.9, 110.0 |
| iRESET | RESET | Drop a waiting hit and call the next clock line 0 | 5.4, 45 | 31.6, 110.0 |
| sSWING | SWING | Move every second line later | 20, 33 | 25.25, 40 |
| kDIV | DIV with 1, 2, 4, 8 around the dial | Choose how many lines fall in one clock | 19.6, 82.8 | 10.6, 40 |
| kWIDTH | WIDTH | Set how long OUT stays high | 20.4, 103.5 | 39.9, 40 |
| oOUT | OUT | Fire once for all hits that waited for this line | 5.4, 111.3 | 37.95, 95.0 |
| oGRID | GRID | Tick on every swung line | 5.4, 97.4 | 44.3, 110.0 |
| tLATE | LATE / LATE / DROP | Send a late hit to the next line, or drop it | 20, 65 | 10.6, 68 |
| oMISS | MISS | Fire when a late hit is dropped | 5.4, 59 | 25.25, 95.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | iHIT / neighbour 1.2 / 0.05 |
| body | oGRID / oOUT 0.22 / 0.1 | iCLK / oMISS 1.32 / 0.1 |
| column | oGRID / oOUT 13.9 / 13.68 | iCLK / oMISS 15.0 / 13.68 |
| drape | iCLK / kDIV 3.2 / 0.1 | oMISS / tLATE 21.447495 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | tLATE LATE / tLATE LATE 0.6999 / 0.05 | tLATE LATE / tLATE LATE 0.6999 / 0.05 |
| legend | tLATE LATE / tLATE 0.1725 / 0.05 | tLATE LATE / tLATE 0.1725 / 0.05 |
| motion | kDIV / tLATE 7.205478 / 0.1 | kDIV / sSWING 5.3 / 0.1 |
| plug | oGRID / oOUT 3.9 / 0.1 | iCLK / iHIT 2.7 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | kDIV / tLATE 1.105478 / 0.1 | kDIV / sSWING 0.15 / 0.1 |
| screw | oOUT / M3-2 6.2 / 0.05 | iHIT / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 1.320549 / 0.6 | numbers / edge 1.700549 / 0.6 |
| sector-label | numbers / oGRID GRID 4.115637 / 0.2 | numbers / kDIV DIV 6.907855 / 0.2 |
| sector-lead | numbers / iCLK 3.300549 / 0.15 | numbers / oMISS 50.220201 / 0.15 |
| sector-screw | numbers / M3-2 36.621174 / 0.1 | numbers / M3-1 35.102588 / 0.1 |
| sector-spacing | kDIV.1 / kDIV.2 8.066416 / 0.2 | kDIV.1 / kDIV.2 8.066416 / 0.2 |
| sector-sweep | numbers / kDIV 1.669988 / 0.15 | numbers / kDIV 1.669988 / 0.15 |
| sector-title | numbers / title 37.658681 / 0.2 | numbers / title 23.95882 / 0.2 |
| span | sSWING / kWIDTH 19.249067 / 0 | sSWING / tLATE 56.294507 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.525 / 0 |
| support | jack shoulders 94.3 / 12 | jack shoulders 38.1 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | legend: oOUT OUT / kWIDTH -5.6284 / 0.05 | column: iCLK / iHIT 0.0 / 13.68 |
| 4 | legend: oOUT OUT / kWIDTH -3.840193 / 0.05 | column: iCLK / iHIT 0.0 / 13.68 |
| 5 | legend: oOUT OUT / kWIDTH -1.357504 / 0.05 | column: iCLK / iHIT 0.0 / 13.68 |
| 6 | drawn above | column: iCLK / iHIT 0.0 / 13.68 |
| 7 | not needed | column: iCLK / iHIT 0.0 / 13.68 |
| 8 | not needed | reach: kDIV / sSWING -2.809 / 0.1 |
| 9 | not needed | reach: kDIV / sSWING -1.3527 / 0.1 |
