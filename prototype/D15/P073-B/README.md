# Shared Weather · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Listen to A and B as filter sweeps. Set LINK fully positive and SMOOTH fast. Trigger at 2 Hz and lift LAG until the second opening becomes an echo of the first.

B should wait on a saved target before it moves. Turning SMOOTH on Core slows both slopes together.

**Curation.** Keep for call and answer if the delayed transfer survives a busy clock.

Watch PACE, SPAN, LAG. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 5 HP against the 12 HP sketch and 5 HP against Play. Use adjacent SPAN and LAG caps to set depth and delay. Drop to LINK for direction. The two outputs follow the two right tracks. Compare the 12 HP Play front. Turn LINK between SPAN and the later LAG stroke. Reach out to delay B while holding its sign, then listen with both output leads below.

**Try on both.** Leave PACE low and SPAN high. Sweep LINK past the click while touching LAG. Reject cap movement or a changed delayed value when another edge arrives 30 ms into a full delay. The waiting sample could be overwritten.

Simultaneous reaches through full travel · SPAN + LINK and LAG + LINK.

### Compact · 7 HP · 35.16 × 128.5 mm

Use adjacent SPAN and LAG caps to set depth and delay. Drop to LINK for direction. The two outputs follow the two right tracks. Read across the foot (TRIG → A → B). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP · 60.6 × 128.5 mm

Turn LINK between SPAN and the later LAG stroke. Reach out to delay B while holding its sign, then listen with both output leads below. Read across the foot (TRIG → A → B). Hang leads below the row so the full bank above stays open.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P073-B.md) · [Parts](../../C15/P073-B.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 8 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| HYCW-PJ301CM-146B | 1 | TRIG |
| HYCW-PJ301CM-146B | 2 | A, B |
| PTL30-10R0-103B2 | 3 | PACE, SPAN, LAG |
| PTV09A-4025F-B104 | 1 | SMOOTH |
| PTV09A-4225F-B103 | 1 | LINK |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSMOOTH / neighbour · 0.4 / 0.05 | sLAG / neighbour · 0.3 / 0.05 |
| body | iTRIG / support · 1.15 / 0.05 | sLAG / support · 0.95 / 0.05 |
| centre | bLINK / label mask · 3.9 / 0.05 | bLINK / label mask · 11.2996 / 0.05 |
| drape | iTRIG / kSMOOTH · 14.2301 / 0.1 | kSMOOTH / oB · 19 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bLINK + / bLINK LINK · 1.4844 / 0.05 | bLINK + / bLINK LINK · 1.4844 / 0.05 |
| legend | iTRIG TRIG / iTRIG · 0.6572 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | sLAG / sSPAN · 4.8 / 0.1 | bLINK / sLAG · 5.45 / 0.1 |
| pitch | sLAG / sSPAN · 11.5 / 9.7 | sPACE / sSPAN · 16 / 9.7 |
| plug | iTRIG / oA · 1.5 / 0.1 | iTRIG / oA · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLAG / sSPAN · 0.5 / 0.1 | bLINK / sLAG · 0.3 / 0.1 |
| screw | sLAG / M3-1 · 7.25 / 0.05 | iTRIG / M3-2 · 10.5 / 0.05 |
| span | sSPAN / bLINK · 55.072 / 0 | sLAG / bLINK · 73.108 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 23 / 12 | jack shoulders · 33 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sPACE / sSPAN fails reach. | sPACE / sSPAN · -1.1878 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bLINK / sLAG fails reach. | bLINK / sLAG · -4.6578 / 0.1 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bLINK / sLAG fails reach. | bLINK / sLAG · -3.4318 / 0.1 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). bLINK / sLAG fails reach. | bLINK / sLAG · -2.1666 / 0.1 |
| Play | 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bLINK / sLAG fails reach. | bLINK / sLAG · -0.9505 / 0.1 |
