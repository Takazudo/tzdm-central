# Interval Stair · P004-Core

**Proposed front · Physical hold · Hardware tests NOT RUN**

Choose Core to hear the net transposition of a loop. A replaces the ceiling with a restart voltage, changing that musical effect.

## Play the difference

Patch CV to pitch, CLK to a pulse train and LAP to percussion. Set HOME at 2 V and SPAN at 1 V. Set the three increments to +0.5, −0.25 and 0 V. Hold RESET at least 5 ms, release low and wait for a fresh clock. Expect 2.50, 2.25, 2.25 and 2.75 V with LAP on the third. Drive up to the ceiling and reverse by 0.25 V to hear immediate release.

Set HOME and SPAN once. Read their red caps for the origin and available range. Hold INC2 steady while returning INC3 to its click. Watch LAP on a separate pulse indicator.

**Listen for trouble.** Mechanical centre may leave a small electrical increment. Check drift across ten zero steps and inspect the tight SPAN to INC2 reach.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 8 HP · 40.3 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 12 HP · 60.6 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** Follow three clicks down the right edge. HOME and SPAN occupy the left side. The lowest click is the last note of the lap.

**Play.** Turn across a horizontal row under the two faders. The clear space above INC3 lets a second hand approach it from the right.

In Compact let the clock and reset leads drop between the output names. On Play keep timing left and take all three red nuts straight down in one row.

**Selection.** Compact saves 4 HP against Play. The vertical bank saves a full row of hand travel across the panel. The SPAN and INC2 grip gap exactly meets the model threshold. Escalate to Play if either moves during the neighbor test. The earlier width study allowed 10 HP.

**Proposed hand test.** Patch CLK, LAP and both neighboring modules. Find INC3 by touch and return it to centre five times. Reject any movement of INC2 or SPAN, especially with SPAN at mid travel.

## Width and reach ledger

The body area first fits at 4 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 4 | column | iCLK / iRESET | 0 / 13.68 |
| 5 | column | oCV / oEDGE | 0 / 13.68 |
| 6 | reach | bINC2 / sSPAN | -3.6315 / 0.1 |
| 7 | reach | bINC2 / sSPAN | -1.7621 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | bINC1 / neighbour · 0.05 / 0.05 | bINC1 / neighbour · 1 / 0.05 |
| body | sHOME / support · 0.7 / 0.05 | iCLK / support · 1.15 / 0.05 |
| centre | bINC2 / label mask · 4 / 0.05 | bINC1 / label mask · 8.9 / 0.05 |
| drape | bINC3 / iRESET · 11.1969 / 0.1 | bINC2 / oLAP · 18 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bINC2 + / bINC2 INC2 · 1.434 / 0.05 | bINC2 + / bINC2 INC2 · 1.434 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sHOME / sSPAN · 4.4 / 0.1 | bINC1 / bINC2 · 8.3 / 0.1 |
| pitch | sHOME / sSPAN · 11.1 / 9.7 | sHOME / sSPAN · 17 / 9.7 |
| plug | oCV / oEDGE · 4.15 / 0.1 | iCLK / iRESET · 2.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bINC2 / sSPAN · 0.1 / 0.1 | iCLK / iRESET · 2.15 / 0.1 |
| screw | bINC1 / M3-1 · 2 / 0.05 | iCLK / M3-2 · 10.5 / 0.05 |
| span | bINC3 / sSPAN · 64.0583 / 0 | bINC3 / sSPAN · 46.608 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 35.0184 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P004-Core.md). Each drawing retains all 10 fitted front assignments. Check the [population](../../C01/P004-Core-bom.md) before treating a control as an extra part.

| ID | Printed name | Function | Fitted instance |
| --- | --- | --- | --- |
| iCLK | CLK | Start one timed advance | iCLK.panel |
| iRESET | RESET | Clear sequence and inhibit clocks while high | iRESET.panel |
| oCV | CV | Committed accumulator | oCV.panel |
| oEDGE | EDGE | Pulse on reaching or crossing a bound | oEDGE.panel |
| oLAP | LAP | Pulse when interval three commits | oLAP.panel |
| sHOME | HOME | Set reset level | sHOME.panel |
| sSPAN | SPAN | Set both ends of the interval pots | sSPAN.panel |
| bINC1 | INC1 | Adjust signed increment 1 | partbINC1 |
| bINC2 | INC2 | Adjust signed increment 2 | partbINC2 |
| bINC3 | INC3 | Adjust signed increment 3 | partbINC3 |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
