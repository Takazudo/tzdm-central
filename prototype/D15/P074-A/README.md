# Three-state Orbit · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send X and Y to tone and pan, Z to a meter and PEAK to a drum envelope. Start with LIMIT high, PUSH centred and HEIGHT at 2 V. Raise FLARE at a steady SPEED until accents break through.

The drum takes a pulse from each clean upward crossing. Core supplies only the contour. Lowering HEIGHT through a still positive Z can itself create a hit.

**Curation.** Keep for extracting a beat when an independent crossing level matters.

Watch SPEED, FLARE. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 6 HP against Play. PUSH, LIMIT and HEIGHT descend in that order beside the output rail. Reach past the middle setting for the accent threshold near PEAK. Compare the 13 HP Play front. Follow PUSH down to HEIGHT above PEAK. Set LIMIT on the opposite side before riding FLARE against either live drive or accent threshold.

**Try on both.** Return PUSH to centre during a FLARE sweep. Then steady FLARE while turning HEIGHT. Reject a brushed LIMIT or two hits on a single clean rise. Ripple can recross a shallow peak.

Simultaneous reaches through full travel · FLARE + PUSH and FLARE + HEIGHT.

### Compact · 7 HP · 35.16 × 128.5 mm

PUSH, LIMIT and HEIGHT descend in that order beside the output rail. Reach past the middle setting for the accent threshold near PEAK. Read down the left edge (NUDGE → RESET → X → Y → Z → PEAK). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP · 65.64 × 128.5 mm

Follow PUSH down to HEIGHT above PEAK. Set LIMIT on the opposite side before riding FLARE against either live drive or accent threshold. Read across the foot (RESET → NUDGE → X → Y → Z → PEAK). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P074-A.md) · [Parts](../../C15/P074-A.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 11 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTV09A-4025F-B104 | 2 | LIMIT, HEIGHT |
| PTV09A-4225F-B103 | 1 | PUSH |
| PTL30-10R0-103B2 | 2 | SPEED, FLARE |
| HYCW-PJ301CM-146B | 2 | NUDGE, RESET |
| HYCW-PJ301CM-146B | 4 | X, Y, Z, PEAK |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sFLARE / neighbour · 0.31 / 0.05 | oPEAK / neighbour · 0.44 / 0.05 |
| body | iNUDGE / support · 0.75 / 0.05 | oPEAK / support · 0.59 / 0.05 |
| centre | bPUSH / label mask · 3.90254 / 0.05 | bPUSH / label mask · 11.2996 / 0.05 |
| column | iNUDGE / iRESET · 17 / 13.68 | — |
| drape | iNUDGE / sSPEED · 4.85 / 0.1 | iRESET / kLIMIT · 16.2947 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bPUSH + / bPUSH PUSH · 1.1892 / 0.05 | bPUSH + / bPUSH PUSH · 1.1892 / 0.05 |
| legend | iNUDGE NUDGE / iNUDGE · 0.626 / 0.05 | iNUDGE NUDGE / iNUDGE · 0.626 / 0.05 |
| motion | sFLARE / sSPEED · 4.7 / 0.1 | bPUSH / sFLARE · 8.65 / 0.1 |
| pitch | sFLARE / sSPEED · 11.4 / 9.7 | sFLARE / sSPEED · 18 / 9.7 |
| plug | iNUDGE / sSPEED · 4 / 0.1 | oPEAK / oZ · 0.2 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFLARE / sSPEED · 0.4 / 0.1 | oPEAK / oZ · 0.2 / 0.1 |
| screw | sFLARE / M3-1 · 6.25 / 0.05 | iRESET / M3-2 · 9.5 / 0.05 |
| span | sFLARE / kHEIGHT · 15.5898 / 0 | sFLARE / kHEIGHT · 46.5914 / 0 |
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
| Play | 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). oPEAK / oZ fails column. | oPEAK / oZ · 0 / 13.68 |
