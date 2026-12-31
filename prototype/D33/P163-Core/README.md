# P163-Core · 6 HP or 9 HP

**On hold. Nothing was printed, cut, fitted or played.**

Tap one bar, then raise TIGHT slowly and stop at the first point where it sounds stiff.

Compact is the choice because it needs 6 HP instead of 9 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p163-core) · [Circuit](../../C33/P163-Core.md) · [Parts list](../../C33/P163-Core-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

TIGHT is beside the four input leads, BARS below it beside the outputs. The lane reads feel first, form second.

Tightest pair of fingers in mm, found / needed: iCLEAR / iCLK 4.0 / 0.1.

From the top: HIT → CLEAR → CLK → RESET → DOWN → PLAY. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLEAR, CLK, RESET, DOWN, PLAY. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 9 HP, 45.32 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

TIGHT is alone at the left edge for the left hand. BARS stands clear at the right, so the next loop length can be set during the take.

Tightest pair of fingers in mm, found / needed: iCLEAR / iHIT 0.973 / 0.1.

From the top: DOWN → PLAY → HIT → CLEAR → CLK → RESET. Leads that hang straight down hide no control name or number and 67 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Unplug and replug HIT while a loop plays. Reject the front if the hand catches CLEAR and the loop is lost.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iHIT | HIT | Play and record until the loop has its length | 5.4, 16.5 | 6.2, 110.0 |
| iCLK | CLK | Count sixteenths, 16 to a bar | 5.4, 45 | 28.147, 110.0 |
| iRESET | RESET | Restart the loop at its first line, keep the hits | 5.4, 59 | 39.12, 110.0 |
| iCLEAR | CLEAR | Empty the loop. The next hit opens a new recording | 5.4, 31 | 17.173, 110.0 |
| sTIGHT | TIGHT | Move playback from the recorded place to the nearest line | 20, 40 | 11, 44 |
| kBARS | BARS with 1, 2, 3, 4 around the dial | Choose the loop length for the next pass | 19.8, 92 | 32.32, 50 |
| oPLAY | PLAY | Fire for live hits and for recorded hits | 5.4, 110 | 33.633, 95.0 |
| oDOWN | DOWN | Fire on the first line of the loop | 5.4, 78 | 22.66, 95.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLEAR / neighbour 0.4 / 0.05 | iHIT / neighbour 1.2 / 0.05 |
| body | iCLEAR / iCLK 0.32 / 0.1 | iCLEAR / oDOWN 1.32 / 0.1 |
| column | iCLEAR / iCLK 14.0 / 13.68 | iCLEAR / oDOWN 15.0 / 13.68 |
| drape | iCLEAR / kBARS 3.4 / 0.1 | oDOWN / sTIGHT 30.103432 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | oPLAY PLAY / kBARS BARS 1.7798 / 0.05 | oPLAY PLAY / oDOWN DOWN 3.4574 / 0.05 |
| legend | kBARS BARS / kBARS 0.9544 / 0.05 | oDOWN DOWN / oDOWN 0.6116 / 0.05 |
| motion | kBARS / sTIGHT 27.400544 / 0.1 | kBARS / sTIGHT 11.97 / 0.1 |
| plug | iCLEAR / iCLK 4.0 / 0.1 | iCLEAR / iHIT 0.973 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | iCLEAR / iCLK 4.0 / 0.1 | iCLEAR / iHIT 0.973 / 0.1 |
| screw | oPLAY / M3-2 7.5 / 0.05 | iHIT / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 1.011349 / 0.6 | numbers / edge 3.811349 / 0.6 |
| sector-label | numbers / kBARS BARS 6.147026 / 0.2 | numbers / kBARS BARS 6.147026 / 0.2 |
| sector-lead | numbers / iCLEAR 3.500549 / 0.15 | numbers / oDOWN 39.911828 / 0.15 |
| sector-screw | numbers / M3-2 27.439048 / 0.1 | numbers / M3-1 35.96122 / 0.1 |
| sector-spacing | kBARS.1 / kBARS.2 8.066416 / 0.2 | kBARS.1 / kBARS.2 8.066416 / 0.2 |
| sector-sweep | numbers / kBARS 1.669988 / 0.15 | numbers / kBARS 1.669988 / 0.15 |
| sector-title | numbers / title 28.877465 / 0.2 | numbers / title 36.087648 / 0.2 |
| span | sTIGHT / kBARS 37.749703 / 0 | sTIGHT / kBARS 74.898424 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.475 / 0 |
| support | jack shoulders 93.5 / 12 | jack shoulders 32.92 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | sector-edge: numbers / edge -4.122651 / 0.6 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 4 | sector-edge: numbers / edge -2.388651 / 0.6 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 5 | sector-edge: numbers / edge -0.688651 / 0.6 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 6 | drawn above | column: iCLEAR / iCLK 0.0 / 13.68 |
| 7 | not needed | column: iCLEAR / iCLK 0.0 / 13.68 |
| 8 | not needed | plug: oDOWN / oPLAY -0.2425 / 0.1 |
