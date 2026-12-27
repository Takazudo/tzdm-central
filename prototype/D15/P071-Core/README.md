# Returning Drift · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Run PATH through an attenuator to oscillator pitch. Watch ERROR on a bipolar meter. Click HOME, open BOUND and ride WANDER against PULL. Gate MUTE high just after a sharp note, then repeat after a flat one.

Listen for two different approaches to one pitch. Unlike the clocked pairs of Shared Weather, this line can bend back in the middle of a note.

**Curation.** Start here for a solo line with a recognisable resting note.

Watch WANDER, PULL. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 1 HP against the 8 HP sketch and 3 HP against Play. Cross the top pair with two fingers. BOUND sits low left and HOME one step lower on the right, clear of the end of PULL. Compare the 10 HP Play front. Reach down separate columns from WANDER to BOUND and from PULL to HOME. The left rail keeps a tuning hand away from the return leads.

**Try on both.** Leave HOME at its click. Lift PULL while easing WANDER down with MUTE held. Reject a brushed tuning line or a different final pitch from either side. Offset can dominate a weak pull.

Simultaneous reaches through full travel · WANDER + PULL.

### Compact · 7 HP · 35.16 × 128.5 mm

Cross the top pair with two fingers. BOUND sits low left and HOME one step lower on the right, clear of the end of PULL. Read across the foot (MUTE → PATH → ERROR). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 10 HP · 50.5 × 128.5 mm

Reach down separate columns from WANDER to BOUND and from PULL to HOME. The left rail keeps a tuning hand away from the return leads. Read down the left edge (MUTE → PATH → ERROR). Patch from the bottom up, dressing each upper cord left of the next plug.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P071-Core.md) · [Parts](../../C15/P071-Core.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 7 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTL30-10R0-103B2 | 2 | WANDER, PULL |
| PTV09A-4025F-B104 | 1 | BOUND |
| PTV09A-4225F-B103 | 1 | HOME |
| HYCW-PJ301CM-146B | 1 | MUTE |
| HYCW-PJ301CM-146B | 2 | PATH, ERROR |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBOUND / neighbour · 0.4 / 0.05 | iMUTE / neighbour · 0.6 / 0.05 |
| body | iMUTE / support · 1.15 / 0.05 | iMUTE / support · 0.75 / 0.05 |
| centre | bHOME / label mask · 10.3144 / 0.05 | bHOME / label mask · 11.2996 / 0.05 |
| column | — | oERROR / oPATH · 24 / 13.68 |
| drape | bHOME / oERROR · 15.2086 / 0.1 | iMUTE / kBOUND · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bHOME + / bHOME HOME · 0.7284 / 0.05 | bHOME + / bHOME HOME · 0.7284 / 0.05 |
| legend | iMUTE MUTE / iMUTE · 0.6404 / 0.05 | iMUTE MUTE / iMUTE · 0.6404 / 0.05 |
| motion | kBOUND / sWANDER · 9.40427 / 0.1 | sPULL / sWANDER · 12.3 / 0.1 |
| pitch | sPULL / sWANDER · 17 / 9.7 | sPULL / sWANDER · 19 / 9.7 |
| plug | iMUTE / oPATH · 1.5 / 0.1 | kBOUND / oPATH · 4.52933 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iMUTE / oPATH · 1.5 / 0.1 | kBOUND / oPATH · 1.52933 / 0.1 |
| screw | sPULL / M3-1 · 7.25 / 0.05 | oERROR / M3-2 · 12.5 / 0.05 |
| span | sWANDER / sPULL · 70.0822 / 0 | sWANDER / sPULL · 69.066 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 23 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 3 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). iMUTE / oPATH fails column. | iMUTE / oPATH · 0 / 13.68 |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iMUTE / oPATH fails column. | iMUTE / oPATH · 0 / 13.68 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iMUTE / oPATH fails column. | iMUTE / oPATH · 0 / 13.68 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / neighbour fails adjacent. | kBOUND / neighbour · -0.9795 / 0.05 |
| Play | 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -9.03561 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -7.58145 / 0.1 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -6.11832 / 0.1 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -4.63544 / 0.1 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kBOUND / oPATH fails reach. | kBOUND / oPATH · -3.09296 / 0.1 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -1.54882 / 0.1 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kBOUND / oPATH fails reach. | kBOUND / oPATH · -0.035735 / 0.1 |
