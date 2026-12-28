# Peak Loop · P007-B

**Physical hold · Hardware tests NOT RUN**

Choose B for a duet between a held groove and a live envelope. RAW can keep the unedited performance on a second voice.

## Try this phrase

Freeze a 1 V replay and feed a 5 V plateau into ENV. Monitor RAW and take ACC to a filter. Sweep LIVE from bottom to top through the midpoint. Expect roughly 1, 3 and 5 V while RAW stays at 5 V. Lower GAIN4 at the top, then pull LIVE back to reveal the edit.

Set HOLD before BAR, brace GAIN4 and ride LIVE with the next finger. The four trim lamps follow stored contributions. The fifth follows the actual blend and can dim even on an upward stroke.

## Compare fronts

Compact saves 3 HP against Play and 2 HP against the earlier 14 HP sketch. The raised fifth stroke separates blending from beat editing. Five simultaneous 11 mm finger envelopes with four 0.1 mm gaps and two 0.05 mm edge reserves need 55.5 mm, just beyond the 55.48 mm trial.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 12 HP · 60.6 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 15 HP · 75.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

LIVE starts 10 mm higher than the four gains. RAW marks its own lane at the far right of the upper socket tier.

Check GAIN1 and GAIN2 together. Their calculated grip gap is 0.3 mm against a 0.1 mm minimum.

Lead RAW down outside BAR. Patch the lower trio before bringing ENV, CLK and RESET forward of those plugs. Compact’s closest lower plugs are ACC and BEAT. At 13.7 mm pitch, Ø10 mm bodies leave 3.7 mm in projection. A Ø4 mm cord would need another 0.3 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The freeze lever moves below GAIN4 and RAW joins the far end of the output row beneath LIVE.

Check GAIN1 and GAIN2 together. Their calculated grip gap is 1.2 mm against a 0.1 mm minimum.

Take ENV around the left edge and RAW down the opposite edge. Keep ACC well left of the dry return. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

With RAW and BAR connected, throw HOLD above a full GAIN4 and sweep LIVE the opposite way. Reject coupled caps or a RAW dip. Check for replay drift when fading back after ten laps.

Both arrangements use the same 13 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Write | ENV | Positive envelope to peak detector | Incoming leads |
| Write | CLK | Close old interval and start the next | Incoming leads |
| Write | RESET | Priority reset while high | Incoming leads |
| Read | ACC | Current trimmed accent crossfaded with ENV | Replay and clock |
| Read | BEAT | Pulse on every interval start | Replay and clock |
| Read | BAR | Pulse at beat one including first | Replay and clock |
| Beat trims | GAIN1 | Scale the stored peak or duration of beat 1 | Beat trims |
| Beat trims | GAIN2 | Scale the stored peak or duration of beat 2 | Beat trims |
| Beat trims | GAIN3 | Scale the stored peak or duration of beat 3 | Beat trims |
| Beat trims | GAIN4 | Scale the stored peak or duration of beat 4 | Beat trims |
| Bar memory | HOLD · REC / FRZ | Replace after playback / inhibit writes for the coming lap | Bar memory |
| Blend | LIVE | Crossfade replay at bottom to live ENV at top | Blend |
| Dry envelope | RAW | Independent unity copy of ENV | Dry envelope |

[Signal diagram and timing](../../C02/P007-B.md) · [Parts for one instrument](../../C02/P007-B-bom.md) · [Individual parts](../../C02/P007-B.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sGAIN1 / neighbour · 0.2 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | iENV / support · 0.55 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / oACC · 20.0 / 13.68 | iCLK / iENV · 23.0 / 13.68 |
| drape | iENV / sGAIN1 · 12.252278 / 0.1 | iCLK / sGAIN1 · 7.1 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tHOLD REC / tHOLD HOLD · 0.7021 / 0.05 | tHOLD REC / tHOLD HOLD · 0.7021 / 0.05 |
| legend | tHOLD REC / tHOLD · 0.1461 / 0.05 | tHOLD REC / tHOLD · 0.1461 / 0.05 |
| motion | sGAIN1 / sGAIN2 · 4.6 / 0.1 | sGAIN1 / sGAIN2 · 5.5 / 0.1 |
| pitch | sGAIN1 / sGAIN2 · 11.3 / 9.7 | sGAIN1 / sGAIN2 · 12.2 / 9.7 |
| plug | iCLK / iENV · 3.7 / 0.1 | oBAR / oRAW · 4.8 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sGAIN1 / sGAIN2 · 0.3 / 0.1 | sGAIN1 / sGAIN2 · 1.2 / 0.1 |
| screw | tHOLD / M3-1 · 9.321927 / 0.05 | oACC / M3-2 · 12.282732 / 0.05 |
| span | tHOLD / sGAIN4 · 53.548445 / 0 | tHOLD / sGAIN4 · 52.485597 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 49.2 / 12 | jack shoulders · 106.641268 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 6 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 6 | 30.0 | column · iCLK / iENV · 0.0 / 13.68 | column · oACC / oBEAT · 0.0 / 13.68 |
| 7 | 35.16 | column · iCLK / iENV · 0.0 / 13.68 | column · oACC / oBEAT · 0.0 / 13.68 |
| 8 | 40.3 | column · iCLK / iENV · 0.0 / 13.68 | column · oBAR / oRAW · 0.0 / 13.68 |
| 9 | 45.32 | reach · sGAIN1 / sGAIN2 · -2.5493 / 0.1 | column · oBAR / oRAW · 0.0 / 13.68 |
| 10 | 50.5 | reach · sGAIN2 / sGAIN3 · -1.5834 / 0.1 | reach · sGAIN3 / sGAIN4 · -2.8721 / 0.1 |
| 11 | 55.48 | reach · sGAIN1 / sGAIN2 · -0.6547 / 0.1 | reach · sGAIN1 / sGAIN2 · -2.0705 / 0.1 |
| 12 | 60.6 | — | reach · sGAIN3 / sGAIN4 · -1.2465 / 0.1 |
| 13 | 65.64 | — | reach · sGAIN1 / sGAIN2 · -0.4353 / 0.1 |
| 14 | 70.8 | — | adjacent · iCLK / neighbour · 0.0438 / 0.05 |

**Fixed timing column**

At 14 HP, hold the incoming sockets at x = 5.4 mm. Multiply every other Play x by the trial width divided by the Play width and round to four decimal places. The generator rejects RESET lettering at 0.00 mm from the GAIN1 opening.

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
