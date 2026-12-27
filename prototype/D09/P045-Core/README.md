# Slope Distortion · Core · Trade a soft attack for a soft release

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Bring GAIN up from zero on a ±2 V square at IN. Leave RASP just open. Start UP low and DOWN high, then exchange their positions in one gesture. Monitor ROUND and EDGES before listening to MIX.

The long ramp should change sides. Compare 25 and 50 Hz at equal height. Look for the same volts per millisecond, then a fading EDGES trace on each long plateau.

UP and DOWN lamps show manual requests alone. RASP lights on positive returned signal. A dark return can still carry negative edges.

**Choose by ear.** Start with Core for independent slopes and a continuous residual. Unlike LOCK it never windows the rasp. Check centring and ringing near the target.

## Compare the same patch

Compact at 8 HP saves 6 HP against Play and 2 HP against the earlier 10 HP sketch. The 14 mm opposing pair and aligned CVs protect the reversal. Play isolates RASP and avoids stacked cables during output swaps.

**Try on both fronts.** Fit U-CV and D-CV with two stationary zero sources. Reverse the steep side with two fingers while watching RASP. Reject a moved return or crossed leads that make the direction uncertain. Add positive CV to one side at a time.

### Compact · 8 HP · 40.3 × 128.5 mm

UP and DOWN lead straight to U-CV and D-CV below the GAIN row. RASP ends the high bank. MIX ends the CV row. ROUND and EDGES sit below the gaps.

Read rows from the top, left to right. Seat the bottom sends first. Keep U-CV and D-CV parallel and straight down. Follow the offset U-CV name down to the left socket. IN → U-CV → D-CV → MIX → ROUND → EDGES.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 14 HP · 70.8 × 128.5 mm

Separate RASP by a vacant lane and lift it 14 mm above the slope pair. GAIN moves above the rise control.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → U-CV → D-CV → ROUND → EDGES → MIX.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

architecture/dimensions.mdx · project panel table

[Signal flow and 10 controls](../../C09/P045-Core.md) · [Parts by instance](../../C09/P045-Core.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sUP / neighbour · 0.5 / 0.05 | iIN / neighbour · 1 / 0.05 |
| body | iIN / support · 1.15 / 0.05 | iIN / support · 1.15 / 0.05 |
| column | iD-CV / oEDGES · 20 / 13.68 | — |
| drape | iIN / kGAIN · 4 / 0.1 | iD-CV / sDOWN · 31.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iU-CV U-CV / iD-CV D-CV · 1.8552 / 0.05 | oROUND ROUND / oEDGES EDGES · 2.5704 / 0.05 |
| legend | iD-CV D-CV / iD-CV · 0.6044 / 0.05 | iD-CV D-CV / iD-CV · 0.6044 / 0.05 |
| motion | sDOWN / sRASP · 7.3 / 0.1 | sDOWN / sUP · 5.06 / 0.1 |
| pitch | sDOWN / sRASP · 14 / 9.7 | sDOWN / sUP · 11.76 / 9.7 |
| plug | iD-CV / iU-CV · 4 / 0.1 | iD-CV / iU-CV · 1.76 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / kGAIN · 1 / 0.1 | sDOWN / sUP · 0.76 / 0.1 |
| screw | sRASP / M3-1 · 7.25 / 0.05 | iIN / M3-2 · 8.5 / 0.05 |
| span | sUP / sDOWN · 71.4404 / 0 | sUP / sDOWN · 72.3114 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 45.1774 / 12 | jack shoulders · 58.8 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 5 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iD-CV / iU-CV fails column. | iD-CV / iU-CV · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN / kGAIN fails reach. | iIN / kGAIN · -2.8337 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iIN / kGAIN fails reach. | iIN / kGAIN · -0.9131 / 0.1 |
