# Slope Distortion · B · Mark only the rising limit

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Bring GAIN up on a 40 Hz square, set UP slow and DOWN fast, and keep RASP low. Send SIGN to a gate monitor alongside ROUND. Exchange the slopes, then substitute a gentle triangle.

Look for high only near positive current limiting. A falling limit, a gentle in-range climb and idle should all read low. Compare gate width with the steepest part of the rise, excluding the settling tail.

UP and DOWN lamps show manual requests alone. RASP lights on positive returned signal. A dark return can still carry negative edges.

**Choose by ear.** Keep B when the attack should cue another voice. Core offers no event. The threshold senses steering voltage and may miss real limiting or fire on idle offset.

## Compare the same patch

Compact at 7 HP saves 9 HP against Play and 5 HP against the earlier 12 HP sketch. The 12.45 mm opposing pair keeps its CVs within 0.8 mm of the corresponding track axes. Play isolates RASP and avoids stacked cables during output swaps.

**Try on both fronts.** Fit U-CV, D-CV and SIGN. Exchange UP and DOWN with two fingers, hold RASP by eye and follow SIGN back from the monitor. Reject a lead that masks either CV or a gate stuck high after muting IN.

### Compact · 7 HP · 35.16 × 128.5 mm

Trace UP and DOWN to U-CV and D-CV below the GAIN row. RASP ends the high bank. IN and MIX occupy the next row after the CVs. ROUND and EDGES sit below the gaps. Look for the red SIGN above U-CV. The offset U-CV name sits just right of the SIGN lead.

Read rows from the top, left to right. Seat the bottom sends first. Keep the CVs parallel and drop their leads over IN and MIX, clear of the lower names. SIGN → U-CV → D-CV → IN → MIX → ROUND → EDGES.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 16 HP · 80.9 × 128.5 mm

Separate RASP by a vacant lane and lift it 14 mm above the slope pair. GAIN moves above the rise control. SIGN ends the row beyond MIX.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → U-CV → D-CV → ROUND → EDGES → MIX → SIGN.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Signal flow and 11 controls](../../C09/P045-B.md) · [Parts by instance](../../C09/P045-B.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

## Read the controls

Both drawings retain the same printed names. Positions below run from up to down. The contours pick out paths from the linked diagram. Block names in the study trace internal steps.

| Name | Role | Function |
| --- | --- | --- |
| UP | unipolar fader | Raise positive slope ceiling |
| DOWN | unipolar fader | Raise negative slope magnitude |
| RASP | unipolar fader | Return more of the lost edge to MIX |
| GAIN | continuous | Raise tracking target from zero to the input |
| IN | input | Source before GAIN |
| U-CV | input | Add to UP |
| D-CV | input | Add to DOWN |
| ROUND | output | Tracking result |
| EDGES | output | Target less ROUND before any gating |
| MIX | output | Sum ROUND and the RASP return at half level |
| SIGN | output | High on positive current limiting only |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.1 / 0.05 | iIN / neighbour · 1 / 0.05 |
| body | iIN / support · 0.25 / 0.05 | iIN / support · 1.15 / 0.05 |
| column | iD-CV / oMIX · 15 / 13.68 | — |
| drape | iD-CV / kGAIN · 6.74852 / 0.1 | iD-CV / sDOWN · 31.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kGAIN GAIN / iD-CV D-CV · 0.7476 / 0.05 | oROUND ROUND / oEDGES EDGES · 2.2934 / 0.05 |
| legend | iD-CV D-CV / iD-CV · 0.6044 / 0.05 | iD-CV D-CV / iD-CV · 0.6044 / 0.05 |
| motion | sDOWN / sRASP · 4.7 / 0.1 | sDOWN / sUP · 4.784 / 0.1 |
| pitch | sDOWN / sRASP · 11.4 / 9.7 | sDOWN / sUP · 11.484 / 9.7 |
| plug | iD-CV / iU-CV · 3.8 / 0.1 | iD-CV / oROUND · 1.483 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDOWN / sRASP · 0.4 / 0.1 | sDOWN / sUP · 0.484 / 0.1 |
| screw | sRASP / M3-1 · 6.25 / 0.05 | iIN / M3-2 · 8.5 / 0.05 |
| span | sUP / sDOWN · 72.0568 / 0 | sUP / sDOWN · 72.4096 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 51.3969 / 12 | jack shoulders · 68.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 5 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sDOWN / sRASP fails reach. | sDOWN / sRASP · -2.8942 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sDOWN / sRASP fails reach. | sDOWN / sRASP · -1.2731 / 0.1 |
