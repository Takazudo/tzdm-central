# Sorted Arpeggio · P006-B

**Physical hold · Hardware tests NOT RUN**

Choose B when a second player should supply the next chord. Changing SPAN alone on Core cannot replace four independent notes.

## Try this phrase

Set DESC to UP and start on FDR. Feed CV1–3 with 3, 1 and 4 V. Leave CV4 empty. Throw SOURCE to EXT after hit two. At the following capture listen for 0, 1, 3 and 4 V through CV with four separate HIT pulses. Lower SPAN and repeat. The external tones should keep their scale.

Prepare the four faders during the external lap. Read their red lamps as a preview of the local bank. Reach for SOURCE with NOTE1 held steady, then cross NOTE2 and NOTE3 before returning to FDR.

## Compare fronts

Compact saves 5 HP against Play and 4 HP against the earlier 14 HP sketch. A contiguous input row wins space with only 0.1 mm of grip clearance between plugs. Play makes substitution by column easier to trace.

| Arrangement | Width | Equal scale views |
| --- | --- | --- |
| Compact | 10 HP · 50.5 mm | [Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg) |
| Play | 15 HP · 75.8 mm | [Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg) |

## What to reach for

**Compact**

SOURCE separates SPAN from DESC. Four neighbouring chord sockets follow CLK at the bottom. RESET and all three outputs rise one tier.

Check CLK and CV1 together. Their calculated grip gap is 0.1 mm against a 0.1 mm minimum.

Patch CLK and CV1–4 first. Bring RESET, HIT, CV and TOP forward of the lower plugs. Trace the single red CV lead separately from the four black inputs. Compact’s closest lower plugs are CLK and CV1. At 10.1 mm pitch, Ø10 mm bodies leave 0.1 mm in projection. A Ø4 mm cord would need another 3.9 mm to pass through that gap. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Play**

Each external tone sits directly below its own local alternative. Clock and reset clear the left edge of the bank.

Check SPAN and SOURCE together. Their calculated grip gap is 1.5 mm against a 0.1 mm minimum.

Keep the timing pair at the left seam. Bring CV1–4 forward of the output plugs before gathering the chord leads. The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion access with all leads fitted. Reject a blocked release or a hidden control name.

**Proposed rejection test**

Fit a grounded lead to CV4 for the full-cable trial. Reject a shared throw of SOURCE and DESC, any missing zero-note HIT or a change before the next capture. An unsettled lever can defer the change a lap.

Both arrangements use the same 16 controls. Read switch positions from top to bottom. The percentages and voltages in the patch are proposed settings or ideal results.

| Group in Compact | Printed control | Function | Group in Play |
| --- | --- | --- |
| Tuning | SPAN | Set full fader voltage for the next capture | Tuning |
| Read direction | DESC · UP / DN | Read low first / high first, sampled at lap start | Read direction |
| Chord | NOTE1 | Tune note 1 | Chord |
| Chord | NOTE2 | Tune note 2 | Chord |
| Chord | NOTE3 | Tune note 3 | Chord |
| Chord | NOTE4 | Tune note 4 | Chord |
| Clock and external chord | CLK | Advance rank or capture a new lap | Incoming leads |
| Reset and rank | RESET | Priority reset while high | Incoming leads |
| Reset and rank | CV | Captured rank voltage | Voice and cues |
| Reset and rank | HIT | Pulse per rank | Voice and cues |
| Reset and rank | TOP | Pulse on highest rank including first descending hit | Voice and cues |
| Clock and external chord | CV1 | External chord tone 1 | External chord |
| Clock and external chord | CV2 | External chord tone 2 | External chord |
| Clock and external chord | CV3 | External chord tone 3 | External chord |
| Clock and external chord | CV4 | External chord tone 4 | External chord |
| Bank choice | SOURCE · FDR / EXT | Capture NOTE bank / CV jacks at the next lap | Bank choice |

[Signal diagram and timing](../../C02/P006-B.md) · [Parts for one instrument](../../C02/P006-B-bom.md) · [Individual parts](../../C02/P006-B.csv)

## Margins in mm

Read each pair as actual / required. Span gives the remaining allowance within 105 mm. The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.05 / 0.05 | iCLK / neighbour · 0.4 / 0.05 |
| body | iCLK / support · 0.2 / 0.05 | iCLK / support · 0.55 / 0.05 |
| column | iCLK / iRESET · 22.0 / 13.68 | iCV1 / oCV · 22.0 / 13.68 |
| drape | oCV / sNOTE3 · 11.271588 / 0.1 | iCLK / sNOTE1 · 8.1 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSOURCE FDR / tSOURCE SOURCE · 0.7145 / 0.05 | tSOURCE FDR / tSOURCE SOURCE · 0.7145 / 0.05 |
| legend | tDESC UP / tDESC · 0.12465 / 0.05 | tDESC UP / tDESC · 0.12465 / 0.05 |
| motion | sNOTE1 / sNOTE2 · 5.4 / 0.1 | kSPAN / tSOURCE · 7.6 / 0.1 |
| pitch | sNOTE1 / sNOTE2 · 12.1 / 9.7 | sNOTE1 / sNOTE2 · 14.6 / 9.7 |
| plug | iCLK / iCV1 · 0.1 / 0.1 | iCV1 / iCV2 · 4.6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / iCV1 · 0.1 / 0.1 | kSPAN / tSOURCE · 1.5 / 0.1 |
| screw | tDESC / M3-1 · 5.32592 / 0.05 | tDESC / M3-1 · 7.655633 / 0.05 |
| span | tSOURCE / sNOTE1 · 49.429302 / 0 | tSOURCE / sNOTE1 · 49.554509 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 41.636793 / 12 | jack shoulders · 107.44003 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width trials

The rear rectangles alone first fit by area at 6 HP. Each trial compresses only horizontal spacing in the named arrangement. Different groupings can change these results. The largest deficit in each trial appears below. Find the exact positions and sources in [the records](../records.json) and [the width table](../../panel-tools/widths.py).

| HP | Width in mm | Compact limit in mm | Play limit in mm |
| --- | --- | --- | --- |
| 6 | 30.0 | column · iCLK / iCV1 · 0.0 / 13.68 | column · iCV1 / iCV2 · 0.0 / 13.68 |
| 7 | 35.16 | column · iCLK / iCV1 · 0.0 / 13.68 | column · iCV1 / iCV2 · 0.0 / 13.68 |
| 8 | 40.3 | column · iCLK / iCV1 · 0.0 / 13.68 | column · iCV1 / iCV2 · 0.0 / 13.68 |
| 9 | 45.32 | column · iCLK / iCV1 · 0.0 / 13.68 | column · iCV1 / iCV2 · 0.0 / 13.68 |
| 10 | 50.5 | — | reach · kSPAN / tSOURCE · -3.5066 / 0.1 |
| 11 | 55.48 | — | reach · kSPAN / tSOURCE · -2.5212 / 0.1 |
| 12 | 60.6 | — | reach · kSPAN / tSOURCE · -1.5079 / 0.1 |
| 13 | 65.64 | — | reach · kSPAN / tSOURCE · -0.5105 / 0.1 |
| 14 | 70.8 | — | adjacent · iCLK / neighbour · 0.0438 / 0.05 |

**Fixed timing column**

At 14 HP, hold the incoming sockets at x = 5.4 mm. Multiply every other Play x by the trial width divided by the Play width and round to four decimal places. All four views render. The kSPAN / tSOURCE grip gap is 0.5105 mm. Keep the wider Play comparison for switching banks beside SPAN. Its extra HP opens that gap to 1.5 mm. The narrower arrangement remains viable on screen.

[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)
