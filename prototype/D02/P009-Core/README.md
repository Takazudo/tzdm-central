# Gate Fingerprint · P009-Core

**Physical hold · Hardware tests NOT RUN**

Start with Core for an exact rhythmic signature. Keep B for the separate task of measuring resemblance.

## Try this phrase

Read BIT0 through BIT3 from newest to oldest. Set HI, HI, LO, HI for 1101. The upper LO means zero and the lower HI means one. After CLEAR feed DATA values 1, 0, 1, 1. Monitor CV on a filter and MATCH on a drum. Expect 1000, 0100, 1010 and 1101. With all weights full the last CV is nominally 3.75 V and the drum should strike once.

Set the word first. As the pattern shifts, slide AGE2 in the same column as BIT2. The lamp follows its weight even when the bit is zero. Changing BIT2 alone cannot shift history.

## Compare fronts

Compact saves 5 HP against Play and 5 HP against the earlier 14 HP sketch. The fixed left-to-right reading order keeps finger travel short. Play tests whether the lower levers help players who trim from the bottom.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 9 HP · 45.32 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 14 HP · 70.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

The target word sits above four age weights, with NOW always first. Input sockets gather under the newest end.

Check CLEAR and CLK together. Their calculated grip gap is 0.2 mm against a 0.1 mm minimum.

Separate the CV and MATCH leads. Bring DATA, CLK and CLEAR forward of both plugs and gather them to the left. Compact’s closest lower plugs are CV and MATCH. At 23.7 mm pitch, Ø10 mm bodies leave 13.7 mm in projection. That spacing alone cannot establish a cable route. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

Each switch drops below its weight. The oldest pair stays at right while all inputs move left.

Check AGE1 and AGE2 together. Their calculated grip gap is 1.8 mm against a 0.1 mm minimum.

Hang CLEAR below CLK at left and take MATCH down from the far right. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Patch DATA and MATCH and flip BIT2 at both AGE2 stops. Reject if BIT1 moves or the switch itself fires MATCH. Hold levers stable for 50 ms before the next clock to separate contact bounce from a shifted word.

Both arrangements use the same 13 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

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
| Readout | CV | Quarter sum of active weights | Readback |
| Readout | MATCH | Pulse for all four agreements | Readback |

[Signal diagram and timing](../../C02/P009-Core.md) · [Parts for one instrument](../../C02/P009-Core-bom.md) · [Individual parts](../../C02/P009-Core.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iDATA / neighbour · 0.2 / 0.05 | iCLEAR / neighbour · 0.4 / 0.05 |
| body | iDATA / support · 0.35 / 0.05 | iCLEAR / support · 0.55 / 0.05 |
| column | iCLEAR / oMATCH · 20.0 / 13.68 | iCLEAR / iCLK · 23.0 / 13.68 |
| drape | iDATA / sNOW · 15.255494 / 0.1 | iCLK / sNOW · 7.1 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBIT3 LO / tBIT3 BIT3 · 0.7141 / 0.05 | tBIT3 LO / tBIT3 BIT3 · 0.7141 / 0.05 |
| legend | tBIT0 LO / tBIT0 · 0.1362 / 0.05 | tBIT0 LO / tBIT0 · 0.1362 / 0.05 |
| motion | sAGE1 / sAGE2 · 4.6 / 0.1 | sAGE1 / sAGE2 · 6.1 / 0.1 |
| pitch | sAGE1 / sAGE2 · 11.3 / 9.7 | sAGE1 / sAGE2 · 12.8 / 9.7 |
| plug | iCLEAR / iCLK · 0.2 / 0.1 | iCLK / sNOW · 6.25 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLEAR / iCLK · 0.2 / 0.1 | sAGE1 / sAGE2 · 1.8 / 0.1 |
| screw | tBIT3 / M3-1 · 4.3 / 0.05 | oCV / M3-2 · 10.476721 / 0.05 |
| span | sNOW / tBIT0 · 54.55 / 0 | sNOW / tBIT0 · 51.55 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 35.063371 / 12 | jack shoulders · 105.344008 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 5 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 5 | 25.0 | column · iCLEAR / iCLK · 0.0 / 13.68 | reach · sAGE1 / sAGE2 · -6.4802 / 0.1 |
| 6 | 30.0 | column · iCLEAR / iCLK · 0.0 / 13.68 | reach · sAGE1 / sAGE2 · -5.5763 / 0.1 |
| 7 | 35.16 | column · iCLEAR / iCLK · 0.0 / 13.68 | reach · sAGE1 / sAGE2 · -4.6434 / 0.1 |
| 8 | 40.3 | column · iCLEAR / iCLK · 0.0 / 13.68 | reach · sAGE1 / sAGE2 · -3.7142 / 0.1 |
| 9 | 45.32 | — | reach · sAGE1 / sNOW · -2.8066 / 0.1 |
| 10 | 50.5 | — | reach · sAGE1 / sAGE2 · -1.8701 / 0.1 |
| 11 | 55.48 | — | reach · sAGE1 / sAGE2 · -0.9697 / 0.1 |
| 12 | 60.6 | — | adjacent · iCLEAR / neighbour · -0.378 / 0.05 |
| 13 | 65.64 | — | adjacent · iCLEAR / neighbour · 0.0064 / 0.05 |

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
