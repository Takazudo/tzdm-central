# Sorted Arpeggio · P006-A

**Physical hold · Hardware tests NOT RUN**

Keep A for contrary motion from a single tuning gesture. Core needs another instrument to supply the answer.

## Try this phrase

Patch CV and OPP to separate voices, sharing HIT. With SPAN full set 4, 1, 3, 2 V and choose DN before the first clock. Expect CV to fall 4 to 1 while OPP rises 1 to 4. Accent with TOP on hit one. Reverse direction for the next lap and check that the accent moves to hit four.

Park SPAN and move NOTE2 past NOTE3 while listening to both lines. Reach from NOTE4 to DESC between captures. The red lamps show the chord under your hand, even when the two readers visit different notes.

## Compare fronts

Compact saves 5 HP against Play and 3 HP against the earlier 12 HP sketch. The short voice pair leaves room to reverse direction above NOTE4. Play separates the trigger leads from the clock hand.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 9 HP · 45.32 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 14 HP · 70.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

The answer sits beside CV below the transport. HIT shares the upper jack row so the bottom three can be read as a pair and its accent.

Check NOTE1 and NOTE2 together. Their calculated grip gap is 0.2 mm against a 0.1 mm minimum.

Connect CV and OPP as a pair, then TOP. Let CLK fall left. Bring RESET and HIT forward of the voice and accent plugs. Compact’s closest lower plugs are CV and OPP. At 13.7 mm pitch, Ø10 mm bodies leave 3.7 mm in projection. A Ø4 mm cord would need another 0.3 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

The two voices lead one continuous output row, then HIT and TOP. Direction stays over the high-numbered end of the bank.

Check NOTE1 and NOTE2 together. Their calculated grip gap is 3.6 mm against a 0.1 mm minimum.

Route incoming clocks left. Follow the two leftmost bottom leads to the two oscillators. Carry upper leads forward of any plugs below. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Hold two pitches equal. Check both outputs on all four clocks and the reversed index through the tie. Reject if touching DESC moves NOTE4, if a voice drops a hit or if TOP follows OPP.

Both arrangements use the same 12 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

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
| Counterpoint | CV | Captured rank voltage | Voice and cues |
| Transport | HIT | Pulse per rank | Voice and cues |
| Counterpoint | TOP | Pulse on highest rank including first descending hit | Voice and cues |
| Counterpoint | OPP | Voltage at complementary rank | Voice and cues |

[Signal diagram and timing](../../C02/P006-A.md) · [Parts for one instrument](../../C02/P006-A-bom.md) · [Individual parts](../../C02/P006-A.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sNOTE1 / neighbour · 0.3 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | iCLK / support · 0.55 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / oCV · 21.0 / 13.68 | iCLK / iRESET · 23.0 / 13.68 |
| drape | iCLK / sNOTE1 · 12.25405 / 0.1 | iCLK / sNOTE1 · 8.1 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDESC UP / tDESC DESC · 0.7285 / 0.05 | tDESC UP / tDESC DESC · 0.7285 / 0.05 |
| legend | tDESC UP / tDESC · 0.12465 / 0.05 | tDESC UP / tDESC · 0.12465 / 0.05 |
| motion | sNOTE1 / sNOTE2 · 4.5 / 0.1 | sNOTE1 / sNOTE2 · 7.9 / 0.1 |
| pitch | sNOTE1 / sNOTE2 · 11.2 / 9.7 | sNOTE1 / sNOTE2 · 14.6 / 9.7 |
| plug | iCLK / iRESET · 3.7 / 0.1 | oCV / oOPP · 5.6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sNOTE1 / sNOTE2 · 0.2 / 0.1 | sNOTE1 / sNOTE2 · 3.6 / 0.1 |
| screw | tDESC / M3-1 · 5.3 / 0.05 | tDESC / M3-1 · 5.673581 / 0.05 |
| span | tDESC / sNOTE4 · 53.546502 / 0 | tDESC / sNOTE4 · 54.093787 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 40.175397 / 12 | jack shoulders · 104.519663 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 5 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 5 | 25.0 | column · iCLK / iRESET · 0.0 / 13.68 | column · oCV / oOPP · 0.0 / 13.68 |
| 6 | 30.0 | column · iCLK / iRESET · 0.0 / 13.68 | column · oCV / oOPP · 0.0 / 13.68 |
| 7 | 35.16 | reach · sNOTE2 / sNOTE3 · -2.3109 / 0.1 | column · oCV / oOPP · 0.0 / 13.68 |
| 8 | 40.3 | reach · sNOTE1 / sNOTE2 · -1.0406 / 0.1 | column · oCV / oOPP · 0.0 / 13.68 |
| 9 | 45.32 | — | reach · sNOTE1 / sNOTE2 · -1.6544 / 0.1 |
| 10 | 50.5 | — | adjacent · sNOTE4 / neighbour · -1.2203 / 0.05 |
| 11 | 55.48 | — | adjacent · sNOTE4 / neighbour · -0.7983 / 0.05 |
| 12 | 60.6 | — | adjacent · iCLK / neighbour · -0.378 / 0.05 |
| 13 | 65.64 | — | adjacent · iCLK / neighbour · 0.0064 / 0.05 |

**Fixed timing column**

At 13 HP, hold the incoming sockets at x = 5.4 mm. Multiply every other Play x by the trial width divided by the Play width and round to four decimal places. All four views render. The sNOTE1 / sNOTE2 grip gap is 2.5359 mm. Keep the wider Play comparison for crossing adjacent pitches. Its extra HP opens that gap to 3.6 mm. The narrower arrangement remains viable on screen.

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
