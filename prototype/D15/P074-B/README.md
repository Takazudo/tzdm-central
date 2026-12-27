# Three-state Orbit · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Use X for pitch, Y for width and Z for brightness. Set LIMIT high and SPEED slow. Gate STOP during a flare, change PUSH and release after two seconds. Then press the RESET gate during STOP.

Expect one held colour, then a new direction from the same point. RESET should win and reseed all three. Core keeps integrating through the pause.

**Curation.** Choose for holding a texture across a rest, conditional on the drift check.

Watch SPEED, FLARE. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 6 HP against Play. Trace STOP as the last black nut above X. Keep one hand on FLARE and centre PUSH below it with the other. The LIMIT knob sits near the bottom of the panel. Keep its setting high throughout the freeze. Compare the 13 HP Play front. STOP separates NUDGE from X along the bottom. PUSH sits level with the FLARE stroke. Find LIMIT below SPEED on the opposite side and keep its setting high.

**Try on both.** Trace STOP apart from RESET with X, Y and Z fitted. Sweep FLARE while recentering PUSH and check LIMIT. Reject a wrong lead or a release jump above 20 mV. Leakage can move a held axis.

Simultaneous reaches through full travel · FLARE + PUSH.

### Compact · 7 HP · 35.16 × 128.5 mm

Trace STOP as the last black nut above X. Keep one hand on FLARE and centre PUSH below it with the other. The LIMIT knob sits near the bottom of the panel. Keep its setting high throughout the freeze. Read down the left edge (NUDGE → RESET → STOP → X → Y → Z). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP · 65.64 × 128.5 mm

STOP separates NUDGE from X along the bottom. PUSH sits level with the FLARE stroke. Find LIMIT below SPEED on the opposite side and keep its setting high. Read across the foot (RESET → NUDGE → STOP → X → Y → Z). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P074-B.md) · [Parts](../../C15/P074-B.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 10 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTV09A-4025F-B104 | 1 | LIMIT |
| PTV09A-4225F-B103 | 1 | PUSH |
| PTL30-10R0-103B2 | 2 | SPEED, FLARE |
| HYCW-PJ301CM-146B | 3 | NUDGE, RESET, STOP |
| HYCW-PJ301CM-146B | 3 | X, Y, Z |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sFLARE / neighbour · 0.31 / 0.05 | oZ / neighbour · 0.44 / 0.05 |
| body | iNUDGE / support · 0.75 / 0.05 | oZ / support · 0.59 / 0.05 |
| centre | bPUSH / label mask · 3.90254 / 0.05 | bPUSH / label mask · 11.2996 / 0.05 |
| column | iNUDGE / iRESET · 17 / 13.68 | — |
| drape | iNUDGE / sSPEED · 4.85 / 0.1 | iRESET / kLIMIT · 16.2947 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bPUSH + / bPUSH PUSH · 1.1892 / 0.05 | bPUSH + / bPUSH PUSH · 1.1892 / 0.05 |
| legend | iNUDGE NUDGE / iNUDGE · 0.626 / 0.05 | iNUDGE NUDGE / iNUDGE · 0.626 / 0.05 |
| motion | sFLARE / sSPEED · 4.7 / 0.1 | bPUSH / sFLARE · 8.65 / 0.1 |
| pitch | sFLARE / sSPEED · 11.4 / 9.7 | sFLARE / sSPEED · 18 / 9.7 |
| plug | iNUDGE / sSPEED · 4 / 0.1 | oY / oZ · 0.2 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFLARE / sSPEED · 0.4 / 0.1 | oY / oZ · 0.2 / 0.1 |
| screw | sFLARE / M3-1 · 6.25 / 0.05 | iRESET / M3-2 · 9.5 / 0.05 |
| span | sFLARE / bPUSH · 55.4603 / 0 | sFLARE / bPUSH · 80.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 88 / 12 | jack shoulders · 54.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sFLARE / sSPEED fails reach. | sFLARE / sSPEED · -4.5154 / 0.1 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sFLARE / sSPEED fails reach. | sFLARE / sSPEED · -2.8942 / 0.1 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sFLARE / sSPEED fails reach. | sFLARE / sSPEED · -1.273 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iNUDGE / iRESET fails column. | iNUDGE / iRESET · 0 / 13.68 |
| Play | 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). oY / oZ fails column. | oY / oZ · 0 / 13.68 |
