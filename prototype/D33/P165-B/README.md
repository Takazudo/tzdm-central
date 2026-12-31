# P165-B · 6 HP or 11 HP

**On hold. Nothing was printed, cut, fitted or played.**

Set the loosest feel with ROUND and let R-CV close it in the chorus.

Compact is the choice because it needs 6 HP instead of 11 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p165-b) · [Circuit](../../C33/P165-B.md) · [Parts list](../../C33/P165-B-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

MAX is on top, MIN at the bottom and ROUND between them, as a ceiling and a floor with the end of the note in the middle. R-CV and SHORT stand beside ROUND, input above output.

Tightest pair of fingers in mm, found / needed: iGATE / kMAX 1.384733 / 0.1.

From the top: GATE → CLK → R-CV → SHORT → EXTRA → OUT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLK, R-CV, EXTRA, OUT, SHORT. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 11 HP, 55.48 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

MIN stands low at the left, MAX high at the right and ROUND between them. The two limits form a staircase for two hands. R-CV is in the input row. SHORT and EXTRA share the upper row as the two messages about a note.

Tightest pair of fingers in mm, found / needed: kMAX / sROUND 0.758444 / 0.1.

From the top: EXTRA → SHORT → GATE → CLK → R-CV → OUT. Leads that hang straight down hide no control name or number and 56 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Pull the lead of SHORT during a held note. Reject the front if EXTRA or R-CV comes out with it.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iGATE | GATE | Start and length of a note | 5.4, 17 | 6.2, 110.0 |
| iCLK | CLK | Give the length unit | 5.4, 40 | 20.56, 110.0 |
| sROUND | ROUND | Move the end from the played length to the next whole clock | 20, 60 | 27.74, 43 |
| kMIN | MIN with 0, 1, 2, 3, 4, 8 around the dial | Hold every note at least this long | 19.1, 97 | 12.5, 62 |
| kMAX | MAX with 1, 2, 3, 4, 8, OFF around the dial | End every note at this length | 19.1, 24 | 42.98, 27 |
| oOUT | OUT | Play the note with its new length | 5.4, 111 | 49.28, 110.0 |
| oEXTRA | EXTRA | Show the time that was added after the key | 5.4, 82 | 27.74, 95.0 |
| iR-CV | R-CV | Add to ROUND | 5.4, 54 | 34.92, 110.0 |
| oSHORT | SHORT | Fire when MAX ends a note that is still held | 5.4, 68 | 42.1, 95.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | iGATE / neighbour 1.2 / 0.05 |
| body | iCLK / iR-CV 0.32 / 0.1 | iCLK / oEXTRA 1.32 / 0.1 |
| column | iCLK / iR-CV 14.0 / 13.68 | iCLK / oEXTRA 15.0 / 13.68 |
| drape | iCLK / kMIN 2.7 / 0.1 | kMIN / oEXTRA 25.349107 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | kMAX MAX / iCLK CLK 3.2572 / 0.05 | oSHORT SHORT / oEXTRA EXTRA 5.4704 / 0.05 |
| legend | kMAX MAX / kMAX 0.9544 / 0.05 | iR-CV R-CV / iR-CV 0.6044 / 0.05 |
| motion | kMAX / sROUND 11.419509 / 0.1 | kMAX / sROUND 5.908444 / 0.1 |
| plug | iCLK / iR-CV 4.0 / 0.1 | iCLK / iGATE 4.36 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | iGATE / kMAX 1.384733 / 0.1 | kMAX / sROUND 0.758444 / 0.1 |
| screw | oOUT / M3-2 6.5 / 0.05 | iGATE / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 0.657914 / 0.6 | numbers / edge 2.257914 / 0.6 |
| sector-label | numbers / oOUT OUT 1.811807 / 0.2 | numbers / sROUND ROUND 2.197479 / 0.2 |
| sector-lead | numbers / iGATE 2.73849 / 0.15 | numbers / oEXTRA 27.12753 / 0.15 |
| sector-screw | numbers / M3-1 9.125609 / 0.1 | numbers / M3-1 12.125609 / 0.1 |
| sector-spacing | kMIN.2 / kMIN.3 4.947502 / 0.2 | kMIN.2 / kMIN.3 4.947502 / 0.2 |
| sector-sweep | numbers / kMAX 0.476189 / 0.15 | numbers / kMAX 0.476189 / 0.15 |
| sector-title | numbers / title 7.127157 / 0.2 | numbers / title 24.658202 / 0.2 |
| span | sROUND / kMIN 52.742249 / 0 | sROUND / kMIN 67.512401 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.475 / 0 |
| support | jack shoulders 94.0 / 12 | jack shoulders 43.08 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | sector-edge: numbers / edge -4.828386 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 4 | sector-edge: numbers / edge -2.975386 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 5 | sector-edge: numbers / edge -1.158786 / 0.6 | column: iCLK / iGATE 0.0 / 13.68 |
| 6 | drawn above | column: iCLK / iGATE 0.0 / 13.68 |
| 7 | not needed | column: iCLK / iGATE 0.0 / 13.68 |
| 8 | not needed | reach: kMAX / sROUND -3.404423 / 0.1 |
| 9 | not needed | reach: kMAX / sROUND -2.028328 / 0.1 |
| 10 | not needed | reach: kMAX / sROUND -0.60774 / 0.1 |
