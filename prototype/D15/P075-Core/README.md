# Restless Latch · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send STATE to an envelope and SHADE to a filter. Click BIAS, set LOCK short and GLIDE halfway. With NOISE down, ramp PUSH across both thresholds. Add NOISE and raise WALL until attacks become scarce.

STATE marks each decision while SHADE travels to the new value. Unlike a redraw, this two-state texture needs no clock.

**Curation.** Start here when the rate of change and the time to settle need separate hands.

Watch NOISE, WALL, GLIDE. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 5 HP against the 12 HP sketch and 4 HP against Play. Move from NOISE through WALL to GLIDE. Reach down left for BIAS and farther right for LOCK. Use the centre socket to follow the gate. Compare the 11 HP Play front. Find GLIDE lower than the switching pair. Follow WALL straight down to BIAS. Leave LOCK near the foot beside the output stack.

**Try on both.** With PUSH and STATE seated, nudge WALL while touching BIAS. Reject a moved GLIDE. Compare dwell counts at two wall heights, then change only GLIDE. A high wall can pin one state.

Simultaneous reaches through full travel · WALL + BIAS.

### Compact · 7 HP · 35.16 × 128.5 mm

Move from NOISE through WALL to GLIDE. Reach down left for BIAS and farther right for LOCK. Use the centre socket to follow the gate. Read across the foot (PUSH → STATE → SHADE). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

Find GLIDE lower than the switching pair. Follow WALL straight down to BIAS. Leave LOCK near the foot beside the output stack. Read down the left edge (PUSH → STATE → SHADE). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P075-Core.md) · [Parts](../../C15/P075-Core.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 8 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTL30-10R0-103B2 | 3 | NOISE, WALL, GLIDE |
| PTV09A-4025F-B104 | 1 | LOCK |
| PTV09A-4225F-B103 | 1 | BIAS |
| HYCW-PJ301CM-146B | 1 | PUSH |
| HYCW-PJ301CM-146B | 2 | STATE, SHADE |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | bBIAS / neighbour · 0.4 / 0.05 | iPUSH / neighbour · 0.6 / 0.05 |
| body | sGLIDE / support · 0.9 / 0.05 | iPUSH / support · 0.75 / 0.05 |
| centre | bBIAS / label mask · 4.9 / 0.05 | bBIAS / label mask · 11.2996 / 0.05 |
| column | — | oSHADE / oSTATE · 26 / 13.68 |
| drape | kLOCK / oSHADE · 15.2086 / 0.1 | iPUSH / sNOISE · 5.9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 |
| legend | iPUSH PUSH / iPUSH · 0.6404 / 0.05 | iPUSH PUSH / iPUSH · 0.6404 / 0.05 |
| motion | sGLIDE / sWALL · 4.8 / 0.1 | bBIAS / sGLIDE · 5.65 / 0.1 |
| pitch | sGLIDE / sWALL · 11.5 / 9.7 | sGLIDE / sWALL · 15 / 9.7 |
| plug | iPUSH / oSTATE · 1.5 / 0.1 | iPUSH / sNOISE · 5.32927 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sGLIDE / sWALL · 0.5 / 0.1 | bBIAS / sGLIDE · 0.5 / 0.1 |
| screw | sGLIDE / M3-1 · 6.25 / 0.05 | oSHADE / M3-2 · 11.5 / 0.05 |
| span | sWALL / bBIAS · 54.1014 / 0 | sWALL / bBIAS · 47.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 23 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iPUSH / oSTATE fails column. | iPUSH / oSTATE · 0 / 13.68 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPUSH / oSTATE fails column. | iPUSH / oSTATE · 0 / 13.68 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sNOISE / sWALL fails reach. | sNOISE / sWALL · -1.1878 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). bBIAS / sGLIDE fails reach. | bBIAS / sGLIDE · -9.0927 / 0.1 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bBIAS / sGLIDE fails reach. | bBIAS / sGLIDE · -7.7408 / 0.1 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bBIAS / sGLIDE fails reach. | bBIAS / sGLIDE · -6.389 / 0.1 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -5.7103 / 0.05 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oSHADE SHADE / kLOCK fails legend. | oSHADE SHADE / kLOCK · -3.9129 / 0.05 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bBIAS / sGLIDE fails reach. | bBIAS / sGLIDE · -2.2469 / 0.1 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). bBIAS / sGLIDE fails reach. | bBIAS / sGLIDE · -0.8464 / 0.1 |
