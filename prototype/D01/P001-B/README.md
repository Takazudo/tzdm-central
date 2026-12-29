# Dwell Steps · P001-B

**Proposed front · Physical hold · Hardware tests NOT RUN**

Use B to pass the last beat to another player while keeping the final voltage live. Core would return to the first height.

## Play the difference

Patch CV to a filter, ENTER to its envelope, WRAP to a bell and DONE to the next voice. Pulse START between clocks and count from the next rise. Expect DONE on clock 9, with no WRAP or new attack. Ride LV4 during the stop. The filter should still follow. Pulse START again to cue the first position.

Move ONCE from LOOP to ONCE before the cue. Set lengths to 1, 2, 1 and 4 clocks. Hold LV4 while finding the switch. Its position is sampled on launch. The red cap follows the level even when stopped.

**Listen for trouble.** Changing the mode mid-phrase can give a different ending than the switch now suggests. Try a fresh START after every change. A coincident clock starts the cue immediately.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 10 HP · 50.5 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 17 HP · 85.96 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** ONCE sits over the final height. Find START and DONE in the gaps below the odd steps. The two lower legends beside those cords move right by 1.25 mm.

**Play.** ONCE sits on a launch strip directly above START. Four unobstructed level and length pairs lead the eye to DONE at the other end.

On Compact patch the bottom row first and drop START and DONE between lower names. On Play let the seven cords fall in a single row. Keep launch leads to the left of the four level sweeps.

**Selection.** Compact saves 7 HP against Play. Choose the two-tier cue patch for a short return from LV4 to ONCE. The single row on Play separates launch from finish more clearly when repatching during a set. The earlier width study allowed 16 HP.

**Proposed hand test.** With all seven leads in place, lengthen step two to four, sweep LV2 past LV3 and reach ONCE from LV4. Reject a moved adjacent cap, an unreadable RESET or ENTER, or an extra attack on DONE.

## Width and reach ledger

The body area first fits at 7 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 7 | column | iCLK / iRESET | 0 / 13.68 |
| 8 | column | iCLK / iRESET | 0 / 13.68 |
| 9 | column | iCLK / iRESET | 0 / 13.68 |

At 9 HP the 45.32 mm face puts CLK and RESET centres at 4.532 and 13.596 mm. Their 9.064 mm pitch would overlap two Ø10 mm plugs by 0.936 mm. Below 9.5 mm horizontal separation the column test also demands vertical separation. Here both centres are on the same row. At 10 HP the same pair has 10.10 mm pitch, exactly the screening allowance.

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.05 / 0.05 | kLEN4 / neighbour · 0.76 / 0.05 |
| body | iCLK / support · 0.2 / 0.05 | oDONE / support · 1.11 / 0.05 |
| drape | kLEN2 / oDONE · 6.14563 / 0.1 | kLEN3 / oCV · 18.1047 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oWRAP WRAP / oENTER ENTER · 0.4956 / 0.05 | tONCE LOOP / tONCE ONCE · 0.6761 / 0.05 |
| legend | tONCE LOOP / tONCE · 0.1362 / 0.05 | tONCE LOOP / tONCE · 0.1362 / 0.05 |
| motion | sLV1 / sLV2 · 4.5 / 0.1 | kLEN1 / kLEN2 · 6.4 / 0.1 |
| pitch | sLV1 / sLV2 · 11.2 / 9.7 | sLV1 / sLV2 · 18.4 / 9.7 |
| plug | iCLK / iRESET · 0.1 / 0.1 | iCLK / iSTART · 2.333 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / iRESET · 0.1 / 0.1 | kLEN1 / kLEN2 · 0.4 / 0.1 |
| screw | tONCE / M3-1 · 5.3 / 0.05 | iSTART / M3-2 · 10.5 / 0.05 |
| span | sLV4 / tONCE · 53.4506 / 0 | sLV4 / tONCE · 24.9597 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 40.4 / 12 | jack shoulders · 74 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

Switch names are followed by upper → lower legends, open sense → grounded sense. Confirm this orientation with both throws on a sample.

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P001-B.md). Each drawing retains all 16 fitted front assignments. Check the [population](../../C01/P001-B-bom.md) before treating a control as an extra part.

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
| iSTART | START | Arm first step for next clock | iSTART.panel |
| tONCE | ONCE · LOOP → ONCE | Stop after fourth dwell | tONCE.panel |
| oDONE | DONE | Pulse when last dwell expires in one-shot mode | oDONE.panel |

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
