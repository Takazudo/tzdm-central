# Restless Latch · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch STATE to a kick envelope and SHADE to brightness. Tune LOW near 4 V and HIGH near 1 V by ear, set LOCK short and alternate PUSH slowly with NOISE down. Add NOISE for unscheduled changes.

A high gate should now darken the sound. LOW and HIGH name the states, so their voltages can cross. Core has fixed destinations.

**Curation.** Keep for an inverted accent without a second voltage processor.

Watch NOISE, WALL, GLIDE, LOW, HIGH. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 9 HP. It saves 9 HP against the 18 HP sketch and 5 HP against Play. Read the destinations below the two switching strokes. Ride LOW against HIGH with a second finger. The right column separates GLIDE, BIAS and LOCK. Compare the 14 HP Play front. Cross from the switching bank into a separate LOW and HIGH pair. Follow their ends toward a lower GLIDE at the right seam. BIAS remains under WALL.

**Try on both.** Hold GLIDE midway. Work WALL against BIAS with PUSH and STATE plugged, then move only the inactive target with a finger on its partner. Reject a shifted glide, a snag or a change of the settled shade before the next flip.

Simultaneous reaches through full travel · WALL + BIAS and LOW + HIGH.

### Compact · 9 HP · 45.32 × 128.5 mm

Read the destinations below the two switching strokes. Ride LOW against HIGH with a second finger. The right column separates GLIDE, BIAS and LOCK. Read across the foot (PUSH → STATE → SHADE). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP · 70.8 × 128.5 mm

Cross from the switching bank into a separate LOW and HIGH pair. Follow their ends toward a lower GLIDE at the right seam. BIAS remains under WALL. Read down the left edge (PUSH → STATE → SHADE). Patch from the bottom up, dressing each upper cord left of the next plug.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P075-A.md) · [Parts](../../C15/P075-A.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 10 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTL30-10R0-103B2 | 5 | NOISE, WALL, GLIDE, LOW, HIGH |
| PTV09A-4025F-B104 | 1 | LOCK |
| PTV09A-4225F-B103 | 1 | BIAS |
| HYCW-PJ301CM-146B | 1 | PUSH |
| HYCW-PJ301CM-146B | 2 | STATE, SHADE |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sLOW / neighbour · 1 / 0.05 | iPUSH / neighbour · 0.2306 / 0.05 |
| body | iPUSH / support · 0.77 / 0.05 | iPUSH / support · 0.3806 / 0.05 |
| centre | bBIAS / label mask · 1.9 / 0.05 | bBIAS / label mask · 11.2996 / 0.05 |
| column | — | oSHADE / oSTATE · 26 / 13.68 |
| drape | iPUSH / sLOW · 7.75819 / 0.1 | iPUSH / sNOISE · 5.0161 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sHIGH HIGH / oSTATE STATE · 1.1116 / 0.05 | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 |
| legend | iPUSH PUSH / iPUSH · 0.6404 / 0.05 | oSHADE SHADE / kLOCK · 0.1155 / 0.05 |
| motion | sHIGH / sLOW · 5.8 / 0.1 | sHIGH / sLOW · 4.5084 / 0.1 |
| pitch | sHIGH / sLOW · 12.5 / 9.7 | sGLIDE / sHIGH · 10.2744 / 9.7 |
| plug | iPUSH / oSTATE · 3 / 0.1 | iPUSH / sNOISE · 4.46465 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOCK / sHIGH · 1.5 / 0.1 | sHIGH / sLOW · 0.2084 / 0.1 |
| screw | sGLIDE / M3-1 · 6.26366 / 0.05 | sHIGH / M3-1 · 9.63115 / 0.05 |
| span | sWALL / bBIAS · 55.1145 / 0 | sWALL / bBIAS · 47.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 28 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 6 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iPUSH / oSTATE fails column. | iPUSH / oSTATE · 0 / 13.68 |
| Compact | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kLOCK / sHIGH fails reach. | kLOCK / sHIGH · -2.0869 / 0.1 |
| Compact | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kLOCK / sHIGH fails reach. | kLOCK / sHIGH · -0.2723 / 0.1 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sHIGH / sLOW fails reach. | sHIGH / sLOW · -6.2507 / 0.1 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -6 / 0.05 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -6 / 0.05 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -6 / 0.05 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -5.08 / 0.05 |
| Play | 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -3.8055 / 0.05 |
| Play | 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -2.495 / 0.05 |
| Play | 13 | same bank at reduced pitch, 65.64 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -1.2051 / 0.05 |

An extra 8 HP trial held the LOW and HIGH centres at (5.58, 82) and (16.72, 82), BIAS at (31.2, 64.5) and LOCK at (31.2, 89). The LOCK pinch and HIGH stroke overlap by 0.02 mm against a required 0.10 mm gap. Keep the extra width and raise the destinations to clear the lower legends.
