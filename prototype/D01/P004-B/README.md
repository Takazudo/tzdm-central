# Interval Stair · P004-B

**Proposed front · Physical hold · Hardware tests NOT RUN**

Keep B for two-player changes of direction. Core can change the repeating intervals but offers no per-clock external contribution.

## Play the difference

Ask a second player to hold +2 V at ADD. Monitor CV on a filter. At −0.5 DEPTH, reset and clock once for 1.5 V. Return DEPTH to its click, reset and repeat for 2.5 V. Use LAP to cue the other player before changing the sign again.

Set HOME to 2 V and the first increment to +0.5 V. While one hand centres INC3, let the other ride DEPTH. The red caps describe origin and span. Read signed values from the pointers.

**Listen for trouble.** A small centre offset can accumulate on each clock. Unplug ADD and repeat the same gesture to distinguish residual offset from intentional steering.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 8 HP · 40.3 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 13 HP · 65.64 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** DEPTH sits below the range fader and apart from the right-hand step column. Its different position keeps a fourth signed dial out of the sequence.

**Play.** DEPTH shares the outer edge with ADD while the three increments run left to right. Move the second hand to the upper right, clear of the horizontal step row.

Compact offsets the lower three red jacks from the input row. Drop ADD between EDGE and CV. On Play take the steering cable down at far right, away from the two timing plugs.

**Selection.** Compact saves 5 HP against Play. Retain the separated fourth grip. The short diagonal to INC3 is easy to span. Play gives the guest a more conspicuous position aligned with ADD. The earlier width study allowed 10 HP.

**Proposed hand test.** Loop CLK and LAP with ADD patched. Return INC3 to zero five times while another hand sweeps DEPTH. Reject contact with INC2, a snag at ADD or loss of either centre mark.

## Width and reach ledger

The body area first fits at 5 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 5 | column | iADD / iRESET | 0 / 13.68 |
| 6 | column | iADD / iRESET | 0 / 13.68 |
| 7 | reach | bINC2 / sSPAN | -1.7621 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | bINC1 / neighbour · 0.05 / 0.05 | bINC1 / neighbour · 1 / 0.05 |
| body | oCV / support · 0.25 / 0.05 | iADD / support · 1.15 / 0.05 |
| centre | bINC2 / label mask · 4 / 0.05 | bINC1 / label mask · 8.9 / 0.05 |
| drape | bDEPTH / iRESET · 8.00421 / 0.1 | bINC1 / iCLK · 18.2746 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sHOME / sSPAN · 4.4 / 0.1 | sHOME / sSPAN · 10.3 / 0.1 |
| pitch | sHOME / sSPAN · 11.1 / 9.7 | sHOME / sSPAN · 17 / 9.7 |
| plug | iADD / iRESET · 1.8 / 0.1 | iADD / oCV · 0.728 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bINC2 / sSPAN · 0.1 / 0.1 | iADD / oCV · 0.728 / 0.1 |
| screw | bINC1 / M3-1 · 2 / 0.05 | iCLK / M3-2 · 10.5 / 0.05 |
| span | bINC2 / bINC3 · 84 / 0 | bINC3 / bDEPTH · 64.9875 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.1344 / 12 | jack shoulders · 53.64 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P004-B.md). Each drawing retains all 12 fitted front assignments. Check the [population](../../C01/P004-B-bom.md) before treating a control as an extra part.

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
| iADD | ADD | External signed increment before depth | iADD.panel |
| bDEPTH | DEPTH | Multiply ADD | partbDEPTH |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
