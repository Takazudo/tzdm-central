# Dwell Steps · P001-Core

**Proposed front · Physical hold · Hardware tests NOT RUN**

Lead with Core for repeated accents at one cutoff. A is worth the extra gesture only if the filter should move without another attack.

## Play the difference

Feed CLK a slow pulse train, patch CV to filter cutoff, ENTER to the envelope and WRAP to a second percussion voice. Set LEN1–4 to 1, 2, 1 and 4 clocks. Match LV1 to LV2 and start after RESET. Expect two attacks on that single pitch of the filter, then attacks on clocks 4, 5 and 9. Only 9 should bring in the second voice. Shorten LEN4 on 6 and listen for its effect one lap later.

Pin LV2 with one hand and turn LEN2 with the other. Watch the adjacent red caps for movement. They indicate level, so count the beats to locate the active step.

**Listen for trouble.** A dial on a sector boundary can give the wrong count. Find the middle of each of the eight sectors by counting attacks. The plain pointer has no numeric readout.

## Compare at the same scale

| Front | Width | Drawings |
| --- | --- | --- |
| Compact | 10 HP · 50.5 mm | [Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 16 HP · 80.9 mm | [Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

**Compact.** Odd lengths sit above their faders and even lengths below. Follow the column from the cap to the dial. LEN2 stays under the working hand.

**Play.** A straight lower row puts every duration under its matching fader. Slide across the four knobs in time without crossing the level bank.

Both keep timing at bottom left and the two accents at bottom right. Take the leads down below the row so a returning finger can reach LEN2 from above.

**Selection.** Compact saves 6 HP against Play. Choose the alternating ends when space matters. They preserve a direct vertical move for step two. The straight row is easier for editing all four durations in succession. The earlier width study allowed 14 HP.

**Proposed hand test.** Leave ENTER and WRAP patched. Set LEN2 to four. Sweep LV2 end to end and return to the dial five times. Reject any LV3 motion or change in the current dwell.

## Width and reach ledger

The body area first fits at 6 HP if all gaps are ignored. The trials below keep y and compress x pitch only. Each reports the worst deficit in mm. See [the width table and assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| HP | Limit | Pair | Actual / required |
| --- | --- | --- | --- |
| 6 | column | iCLK / iRESET | 0 / 13.68 |
| 7 | column | iCLK / iRESET | 0 / 13.68 |
| 8 | column | iCLK / iRESET | 0 / 13.68 |
| 9 | column | iCLK / iRESET | 0 / 13.68 |

The two passing screens give actual / required mm. Reach includes every grip and plug. Span gives the smallest remaining allowance across the named simultaneous tasks. A threshold match leaves no extra allowance.

| Test | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.05 / 0.05 | iCLK / neighbour · 0.05 / 0.05 |
| body | iCLK / support · 0.2 / 0.05 | iCLK / support · 0.2 / 0.05 |
| drape | kLEN4 / oWRAP · 11.3788 / 0.1 | iCLK / kLEN1 · 18.4985 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oWRAP WRAP / oENTER ENTER · 1.7456 / 0.05 | oWRAP WRAP / oENTER ENTER · 9.3456 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | sLV1 / sLV2 · 4.5 / 0.1 | kLEN1 / kLEN2 · 8 / 0.1 |
| pitch | sLV1 / sLV2 · 11.2 / 9.7 | sLV1 / sLV2 · 20 / 9.7 |
| plug | iCLK / iRESET · 0.1 / 0.1 | iCLK / iRESET · 7.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / iRESET · 0.1 / 0.1 | kLEN1 / kLEN2 · 2 / 0.1 |
| screw | kLEN3 / M3-1 · 6.84944 / 0.05 | iCLK / M3-2 · 9.5 / 0.05 |
| span | kLEN2 / sLV2 · 55.75 / 0 | kLEN2 / sLV2 · 51.75 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 40.4 / 12 | jack shoulders · 70.8 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Trace the panel

The [signal paths, simultaneous tasks and track ends](study.json) use the [circuit diagram and playing states](../../C01/P001-Core.md). Each drawing retains all 13 fitted front assignments. Check the [population](../../C01/P001-Core-bom.md) before treating a control as an extra part.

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

[Review method and open limits](../README.md) · [All margins and coordinates](../records.json)
