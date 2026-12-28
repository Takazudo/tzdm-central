# Dwell Steps · P001-A

**Proposed front · Physical hold · Hardware tests NOT RUN**

Choose A for a slur across different filter heights or across the end of the row. Core always strikes the next entry.

## Play the difference

Send CV to filter cutoff, ENTER to an envelope and WRAP to a bell. Clock five times after RESET. Expect attacks on 1, 2 and 4. Step three changes cutoff in the same breath as step two. On 5 the bell should sound without an attack. Reset and listen for a fresh attack even with TIE4 engaged.

Set all four lengths to one. Put TIE2 and TIE4 in TIE and leave the others in HIT. Follow the red caps for filter height and count attacks to track the row. Pin LV2 and reach its own tie with the other hand.

**Listen for trouble.** The switch belongs to the departing step. Selecting TIE3 to join steps two and three would silence the next attack instead. Leave the setting stable for at least 8 ms before the change.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 11 HP · 55.48 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 16 HP · 80.9 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** One column per source. Odd strips start with a dial and end with a switch. Even strips reverse that order. Find TIE2 above LV2 and LEN2 directly below it.

**Play.** Read down the panel from height through duration to articulation. Four switches form a straight row above the leads, so one hand can set the whole tie pattern.

Drop the five cords below the bank, with CLK and RESET on the left. Approach the switches from above the leads on Play. In Compact reach TIE1 and TIE3 from below their faders.

**Selection.** Compact saves 5 HP against Play. Keep the alternating strips for edits within a single step. Play makes a better visual checklist of all four ties. The narrow grip between LEN1 and TIE2 needs a real finger test. The earlier width study allowed 16 HP.

**Proposed hand test.** Patch ENTER and WRAP. Set LEN2 to four and ride LV2 to both stops. Flip TIE2 while holding LV2, then repeat in reverse. Reject movement of LV3, an obscured HIT or TIE legend, or a missing WRAP.

## Width and reach ledger

The body area first fits at 6 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 6 | column | iCLK / iRESET | 0 / 13.68 |
| 7 | column | iCLK / iRESET | 0 / 13.68 |
| 8 | column | iCLK / iRESET | 0 / 13.68 |
| 9 | column | iCLK / iRESET | 0 / 13.68 |
| 10 | reach | kLEN1 / tTIE2 | -0.793888 / 0.1 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN1 / neighbour · 0.1 / 0.05 | iCLK / neighbour · 1 / 0.05 |
| body | kLEN1 / support · 0.15 / 0.05 | iCLK / support · 1.15 / 0.05 |
| drape | kLEN4 / oWRAP · 7.87031 / 0.1 | iCLK / tTIE1 · 10.8794 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tTIE2 HIT / tTIE2 TIE2 · 0.7725 / 0.05 | tTIE3 HIT / tTIE3 TIE3 · 0.7405 / 0.05 |
| legend | tTIE1 HIT / tTIE1 · 0.1725 / 0.05 | tTIE1 HIT / tTIE1 · 0.1725 / 0.05 |
| motion | sLV1 / sLV2 · 5.72 / 0.1 | kLEN1 / kLEN2 · 8 / 0.1 |
| pitch | sLV1 / sLV2 · 12.42 / 9.7 | sLV1 / sLV2 · 20 / 9.7 |
| plug | iCLK / iRESET · 1.17 / 0.1 | iCLK / iRESET · 7.225 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLEN1 / tTIE2 · 0.207531 / 0.1 | kLEN1 / kLEN2 · 2 / 0.1 |
| screw | kLEN3 / M3-1 · 4.86834 / 0.05 | sLV4 / M3-1 · 7.26857 / 0.05 |
| span | kLEN2 / sLV2 · 51.25 / 0 | sLV2 / tTIE2 · 31.55 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 44.68 / 12 | jack shoulders · 68.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

Switch names are followed by upper → lower legends, open sense → grounded sense. Confirm this orientation with both throws on a sample.

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P001-A.md). Each drawing retains all 17 fitted front assignments. Check the [population](../../C01/P001-A-bom.md) before treating a control as an extra part.

| ID | Printed name | Function | Fitted instance |
| --- | --- | --- | --- |
| sLV1 | LV1 | Raise the live voltage for position 1 | sLV1.panel |
| sLV2 | LV2 | Raise the live voltage for position 2 | sLV2.panel |
| sLV3 | LV3 | Raise the live voltage for position 3 | sLV3.panel |
| sLV4 | LV4 | Raise the live voltage for position 4 | sLV4.panel |
| kLEN1 | LEN1 | Set clocks on entry to position 1 | kLEN1.panel |
| kLEN2 | LEN2 | Set clocks on entry to position 2 | kLEN2.panel |
| kLEN3 | LEN3 | Set clocks on entry to position 3 | kLEN3.panel |
| kLEN4 | LEN4 | Set clocks on entry to position 4 | kLEN4.panel |
| iCLK | CLK | Start one timed advance | iCLK.panel |
| iRESET | RESET | Clear sequence and inhibit clocks while high | iRESET.panel |
| oCV | CV | Selected live level | oCV.panel |
| oENTER | ENTER | Pulse on a new dwell | oENTER.panel |
| oWRAP | WRAP | Pulse on loop return | oWRAP.panel |
| tTIE1 | TIE1 · HIT → TIE | Suppress next entry from step 1 | tTIE1.panel |
| tTIE2 | TIE2 · HIT → TIE | Suppress next entry from step 2 | tTIE2.panel |
| tTIE3 | TIE3 · HIT → TIE | Suppress next entry from step 3 | tTIE3.panel |
| tTIE4 | TIE4 · HIT → TIE | Suppress next entry from step 4 | tTIE4.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
