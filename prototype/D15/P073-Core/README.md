# Shared Weather · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch A and B to two pan inputs. To hear the free-running pair, leave TRIG open, set PACE low, raise SPAN fully and set SMOOTH fast. Sweep LINK slowly from right through its click to left.

Expect the voices to travel together, separate, then trade sides. Returning Drift has a resting pitch but cannot steer a second draw in opposition.

For a separate measurement, patch an external clock to TRIG to override PACE. Start with one pulse every four seconds. Slow the clock further if either output is still moving. Use 2 Hz only if both settle within 0.5 s. Record 1,000 time-aligned settled pairs per LINK setting at both ends, the click and half LINK. Compare correlation and RMS level.

**Curation.** Start here for stereo motion. At half LINK the motion can sound smaller as the independent contributions mix.

Watch PACE, SPAN. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 2 HP against Play. Drop from SPAN onto LINK. Set SMOOTH to the lower left, then use the right hand to cross the click with one finger at the range stop. Compare the 9 HP Play front. LINK has its own column beside SPAN with SMOOTH underneath. Travel horizontally across the correlation mark above B.

**Try on both.** Rest one finger on SPAN at the top while turning LINK through centre. Reject a bumped cap. At the click, check for persistent correlation only after both outputs settle.

Simultaneous reaches through full travel · SPAN + LINK.

### Compact · 7 HP · 35.16 × 128.5 mm

Drop from SPAN onto LINK. Set SMOOTH to the lower left, then use the right hand to cross the click with one finger at the range stop. Read across the foot (TRIG → A → B). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 9 HP · 45.32 × 128.5 mm

LINK has its own column beside SPAN with SMOOTH underneath. Travel horizontally across the correlation mark above B. Read across the foot (TRIG → A → B). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P073-Core.md) · [Parts](../../C15/P073-Core.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 7 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| HYCW-PJ301CM-146B | 1 | TRIG |
| HYCW-PJ301CM-146B | 2 | A, B |
| PTL30-10R0-103B2 | 2 | PACE, SPAN |
| PTV09A-4025F-B104 | 1 | SMOOTH |
| PTV09A-4225F-B103 | 1 | LINK |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSMOOTH / neighbour · 0.4 / 0.05 | bLINK / neighbour · 0.423 / 0.05 |
| body | iTRIG / support · 1.15 / 0.05 | iTRIG / support · 1.432 / 0.05 |
| centre | bLINK / label mask · 3.9 / 0.05 | bLINK / label mask · 11.2996 / 0.05 |
| drape | iTRIG / kSMOOTH · 14.2301 / 0.1 | kSMOOTH / oB · 19 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bLINK + / bLINK LINK · 1.4844 / 0.05 | bLINK + / bLINK LINK · 1.4844 / 0.05 |
| legend | iTRIG TRIG / iTRIG · 0.6572 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | bLINK / sSPAN · 9.44501 / 0.1 | bLINK / sSPAN · 5.9062 / 0.1 |
| pitch | sPACE / sSPAN · 19 / 9.7 | sPACE / sSPAN · 14.3588 / 9.7 |
| plug | iTRIG / oA · 1.5 / 0.1 | iTRIG / oA · 4.3588 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iTRIG / oA · 1.5 / 0.1 | bLINK / sSPAN · 0.7562 / 0.1 |
| screw | sSPAN / M3-1 · 7.25 / 0.05 | iTRIG / M3-2 · 10.5 / 0.05 |
| span | sSPAN / bLINK · 55.7328 / 0 | sSPAN / bLINK · 81.2132 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 23 / 12 | jack shoulders · 29.615 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 3 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kSMOOTH / neighbour fails adjacent. | kSMOOTH / neighbour · -0.9795 / 0.05 |
| Play | 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iTRIG / oA fails column. | iTRIG / oA · 0 / 13.68 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bLINK / sSPAN fails reach. | bLINK / sSPAN · -4.401 / 0.1 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bLINK / sSPAN fails reach. | bLINK / sSPAN · -2.664 / 0.1 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bLINK / sSPAN fails reach. | bLINK / sSPAN · -0.9337 / 0.1 |
