# P164-B · 6 HP or 9 HP

**On hold. Nothing was printed, cut, fitted or played.**

Stay down in EVEN for the verse and flip TRIP up to TRIPLE for one bar. RATIO moves the oscillator with the beat.

Compact is the choice because it needs 6 HP instead of 9 HP. Take Play when two hands work at the same time.

[How it looks](../review.md#p164-b) · [Circuit](../../C33/P164-B.md) · [Parts list](../../C33/P164-B-bom.md) · [Signal paths](study.json)

## Compact: 6 HP, 30.0 × 128.5 mm

![Compact front](./Compact-visual_evidence.svg)

RATE is above CATCH. Find the speed, then slide the same hand down and close the catch. TRIP is the last control below CATCH. RATIO stands above TRUE.

Tightest pair of fingers in mm, found / needed: iRESET / sRATE 4.1 / 0.1.

From the top: CLK → RESET → RATIO → TRUE → RAMP → BEAT. Leads that hang straight down hide no control name or number and 0 % of the module name. They hang over the plugs of RESET, BEAT, RAMP, RATIO, TRUE. Plug from the bottom up and lead the upper cables to the left. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Compact-visual_evidence.svg) · [All leads in](./Compact-plugged.svg) · [Cuts](./Compact-cut.svg) · [Print sheet](./Compact-print.svg)

## Play: 9 HP, 45.32 × 128.5 mm

![Play front](./Play-visual_evidence.svg)

CATCH sits low beside the bottom end of RATE. The left hand opens the catch while the right hand still sweeps the speed. TRIP is above CATCH at the upper end of the left hand. RATIO ends the lower row.

Tightest pair of fingers in mm, found / needed: iCLK / iRESET 0.973 / 0.1.

From the top: RAMP → BEAT → CLK → RESET → TRUE → RATIO. Leads that hang straight down hide no control name or number and 63 % of the module name. A lead that leans to the right can hide a name. This was not measured.

[Bare](./Play-visual_evidence.svg) · [All leads in](./Play-plugged.svg) · [Cuts](./Play-cut.svg) · [Print sheet](./Play-print.svg)

## Try to reject it

Flip TRIP and return to RATE without looking. Reject the front if CATCH is turned on the way.

## Controls

Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.

| Control | Print | Function | Compact | Play |
| --- | --- | --- | --- | --- |
| iCLK | CLK | Give the tempo that the beat may lock to | 5.4, 17 | 6.2, 110.0 |
| iRESET | RESET | Stop at phase 0 and start with the next clock | 5.4, 32 | 17.173, 110.0 |
| sRATE | RATE | Set the free speed of the beat | 20, 40 | 35.72, 41 |
| kCATCH | CATCH | Set how far from a ratio the beat still locks | 20.4, 76 | 10, 58 |
| oBEAT | BEAT | Fire once per turn of the phase | 5.4, 110 | 33.633, 95.0 |
| oRAMP | RAMP | Give the phase as a rising voltage | 5.4, 95 | 22.66, 95.0 |
| oTRUE | TRUE | Stay high while locked and in phase | 5.4, 62 | 28.147, 110.0 |
| tTRIP | TRIP / TRIPLE / EVEN | Offer triplet ratios or even ratios | 20, 105 | 10, 30 |
| oRATIO | RATIO | Give the running ratio as a pitch | 5.4, 47 | 39.12, 110.0 |

## Smallest distances

Found / needed in mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour 0.4 / 0.05 | kCATCH / neighbour 1.0 / 0.05 |
| body | iCLK / support 0.55 / 0.05 | iRESET / oRAMP 1.32 / 0.1 |
| column | iCLK / iRESET 15.0 / 13.68 | iRESET / oRAMP 15.0 / 13.68 |
| drape | iCLK / kCATCH 4.0 / 0.1 | kCATCH / oRAMP 28.105954 / 0.1 |
| feature | white / thin 0.15 / 0.15 | white / thin 0.15 / 0.15 |
| label | tTRIP TRIPLE / tTRIP TRIP 0.7725 / 0.05 | tTRIP TRIPLE / tTRIP TRIP 0.7725 / 0.05 |
| legend | tTRIP EVEN / tTRIP 0.16475 / 0.05 | tTRIP EVEN / tTRIP 0.16475 / 0.05 |
| motion | kCATCH / sRATE 11.403855 / 0.1 | kCATCH / sRATE 16.429467 / 0.1 |
| plug | iCLK / iRESET 5.0 / 0.1 | iCLK / iRESET 0.973 / 0.1 |
| print | white / edge 0.6 / 0.6 | white / edge 0.6 / 0.6 |
| reach | iRESET / sRATE 4.1 / 0.1 | iCLK / iRESET 0.973 / 0.1 |
| screw | oBEAT / M3-2 7.5 / 0.05 | iCLK / M3-2 7.5 / 0.05 |
| span | sRATE / tTRIP 21.55 / 0 | sRATE / kCATCH 63.749777 / 0 |
| strip | M3 / rail 2.435 / 0 | M3 / rail 2.475 / 0 |
| support | jack shoulders 93.0 / 12 | jack shoulders 32.92 / 12 |
| web | M3-1 / edge 0.905 / 0.8 | M3-1 / edge 0.905 / 0.8 |

## Narrower fronts that failed

The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.

| HP | Compact | Play |
| --- | --- | --- |
| 3 | adjacent: kCATCH / neighbour -4.232 / 0.05 | column: iCLK / iRESET 0.0 / 13.68 |
| 4 | adjacent: kCATCH / neighbour -2.6 / 0.05 | column: iCLK / iRESET 0.0 / 13.68 |
| 5 | adjacent: kCATCH / neighbour -1.0 / 0.05 | column: iCLK / iRESET 0.0 / 13.68 |
| 6 | drawn above | column: iCLK / iRESET 0.0 / 13.68 |
| 7 | not needed | column: iCLK / iRESET 0.0 / 13.68 |
| 8 | not needed | plug: oBEAT / oRAMP -0.2425 / 0.1 |
