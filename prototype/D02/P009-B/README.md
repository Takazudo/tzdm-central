# Gate Fingerprint · P009-B

**Physical hold · Hardware tests NOT RUN**

Choose B when a near miss deserves a softer second voice. The exact MATCH remains available for the main accent.

## Try this phrase

Set BIT0–3 to HI, HI, LO, HI for 1101 and put MIN near 3.125 V, between two and three nominal agreements. Clear and clock 0, 0, 1, 1 to reach 1100. Expect SCORE near 3.75 V and NEAR high without MATCH. Clear and try 1, 0, 1, 1 for all four agreements. Use SCORE to scale the secondary voice.

Set the threshold once, then work BIT2 and AGE2. The lamp follows weight while SCORE reacts to target switches immediately. Glance at a gate monitor for NEAR, which updates at the next judgement.

## Compare fronts

Compact saves 5 HP against Play and 8 HP against the earlier 18 HP sketch. The continuous threshold occupies the old-age side away from NOW. Play puts SCORE beside NEAR to make the two partial-match signals easy to trace.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 10 HP · 50.5 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 15 HP · 75.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

MIN sits at the right of the three incoming sockets. NEAR and MATCH sit between the two voltage outputs.

Check CLK and DATA together. Their calculated grip gap is 0.15 mm against a 0.1 mm minimum.

Start with NEAR and MATCH. Bring DATA, CLK and CLEAR forward of the lower plugs, keeping the bundle to the left of MIN. Compact’s closest lower plugs are CV and NEAR. At 10.6 mm pitch, Ø10 mm bodies leave 0.6 mm in projection. A Ø4 mm cord would need another 3.4 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The lever row moves below the weights. MIN stands just above the output end nearest NEAR.

Check MIN and BIT3 together. Their calculated grip gap is 1.79706 mm against a 0.1 mm minimum.

Run the three incoming leads at left. Follow SCORE then NEAR along the output row. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Patch DATA, MATCH and NEAR. Flip BIT2 at either AGE2 stop and reach for MIN. Reject a bumped BIT1 or an immediate NEAR change between clocks. Measure the actual logic rail before setting a close threshold.

Both arrangements use the same 16 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Age 0 | NOW | Weight newest sample | Age 0 |
| Age 1 | AGE1 | Weight sample of age 1 | Age 1 |
| Age 2 | AGE2 | Weight sample of age 2 | Age 2 |
| Age 3 | AGE3 | Weight sample of age 3 | Age 3 |
| Age 0 | BIT0 · LO / HI | Target absent / present for age 0 | Age 0 |
| Age 1 | BIT1 · LO / HI | Target absent / present for age 1 | Age 1 |
| Age 2 | BIT2 · LO / HI | Target absent / present for age 2 | Age 2 |
| Age 3 | BIT3 · LO / HI | Target absent / present for age 3 | Age 3 |
| History | DATA | Bit captured at the CLK rise | Incoming leads |
| History | CLK | Shift in DATA | Incoming leads |
| History | CLEAR | Asynchronous history and result clear | Incoming leads |
| Gate and weight | CV | Quarter sum of active weights | Readback |
| Agreement | MATCH | Pulse for all four agreements | Readback |
| Agreement | SCORE | Continuous fraction of agreeing bits times logic supply | Readback |
| Tolerance | MIN | Set a continuous threshold between SCORE levels. At JUDGE, NEAR goes high if SCORE exceeds MIN. | Tolerance |
| Gate and weight | NEAR | Registered score above MIN, held to next evaluation | Readback |

[Signal diagram and timing](../../C02/P009-B.md) · [Parts for one instrument](../../C02/P009-B-bom.md) · [Individual parts](../../C02/P009-B.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iDATA / neighbour · 0.1 / 0.05 | iCLEAR / neighbour · 0.4 / 0.05 |
| body | iDATA / support · 0.25 / 0.05 | iCLEAR / support · 0.55 / 0.05 |
| column | iCLEAR / oMATCH · 23.0 / 13.68 | iCLEAR / iCLK · 23.0 / 13.68 |
| drape | iCLEAR / kMIN · 3.340153 / 0.1 | kMIN / oNEAR · 7.027756 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBIT3 LO / tBIT3 BIT3 · 0.7141 / 0.05 | tBIT3 LO / tBIT3 BIT3 · 0.7141 / 0.05 |
| legend | tBIT0 LO / tBIT0 · 0.1362 / 0.05 | tBIT0 LO / tBIT0 · 0.1362 / 0.05 |
| motion | sAGE1 / sAGE2 · 4.6 / 0.1 | sAGE1 / sAGE2 · 6.1 / 0.1 |
| pitch | sAGE1 / sAGE2 · 11.3 / 9.7 | sAGE1 / sAGE2 · 12.8 / 9.7 |
| plug | iCLK / iDATA · 0.15 / 0.1 | oCV / oMATCH · 2.333 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / iDATA · 0.15 / 0.1 | kMIN / tBIT3 · 1.797059 / 0.1 |
| screw | tBIT3 / M3-1 · 4.362387 / 0.05 | oCV / M3-2 · 10.476721 / 0.05 |
| span | kMIN / tBIT2 · 35.627599 / 0 | sNOW / tBIT0 · 51.55 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 45.708314 / 12 | jack shoulders · 100.145694 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 6 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 6 | 30.0 | column · iCLEAR / iCLK · 0.0 / 13.68 | column · oCV / oMATCH · 0.0 / 13.68 |
| 7 | 35.16 | column · iCLEAR / iCLK · 0.0 / 13.68 | column · oCV / oMATCH · 0.0 / 13.68 |
| 8 | 40.3 | column · iCLEAR / iCLK · 0.0 / 13.68 | column · oCV / oMATCH · 0.0 / 13.68 |
| 9 | 45.32 | column · iCLK / iDATA · 0.0 / 13.68 | column · oCV / oMATCH · 0.0 / 13.68 |
| 10 | 50.5 | — | column · oCV / oMATCH · 0.0 / 13.68 |
| 11 | 55.48 | — | column · oCV / oMATCH · 0.0 / 13.68 |
| 12 | 60.6 | — | reach · sAGE1 / sAGE2 · -0.7668 / 0.1 |
| 13 | 65.64 | — | adjacent · iCLEAR / neighbour · -0.3238 / 0.05 |
| 14 | 70.8 | — | adjacent · iCLEAR / neighbour · 0.0438 / 0.05 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
