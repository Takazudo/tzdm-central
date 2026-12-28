# Peak Loop · P007-A

**Physical hold · Hardware tests NOT RUN**

Keep A for a drummer who varies articulation at constant force. Core would give these two strokes the same accent.

## Try this phrase

Choose DUR before recording. Use 200 ms beats and a steady 2 V THRESH. Send 4 V pulses lasting 50 and 150 ms wholly inside alternating intervals. With the trims full expect about 1.2 and 3.6 V on the next ACC lap. Record again in PK for two 4 V accents.

Turn THRESH while reaching for WIDTH, then let both settle. Move HOLD to FRZ before BAR and lower only GAIN4. Read the lamps as trimmed stored voltages. WIDTH applies to a newly opened interval and THRESH remains live in DUR.

## Compare fronts

Compact saves 5 HP against Play and 5 HP against the earlier 14 HP sketch. The top row lets a player set duration once and freeze independently. Play puts threshold sweeps nearer the bottom of a trim stroke.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 9 HP · 45.32 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 14 HP · 70.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

The capture dial starts the upper row. WIDTH sits between it and the bar lever above GAIN4.

Check GAIN1 and GAIN2 together. Their calculated grip gap is 0.3 mm against a 0.1 mm minimum.

Keep the top settings clear. Bring the input bundle forward of the three output plugs and check that BEAT and BAR stay readable from above. Compact’s closest lower plugs are ACC and BEAT. At 13.7 mm pitch, Ø10 mm bodies leave 3.7 mm in projection. A Ø4 mm cord would need another 0.3 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The same three actions move below the trims, with the measurement pair inside the right-hand freeze lever.

Check GAIN1 and GAIN2 together. Their calculated grip gap is 1.2 mm against a 0.1 mm minimum.

Take incoming triggers down the left edge. Bring BAR down below HOLD without looping over WIDTH. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Patch ENV and BAR. Throw HOLD over the raised fourth trim. Reject an unintended WIDTH change or GAIN4 movement. Sweep THRESH near a noisy plateau and count false crossings before trusting the duration.

Both arrangements use the same 13 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Write | ENV | Positive envelope to peak detector | Incoming leads |
| Write | CLK | Close old interval and start the next | Incoming leads |
| Write | RESET | Priority reset while high | Incoming leads |
| Read | ACC | Current trimmed accent | Replay and clock |
| Read | BEAT | Pulse on every interval start | Replay and clock |
| Read | BAR | Pulse at beat one including first | Replay and clock |
| Beat trims | GAIN1 | Scale the stored peak or duration of beat 1 | Beat trims |
| Beat trims | GAIN2 | Scale the stored peak or duration of beat 2 | Beat trims |
| Beat trims | GAIN3 | Scale the stored peak or duration of beat 3 | Beat trims |
| Beat trims | GAIN4 | Scale the stored peak or duration of beat 4 | Beat trims |
| Bar memory | HOLD · REC / FRZ | Replace after playback / inhibit writes for the coming lap | Bar memory |
| Articulation | WIDTH · PK / DUR | Write peak / duration fraction for the interval just opening | Articulation |
| Articulation | THRESH | Count only positive envelope time above this point | Articulation |

[Signal diagram and timing](../../C02/P007-A.md) · [Parts for one instrument](../../C02/P007-A-bom.md) · [Individual parts](../../C02/P007-A.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sGAIN1 / neighbour · 0.2 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | iENV / support · 0.55 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / oACC · 20.0 / 13.68 | iCLK / iENV · 23.0 / 13.68 |
| drape | iENV / sGAIN1 · 12.252278 / 0.1 | iCLK / sGAIN1 · 7.1 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tWIDTH PK / tWIDTH WIDTH · 0.6905 / 0.05 | tWIDTH PK / tWIDTH WIDTH · 0.6905 / 0.05 |
| legend | tHOLD REC / tHOLD · 0.1461 / 0.05 | tHOLD REC / tHOLD · 0.1461 / 0.05 |
| motion | sGAIN1 / sGAIN2 · 4.6 / 0.1 | sGAIN1 / sGAIN2 · 5.5 / 0.1 |
| pitch | sGAIN1 / sGAIN2 · 11.3 / 9.7 | sGAIN1 / sGAIN2 · 12.2 / 9.7 |
| plug | iCLK / iENV · 3.7 / 0.1 | iCLK / sGAIN1 · 6.25 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sGAIN1 / sGAIN2 · 0.3 / 0.1 | sGAIN1 / sGAIN2 · 1.2 / 0.1 |
| screw | tHOLD / M3-1 · 5.3 / 0.05 | oACC / M3-2 · 12.282732 / 0.05 |
| span | tHOLD / sGAIN4 · 53.548445 / 0 | tHOLD / sGAIN4 · 52.485597 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 39.661852 / 12 | jack shoulders · 98.41321 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 6 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 6 | 30.0 | column · iCLK / iENV · 0.0 / 13.68 | column · oACC / oBEAT · 0.0 / 13.68 |
| 7 | 35.16 | reach · sGAIN1 / sGAIN2 · -2.2333 / 0.1 | column · oACC / oBEAT · 0.0 / 13.68 |
| 8 | 40.3 | reach · sGAIN1 / sGAIN2 · -0.9517 / 0.1 | reach · kTHRESH / tWIDTH · -4.3926 / 0.1 |
| 9 | 45.32 | — | reach · kTHRESH / tWIDTH · -3.2582 / 0.1 |
| 10 | 50.5 | — | reach · sGAIN1 / sGAIN2 · -2.298 / 0.1 |
| 11 | 55.48 | — | reach · sGAIN1 / sGAIN2 · -1.4399 / 0.1 |
| 12 | 60.6 | — | reach · sGAIN1 / sGAIN2 · -0.5576 / 0.1 |
| 13 | 65.64 | — | adjacent · iCLK / neighbour · 0.0064 / 0.05 |

**Fixed timing column**

At 13 HP, hold the incoming sockets at x = 5.4 mm. Multiply every other Play x by the trial width divided by the Play width and round to four decimal places. The generator rejects RESET lettering at 0.00 mm from the GAIN1 opening.

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
