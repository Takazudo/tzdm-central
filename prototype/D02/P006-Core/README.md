# Sorted Arpeggio · P006-Core

**Physical hold · Hardware tests NOT RUN**

Start here for a one-handed chord rewrite. A second melody would obscure the moment the new chord takes over.

## Try this phrase

Drive an oscillator from CV and its envelope from HIT. Set SPAN full and DESC to UP. After RESET, clock 4, 1, 3 and 2 V on NOTE1–4. Listen for 1, 2, 3, 4. Pull NOTE1 to 0.5 V after the first hit. The next lap should start at 0.5 and finish at 3. TOP marks the main voice’s highest rank.

Leave the two settings alone. Slide NOTE2 above NOTE3 near the upper stops, then glance at their red lamps. They follow the live settings while the sounding chord stays captured.

## Compare fronts

Compact saves 5 HP against Play and 3 HP against the earlier 12 HP sketch. The 11.2 mm middle pitch keeps the crossing within a short slide. Try Play first if two fingers brush at the top.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 9 HP · 45.32 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 14 HP · 70.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

The four pitches form one row. SPAN and DESC occupy opposite corners above it. Clock and reset sit on a separate tier above the three outputs.

Check NOTE1 and NOTE2 together. Their calculated grip gap is 0.2 mm against a 0.1 mm minimum.

Fit CV, HIT and TOP first. Bring CLK and RESET forward of the three plug bodies, then down. Compact’s closest lower plugs are CV and HIT. At 16.8 mm pitch, Ø10 mm bodies leave 6.8 mm in projection. That spacing alone cannot establish a cable route. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The timing pair moves to the left. A 14.6 mm pitch opens the crossing between NOTE2 and NOTE3.

Check NOTE1 and NOTE2 together. Their calculated grip gap is 3.6 mm against a 0.1 mm minimum.

Keep the clock bundle left of NOTE1. Take the outer TOP lead down beside the oscillator lead group. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Cross the middle pair with all five leads fitted. Reject a nudged DESC or a mid-lap pitch substitution. Repeat with equal notes and count four HIT pulses. Noise can swap near ties, so check the captured values too.

Both arrangements use the same 11 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Tuning | SPAN | Set full fader voltage for the next capture | Tuning |
| Read direction | DESC · UP / DN | Read low first / high first, sampled at lap start | Read direction |
| Chord | NOTE1 | Tune note 1 | Chord |
| Chord | NOTE2 | Tune note 2 | Chord |
| Chord | NOTE3 | Tune note 3 | Chord |
| Chord | NOTE4 | Tune note 4 | Chord |
| Transport | CLK | Advance rank or capture a new lap | Incoming leads |
| Transport | RESET | Priority reset while high | Incoming leads |
| Pitch and cues | CV | Captured rank voltage | Voice and cues |
| Pitch and cues | HIT | Pulse per rank | Voice and cues |
| Pitch and cues | TOP | Pulse on highest rank including first descending hit | Voice and cues |

[Signal diagram and timing](../../C02/P006-Core.md) · [Parts for one instrument](../../C02/P006-Core-bom.md) · [Individual parts](../../C02/P006-Core.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sNOTE1 / neighbour · 0.3 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | oCV / support · 0.95 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / oCV · 21.0 / 13.68 | iCLK / iRESET · 23.0 / 13.68 |
| drape | iRESET / sNOTE3 · 12.612248 / 0.1 | iCLK / sNOTE1 · 8.1 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDESC UP / tDESC DESC · 0.7285 / 0.05 | tDESC UP / tDESC DESC · 0.7285 / 0.05 |
| legend | tDESC UP / tDESC · 0.12465 / 0.05 | tDESC UP / tDESC · 0.12465 / 0.05 |
| motion | sNOTE1 / sNOTE2 · 4.5 / 0.1 | sNOTE1 / sNOTE2 · 7.9 / 0.1 |
| pitch | sNOTE1 / sNOTE2 · 11.2 / 9.7 | sNOTE1 / sNOTE2 · 14.6 / 9.7 |
| plug | oCV / oHIT · 6.8 / 0.1 | iRESET / sNOTE1 · 7.25 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sNOTE1 / sNOTE2 · 0.2 / 0.1 | sNOTE1 / sNOTE2 · 3.6 / 0.1 |
| screw | tDESC / M3-1 · 5.3 / 0.05 | tDESC / M3-1 · 5.673581 / 0.05 |
| span | sNOTE2 / sNOTE3 · 72.508617 / 0 | sNOTE2 / sNOTE3 · 71.185654 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 33.733663 / 12 | jack shoulders · 104.519663 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 5 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 5 | 25.0 | column · oCV / oHIT · 0.0 / 13.68 | column · oCV / oHIT · 0.0 / 13.68 |
| 6 | 30.0 | reach · sNOTE1 / sNOTE2 · -3.5861 / 0.1 | reach · sNOTE1 / sNOTE2 · -4.8136 / 0.1 |
| 7 | 35.16 | reach · sNOTE2 / sNOTE3 · -2.3109 / 0.1 | reach · sNOTE1 / sNOTE2 · -3.7495 / 0.1 |
| 8 | 40.3 | reach · sNOTE1 / sNOTE2 · -1.0406 / 0.1 | reach · sNOTE1 / sNOTE2 · -2.6896 / 0.1 |
| 9 | 45.32 | — | reach · sNOTE1 / sNOTE2 · -1.6544 / 0.1 |
| 10 | 50.5 | — | adjacent · sNOTE4 / neighbour · -1.2203 / 0.05 |
| 11 | 55.48 | — | adjacent · sNOTE4 / neighbour · -0.7983 / 0.05 |
| 12 | 60.6 | — | adjacent · iCLK / neighbour · -0.378 / 0.05 |
| 13 | 65.64 | — | adjacent · iCLK / neighbour · 0.0064 / 0.05 |

**Fixed timing column**

At 13 HP, hold the incoming sockets at x = 5.4 mm. Multiply every other Play x by the trial width divided by the Play width and round to four decimal places. All four views render. The sNOTE1 / sNOTE2 grip gap is 2.5359 mm. Keep the wider Play comparison for crossing adjacent pitches. Its extra HP opens that gap to 3.6 mm. The narrower arrangement remains viable on screen.

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
