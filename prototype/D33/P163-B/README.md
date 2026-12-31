# P163-B · 8 HP or 10 HP

**On hold. Nothing was printed, cut, fitted or played.**

Raise THIN with one finger and lower TIGHT with the next one. The loop gets loose while it gets empty.

Compact is the choice because it needs 8 HP instead of 10 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p163-b) · [Circuit](../../C33/P163-B.md) · [Parts list](../../C33/P163-B-bom.md) · [Signal paths](study.json)

## Compact: 8 HP, 40.3 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

TIGHT is beside the four input leads, BARS below it beside the outputs. The lane reads feel first, form second. THIN stands beside TIGHT. Two fingers move both faders in one gesture.

Tightest pair of fingers in mm, found / needed: sTHIN / sTIGHT 3.1 / 0.1.

From the top: HIT → CLEAR → CLK → RESET → LOST → DOWN → PLAY. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLEAR, CLK, RESET, DOWN, LOST, PLAY. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 10 HP, 50.5 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

TIGHT is alone at the left edge for the left hand. BARS stands clear at the right, so the next loop length can be set during the take. TIGHT and THIN take the two edges with BARS between them, one fader per hand.

Tightest pair of fingers in mm, found / needed: kBARS / sTHIN 0.75 / 0.1.

From the top: LOST → DOWN → PLAY → HIT → CLEAR → CLK → RESET. Leads that hang straight down hide no control name or number and 63 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Move THIN alone, then both faders in opposite directions. Reject the front if one finger drags both levers.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iHIT | HIT | Play and record until the loop has its length | 5.4, 16.5 | 6.2, 110.0 |
| iCLK | CLK | Count sixteenths, 16 to a bar | 5.4, 45 | 31.6, 110.0 |
| iRESET | RESET | Restart the loop at its first line, keep the hits | 5.4, 59 | 44.3, 110.0 |
| iCLEAR | CLEAR | Empty the loop. The next hit opens a new recording | 5.4, 31 | 18.9, 110.0 |
| sTIGHT | TIGHT | Move playback from the recorded place to the nearest line | 20.6, 38 | 10, 42 |
| kBARS | BARS with 1, 2, 3, 4 around the dial | Choose the loop length for the next pass | 28, 88 | 25.25, 30 |
| oPLAY | PLAY | Fire for live hits and for recorded hits | 5.4, 110 | 37.95, 95.0 |
| oDOWN | DOWN | Fire on the first line of the loop | 5.4, 94 | 25.25, 95.0 |
| sTHIN | THIN | Silence hits, the weakest places first | 34.7, 38 | 40.5, 42 |
| oLOST | LOST | Fire where a silenced hit would have played | 5.4, 78 | 12.55, 95.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sTHIN / neighbour 0.1 / 0.05 | iHIT / neighbour 1.2 / 0.05 |
| body | iCLEAR / iCLK 0.32 / 0.1 | iCLEAR / oDOWN 1.32 / 0.1 |
| column | iCLEAR / iCLK 14.0 / 13.68 | iCLEAR / oDOWN 15.0 / 13.68 |
| drape | iCLEAR / sTIGHT 7.7 / 0.1 | oLOST / sTIGHT 30.336028 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | sTIGHT TIGHT / iRESET RESET 4.7788 / 0.05 | oLOST LOST / oDOWN DOWN 5.0272 / 0.05 |
| legend | kBARS BARS / kBARS 0.9544 / 0.05 | oDOWN DOWN / oDOWN 0.6116 / 0.05 |
| motion | sTHIN / sTIGHT 7.4 / 0.1 | kBARS / sTHIN 5.9 / 0.1 |
| pitch | sTHIN / sTIGHT 14.1 / 9.7 | sTHIN / sTIGHT 30.5 / 9.7 |
| plug | iCLEAR / iCLK 4.0 / 0.1 | iCLEAR / iCLK 2.7 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | sTHIN / sTIGHT 3.1 / 0.1 | kBARS / sTHIN 0.75 / 0.1 |
| screw | oPLAY / M3-2 7.5 / 0.05 | iHIT / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 3.111349 / 0.6 | numbers / edge 16.061349 / 0.6 |
| sector-label | numbers / oDOWN DOWN 2.825929 / 0.2 | numbers / kBARS BARS 6.147026 / 0.2 |
| sector-lead | numbers / iCLEAR 11.700549 / 0.15 | numbers / oPLAY 60.010366 / 0.15 |
| sector-screw | numbers / M3-2 32.772651 / 0.1 | numbers / M3-1 18.580289 / 0.1 |
| sector-spacing | kBARS.1 / kBARS.2 8.066416 / 0.2 | kBARS.1 / kBARS.2 8.066416 / 0.2 |
| sector-sweep | numbers / kBARS 1.669988 / 0.15 | numbers / kBARS 1.669988 / 0.15 |
| sector-title | numbers / title 32.070333 / 0.2 | numbers / title 14.874921 / 0.2 |
| span | sTIGHT / kBARS 39.331724 / 0 | sTIGHT / sTHIN 61.866486 / 0 |
| strip | M3 / rail 2.505 / 0 | M3 / rail 2.525 / 0 |
| support | jack shoulders 93.5 / 12 | jack shoulders 38.1 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 4 | orientation: sTHIN / sTIGHT 6.9975 / 14.0 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 5 | orientation: sTHIN / sTIGHT 8.7469 / 14.0 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 6 | orientation: sTHIN / sTIGHT 10.4963 / 14.0 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 7 | orientation: sTHIN / sTIGHT 12.3016 / 14.0 | column: iCLEAR / iCLK 0.0 / 13.68 |
| 8 | drawn above | reach: kBARS / sTHIN -2.3302 / 0.1 |
| 9 | not needed | reach: kBARS / sTHIN -0.8143 / 0.1 |
