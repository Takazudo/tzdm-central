# P165-A · 6 HP or 11 HP

**On hold. Nothing was printed, cut, fitted or played.**

Flip to TIE for a legato phrase and back to CUT on the last note.

Compact is the choice because it needs 6 HP instead of 11 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p165-a) · [Circuit](../../C33/P165-A.md) · [Parts list](../../C33/P165-A-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

MAX is on top, MIN at the bottom and ROUND between them, as a ceiling and a floor with the end of the note in the middle. TIE is between ROUND and MIN, under the fader it depends on.

Tightest pair of fingers in mm, found / needed: iGATE / kMAX 1.163773 / 0.1.

From the top: GATE → CLK → EXTRA → OUT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of CLK, EXTRA, OUT. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 11 HP, 55.48 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

MIN stands low at the left, MAX high at the right and ROUND between them. The two limits form a staircase for two hands. TIE is below ROUND in the centre, in reach of both thumbs.

Tightest pair of fingers in mm, found / needed: kMAX / sROUND 0.758444 / 0.1.

From the top: GATE → CLK → EXTRA → OUT. Leads that hang straight down hide no control name or number and 36 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Flip TIE while holding ROUND at the top. Reject the front if the lever drops or MIN turns.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iGATE | GATE | Start and length of a note | 5.4, 17 | 6.2, 110.0 |
| iCLK | CLK | Give the length unit | 5.4, 41 | 20.56, 110.0 |
| sROUND | ROUND | Move the end from the played length to the next whole clock | 20, 55 | 27.74, 43 |
| kMIN | MIN with 0, 1, 2, 3, 4, 8 around the dial | Hold every note at least this long | 19.1, 104.3 | 12.5, 62 |
| kMAX | MAX with 1, 2, 3, 4, 8, OFF around the dial | End every note at this length | 19.1, 23.5 | 42.98, 27 |
| oOUT | OUT | Play the note with its new length | 5.4, 93 | 49.28, 110.0 |
| oEXTRA | EXTRA | Show the time that was added after the key | 5.4, 63 | 34.92, 110.0 |
| tTIE | TIE / CUT / TIE | Break or join when a new gate meets added time | 20, 86 | 27.74, 76 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | iGATE / neighbour 1.2 / 0.05 |
| body | iCLK / support 0.55 / 0.05 | iGATE / support 1.35 / 0.05 |
| column | iCLK / oEXTRA 22.0 / 13.68 | none |
| drape | iCLK / kMIN 2.7 / 0.1 | iCLK / tTIE 25.125819 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | tTIE CUT / tTIE TIE 0.7461 / 0.05 | tTIE CUT / tTIE TIE 0.7461 / 0.05 |
| legend | tTIE CUT / tTIE 0.12465 / 0.05 | tTIE CUT / tTIE 0.12465 / 0.05 |
| motion | kMAX / sROUND 6.924904 / 0.1 | kMAX / sROUND 5.908444 / 0.1 |
| plug | iGATE / kMAX 4.163773 / 0.1 | iCLK / iGATE 4.36 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | iGATE / kMAX 1.163773 / 0.1 | kMAX / sROUND 0.758444 / 0.1 |
| screw | kMAX / M3-1 8.535974 / 0.05 | iGATE / M3-2 7.5 / 0.05 |
| sector-edge | numbers / edge 0.657914 / 0.6 | numbers / edge 2.257914 / 0.6 |
| sector-label | numbers / iGATE GATE 3.379671 / 0.2 | numbers / sROUND ROUND 2.197479 / 0.2 |
| sector-lead | numbers / iGATE 2.73849 / 0.15 | numbers / iCLK 41.195285 / 0.15 |
| sector-screw | numbers / M3-1 8.625609 / 0.1 | numbers / M3-1 12.125609 / 0.1 |
| sector-spacing | kMIN.2 / kMIN.3 4.947502 / 0.2 | kMIN.2 / kMIN.3 4.947502 / 0.2 |
| sector-sweep | numbers / kMAX 0.476189 / 0.15 | numbers / kMAX 0.476189 / 0.15 |
| sector-title | numbers / title 6.629484 / 0.2 | numbers / title 24.658202 / 0.2 |
| span | sROUND / kMIN 40.443726 / 0 | sROUND / tTIE 53.55 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.475 / 0 |
| support | jack shoulders 76.0 / 12 | jack shoulders 43.08 / 12 |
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
