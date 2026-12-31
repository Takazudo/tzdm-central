# P158-B · 7 HP or 12 HP

Let M-CV walk through the chords and use MOVE only for the odd bar.

**Proposal on physical hold. Print, fitting and hand tests NOT RUN.** [Circuit](../../C32/P158-B.md) · [What the pictures show](../review.md#p158-b) · [Intents and trials](study.json)

## Compact: 7 HP, 35.16 mm

The dials are above, MOVE is low, where the hand rests on the lower edge of the case.

Tightest grip: sMOVE / tMINOR, 0.60 mm left between two fingers.

Jacks in the order IN CLK WRITE RESET WRAP HIT OUT M-CV. Cables hang straight down and cover no control name. They cover 26% of the module name at the bottom.

[Bare](Compact-visual_evidence.svg) · [All cables](Compact-plugged.svg) · [Cuts](Compact-cut.svg) · [Print sheet](Compact-print.svg)

## Play: 12 HP, 60.6 mm

Cables hang left and right, inputs on one side and outputs on the other. The hands come in between, dials left, MOVE right.

Tightest grip: kROOT / sMOVE, 0.50 mm left between two fingers.

Jacks in the order IN CLK WRITE RESET M-CV WRAP HIT OUT. Cables hang straight down and cover no control name. They cover 23% of the module name at the bottom.

[Bare](Play-visual_evidence.svg) · [All cables](Play-plugged.svg) · [Cuts](Play-cut.svg) · [Print sheet](Play-print.svg)

## Choice

Compact. After stamping only MOVE is played, and it has the best place. It saves 5 HP. Take Play if two hands are free.

**Trial that could reject it.** Follow the M-CV cable to its jack with every jack in use. Reject if it lies across the MINOR lever.

## Positions

x, y in mm from the upper left corner. States read top, then bottom. A turned fader still rises upwards, its track ends are swapped.

| Control | Printed | Does | Compact | Play |
| --- | --- | --- | --- | --- |
| iIN | IN | Line to stamp | 5.4, 15.8 | 5.4, 30 |
| iCLK | CLK | Next slot | 5.4, 31.775 | 5.4, 50.413 |
| iWRITE | WRITE | High stores IN in the slot that this clock reaches | 5.4, 47.75 | 5.4, 70.825 |
| iRESET | RESET | Make the next clock play the first slot | 5.4, 63.725 | 5.4, 91.238 |
| kLENGTH | LENGTH | Slots in the loop | 24.7, 44.2 | 27, 28 |
| sMOVE | MOVE | Lift the phrase by scale degrees | 17.8, 87 | 42, 50 |
| kROOT | ROOT | Root note, twelve zones from C to B clockwise. The stored degrees are read in the new key | 24, 20.5 | 27, 60 |
| tMINOR | MINOR / MINOR / MAJOR | Third, sixth and seventh of the scale | 28.4, 82 | 27, 92 |
| oOUT | OUT | The slot that plays, 1 V per octave | 5.4, 111.65 | 55.2, 111 |
| oHIT | HIT | One pulse per filled slot | 5.4, 95.675 | 55.2, 95.5 |
| iM-CV | M-CV | Add to MOVE | 28.6, 111 | 5.4, 111.65 |
| oWRAP | WRAP | Pulse when the first slot is reached | 5.4, 79.7 | 55.2, 80 |

## Closest distances

Actual / required, mm.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | 0.4 / 0.05 | 0.4 / 0.05 |
| body | 0.12 / 0.05 | 0.12 / 0.05 |
| column | 15.975 / 13.68 | 15.5 / 13.68 |
| drape | 4.9 / 0.1 | 10.6 / 0.1 |
| feature | 0.15 / 0.15 | 0.15 / 0.15 |
| label | 0.64475 / 0.05 | 0.64475 / 0.05 |
| legend | 0.11475 / 0.05 | 0.11475 / 0.05 |
| motion | 5.85 / 0.1 | 5.65 / 0.1 |
| plug | 4.05 / 0.1 | 5.5 / 0.1 |
| print | 0.6 / 0.6 | 0.6 / 0.6 |
| reach | 0.6 / 0.1 | 0.5 / 0.1 |
| screw | 5.56205 / 0.05 | 5.85 / 0.05 |
| sector-edge | 0.999528 / 0.6 | 13.1256 / 0.6 |
| sector-label | 0.90473 / 0.2 | 1.82978 / 0.2 |
| sector-lead | 7.24039 / 0.15 | 10.2168 / 0.15 |
| sector-screw | 5.20984 / 0.1 | 22.02 / 0.1 |
| sector-spacing | 1.99828 / 0.2 | 1.99828 / 0.2 |
| sector-sweep | 0.5836 / 0.15 | 0.5836 / 0.15 |
| sector-title | 5.68661 / 0.2 | 14.4548 / 0.2 |
| span | 46.5414 / 0 | 64.8433 / 0 |
| strip | 2.475 / 0 | 2.495 / 0 |
| support | 97.9861 / 12 | 95.0844 / 12 |
| web | 0.905 / 0.8 | 0.905 / 0.8 |

## Narrower trials failed

The parts alone would need 4 HP. The 6 HP trial of Compact is placed again by hand, with the jacks at the edge and each control as far right as it may go. All others are the same front with less room between columns. A failure rejects the trial, not every possible front.

| HP | Compact | Play |
| --- | --- | --- |
| 4 | numbers / edge: sector-edge -3.51057 / 0.6 | kROOT / sMOVE: reach -9.5495 / 0.1 |
| 5 | numbers / edge: sector-edge -2.02307 / 0.6 | kROOT / sMOVE: reach -8.3119 / 0.1 |
| 6 | iM-CV / sMOVE: body -5.05 / 0.1 | kROOT / sMOVE: reach -7.0742 / 0.1 |
| 7 | chosen or wider | kROOT / sMOVE: reach -5.797 / 0.1 |
| 8 | chosen or wider | kROOT / sMOVE: reach -4.5247 / 0.1 |
| 9 | chosen or wider | kROOT / sMOVE: reach -3.2822 / 0.1 |
| 10 | chosen or wider | kROOT / sMOVE: reach -2 / 0.1 |
| 11 | chosen or wider | kROOT / sMOVE: reach -0.7673 / 0.1 |
