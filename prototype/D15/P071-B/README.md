# Returning Drift · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send PATH to a resonant filter and ERROR to a scope. Set HOME at zero, lower BOUND and raise WANDER against a gentle PULL. Set REST halfway and gate MUTE during the first flat ledge.

Listen for a suspended vowel before the return. Core should start returning immediately. Here MUTE removes drive but the pause must finish first.

**Curation.** Choose for phrased pauses only if both signs can reliably start a rest.

Watch WANDER, PULL, REST. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 4 HP against Play. Follow WANDER, PULL and REST in order. Change return and hold time together with adjacent fingers. HOME sits below REST. Compare the 11 HP Play front. REST starts lower at the right edge so the hand finds it by height. Reach across from PULL to set a pause while BOUND stays under WANDER.

**Try on both.** Keep HOME clicked and roll PULL up as REST goes down. Repeat at both bounds. Reject a dragged neighbouring cap, a double hold on one contact or a missing ledge. A soft knee can prevent contact entirely.

Simultaneous reaches through full travel · WANDER + PULL and PULL + REST.

### Compact · 7 HP · 35.16 × 128.5 mm

Follow WANDER, PULL and REST in order. Change return and hold time together with adjacent fingers. HOME sits below REST. Read across the foot (MUTE → PATH → ERROR). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

REST starts lower at the right edge so the hand finds it by height. Reach across from PULL to set a pause while BOUND stays under WANDER. Read down the left edge (MUTE → PATH → ERROR). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P071-B.md) · [Parts](../../C15/P071-B.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 8 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTL30-10R0-103B2 | 3 | WANDER, PULL, REST |
| PTV09A-4025F-B104 | 1 | BOUND |
| PTV09A-4225F-B103 | 1 | HOME |
| HYCW-PJ301CM-146B | 1 | MUTE |
| HYCW-PJ301CM-146B | 2 | PATH, ERROR |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBOUND / neighbour · 0.4 / 0.05 | iMUTE / neighbour · 0.1269 / 0.05 |
| body | iMUTE / support · 1.15 / 0.05 | iMUTE / support · 0.2769 / 0.05 |
| centre | bHOME / label mask · 10.3144 / 0.05 | bHOME / label mask · 8.4839 / 0.05 |
| column | — | oERROR / oPATH · 24 / 13.68 |
| drape | bHOME / oERROR · 15.2086 / 0.1 | iMUTE / kBOUND · 3.0988 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bHOME + / bHOME HOME · 0.7284 / 0.05 | bHOME + / bHOME HOME · 0.7284 / 0.05 |
| legend | iMUTE MUTE / iMUTE · 0.6404 / 0.05 | iMUTE MUTE / iMUTE · 0.6404 / 0.05 |
| motion | sPULL / sREST · 4.8 / 0.1 | sPULL / sREST · 6.1171 / 0.1 |
| pitch | sPULL / sREST · 11.5 / 9.7 | sPULL / sREST · 12.8171 / 9.7 |
| plug | iMUTE / oPATH · 1.5 / 0.1 | kBOUND / oPATH · 3.23995 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sPULL / sREST · 0.5 / 0.1 | kBOUND / oPATH · 0.239949 / 0.1 |
| screw | sREST / M3-1 · 7.25 / 0.05 | oERROR / M3-2 · 12.5 / 0.05 |
| span | sWANDER / sPULL · 72.404 / 0 | sPULL / sREST · 44.1352 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 23 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iMUTE / oPATH fails column. | iMUTE / oPATH · 0 / 13.68 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iMUTE / oPATH fails column. | iMUTE / oPATH · 0 / 13.68 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sPULL / sWANDER fails reach. | sPULL / sWANDER · -1.1878 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -8.53815 / 0.1 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -7.33953 / 0.1 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -6.11832 / 0.1 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kBOUND / oPATH fails reach. | kBOUND / oPATH · -4.8439 / 0.1 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -3.56534 / 0.1 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kBOUND / oPATH fails reach. | kBOUND / oPATH · -2.31073 / 0.1 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kBOUND / oPATH fails reach. | kBOUND / oPATH · -1.01179 / 0.1 |
