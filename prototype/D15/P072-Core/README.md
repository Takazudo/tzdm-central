# Selective Redraw · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Put KEPT and SPARE on two pitches and MISS into the spare envelope. Turn SLEW down. From clear, clock SOURCE at +1, +4, +2 and −2 V with MIN at 2 V and MAX at 0.5 V. Trigger after each step settles.

Expect +1 and +2 V in the first line and two accented rejects in the second. The endpoints sort even when crossed. Unlike version A, waiting cannot admit a bad jump.

**Curation.** Keep for splitting one melody by interval. Avoid judging the boundary within 50 mV.

Watch MIN, MAX. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 4 HP against Play. Follow the two incoming jacks down to KEPT, SPARE and MISS. Pin MIN with one finger and draw MAX down towards SLEW. Compare the 11 HP Play front. The two endpoints straddle a lower SLEW. Read accepted, spare and accent from left to right after the two inputs.

**Try on both.** With all five plugs seated, bring both caps level, then move only MAX between draws. Reject a displaced MIN or a rejection that moves KEPT. The comparison must finish before the write.

Simultaneous reaches through full travel · MIN + MAX.

### Compact · 7 HP · 35.16 × 128.5 mm

Follow the two incoming jacks down to KEPT, SPARE and MISS. Pin MIN with one finger and draw MAX down towards SLEW. Read down the left edge (SOURCE → TRIG → KEPT → SPARE → MISS). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

The two endpoints straddle a lower SLEW. Read accepted, spare and accent from left to right after the two inputs. Read across the foot (TRIG → SOURCE → KEPT → SPARE → MISS). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P072-Core.md) · [Parts](../../C15/P072-Core.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 8 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTV09A-4025F-B104 | 1 | SLEW |
| PTL30-10R0-103B2 | 2 | MIN, MAX |
| HYCW-PJ301CM-146B | 2 | TRIG, SOURCE |
| HYCW-PJ301CM-146B | 3 | KEPT, SPARE, MISS |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sMAX / neighbour · 0.36 / 0.05 | oMISS / neighbour · 0.48 / 0.05 |
| body | iSOURCE / support · 0.75 / 0.05 | oMISS / support · 0.63 / 0.05 |
| column | iSOURCE / iTRIG · 19 / 13.68 | — |
| drape | iSOURCE / sMIN · 4.7 / 0.1 | iSOURCE / kSLEW · 17.4429 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oSPARE SPARE / kSLEW SLEW · 3.028 / 0.05 | oKEPT KEPT / iSOURCE SOURCE · 2.4704 / 0.05 |
| legend | iSOURCE SOURCE / iSOURCE · 0.6404 / 0.05 | iSOURCE SOURCE / iSOURCE · 0.6404 / 0.05 |
| motion | sMAX / sMIN · 4.8 / 0.1 | sMAX / sMIN · 14.3 / 0.1 |
| pitch | sMAX / sMIN · 11.5 / 9.7 | sMAX / sMIN · 21 / 9.7 |
| plug | iTRIG / sMIN · 3.85 / 0.1 | iSOURCE / iTRIG · 1 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sMAX / sMIN · 0.5 / 0.1 | iSOURCE / iTRIG · 1 / 0.1 |
| screw | sMAX / M3-1 · 8.25 / 0.05 | iTRIG / M3-2 · 10.5 / 0.05 |
| span | sMIN / sMAX · 72.404 / 0 | sMIN / sMAX · 67.9696 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 87 / 12 | jack shoulders · 44 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -4.4584 / 0.1 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -2.8231 / 0.1 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -1.1877 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails plug. | iSOURCE / iTRIG · 0.0126 / 0.1 |
