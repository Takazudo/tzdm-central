# Interval Stair · P004-A

**Proposed front · Physical hold · Hardware tests NOT RUN**

Choose A to turn the ceiling into a repeat point. Core can stay at the rail for several beats before the walk turns around.

## Play the difference

Route CV to a sustained voice and EDGE to percussion. Reset for at least 5 ms, release with CLK low and apply two clocks. The first trial exceeds 5 V. Expect one strike and a return to 2 V, then 1.75 V. Switch to STAY and repeat from reset for 5 and 4.75 V. LAP should still mark interval three.

Set the red HOME and SPAN faders to 2 and 4 V. Hold HOME and select HOME on REHOME. Turn the first increment fully positive and the next slightly below centre to −0.25 V. Watch the third tick as the phrase comes round.

**Listen for trouble.** A boundary changes the stored voltage without restarting the three-step order. Leave the switch stable for 30 ms before the limit. Check that the second step still subtracts after a return.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 8 HP · 40.3 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 12 HP · 60.6 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** The lever below HOME finishes the left setup strip. Keep the three increments down the right. The lower HOME word is the switch state and the upper HOME name belongs to the fader.

**Play.** The lever completes the upper origin and range row. Turn left to right through the three clicks below it. The two HOME legends are separated by SPAN.

On Compact take CLK and RESET down between the three lower red names. On Play patch timing at the lower left and drop EDGE and LAP below the step bank so neither crosses a click.

**Selection.** Compact saves 4 HP against Play. Keep the switch under its destination for a short vertical gesture. The INC2 grip just meets the allowance beside SPAN. Play offers a distinct bank for setting up a return. The earlier width study allowed 10 HP.

**Proposed hand test.** Patch CLK, LAP and EDGE. Brace INC2, return INC3 to its click five times in both modes and reach REHOME without moving HOME. Reject a hidden sign, a bumped lever or retriggered interval one.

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
| drape | iCLK / tREHOME · 8.3 / 0.1 | bINC2 / oLAP · 18 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREHOME STAY / tREHOME REHOME · 0.6559 / 0.05 | tREHOME STAY / tREHOME REHOME · 0.6559 / 0.05 |
| legend | tREHOME STAY / tREHOME · 0.1362 / 0.05 | tREHOME STAY / tREHOME · 0.1362 / 0.05 |
| motion | sHOME / sSPAN · 4.4 / 0.1 | bINC1 / bINC2 · 8.3 / 0.1 |
| pitch | sHOME / sSPAN · 11.1 / 9.7 | sHOME / sSPAN · 17 / 9.7 |
| plug | oCV / oEDGE · 4.15 / 0.1 | iCLK / iRESET · 2.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bINC2 / sSPAN · 0.1 / 0.1 | iCLK / iRESET · 2.15 / 0.1 |
| screw | bINC1 / M3-1 · 2 / 0.05 | iCLK / M3-2 · 10.5 / 0.05 |
| span | sHOME / tREHOME · 50.1693 / 0 | bINC3 / sSPAN · 46.608 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 28.6582 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

Switch names are followed by upper → lower legends, open sense → grounded sense. Confirm this orientation with both throws on a sample.

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P004-A.md). Each drawing retains all 11 fitted front assignments. Check the [population](../../C01/P004-A-bom.md) before treating a control as an extra part.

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
| tREHOME | REHOME · STAY → HOME | Reload HOME at limit | parttREHOME |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
