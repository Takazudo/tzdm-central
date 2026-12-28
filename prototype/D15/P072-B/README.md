# Selective Redraw · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Set MIN and MAX to 0.25 and 3 V, SLEW low. Patch KEPT and SPARE to two voices and MISS to the second attack. Choose UP, clock +2 then +1 V from SOURCE. Hold HOME high for at least 10 ms across another edge, release and clock +1 V again.

The first descent goes to SPARE. A fresh rise from cleared memory can enter KEPT. BOTH permits descents inside the window. This version can restart a climb on cue.

The UP to the right names the switch. Read BOTH at the upper end and UP at the lower end. Check both positions by eye and verify the contacts with a meter before relying on the direction. The contact check remains unrun.

**Curation.** Choose for resetting ascending phrases. A long climb can run out of acceptable higher notes.

Watch MIN, MAX. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 6 HP against Play. Trace HOME below TRIG and above KEPT. Find the direction lever below SLEW, away from both endpoint caps. Compare the 13 HP Play front. Set direction at the far right of the window. Trace HOME as the third input, immediately before KEPT. The lower middle knob only changes glide.

**Try on both.** Seat HOME beside TRIG. Bring the endpoints together, free MAX alone, then select BOTH and UP by their end legends. Reject an obscured state, a shifted MIN or a write on HOME release with TRIG still high.

Simultaneous reaches through full travel · MIN + MAX.

### Compact · 7 HP · 35.16 × 128.5 mm

Trace HOME below TRIG and above KEPT. Find the direction lever below SLEW, away from both endpoint caps. Read down the left edge (SOURCE → TRIG → HOME → KEPT → SPARE → MISS). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP · 65.64 × 128.5 mm

Set direction at the far right of the window. Trace HOME as the third input, immediately before KEPT. The lower middle knob only changes glide. Read across the foot (TRIG → SOURCE → HOME → KEPT → SPARE → MISS). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P072-B.md) · [Parts](../../C15/P072-B.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 10 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTV09A-4025F-B104 | 1 | SLEW |
| PTL30-10R0-103B2 | 2 | MIN, MAX |
| HYCW-PJ301CM-146B | 3 | TRIG, SOURCE, HOME |
| HYCW-PJ301CM-146B | 3 | KEPT, SPARE, MISS |
| 2MS1T1B1M2QES-5 | 1 | UP |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sMAX / neighbour · 0.36 / 0.05 | oMISS / neighbour · 0.64 / 0.05 |
| body | iHOME / support · 0.75 / 0.05 | oMISS / support · 0.79 / 0.05 |
| column | iHOME / iTRIG · 17 / 13.68 | — |
| drape | iSOURCE / sMIN · 4.7 / 0.1 | iHOME / kSLEW · 17.4788 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oSPARE SPARE / kSLEW SLEW · 3.028 / 0.05 | iSOURCE SOURCE / iHOME HOME · 1.4324 / 0.05 |
| legend | tUP BOTH / tUP · 0.1362 / 0.05 | tUP BOTH / tUP · 0.1362 / 0.05 |
| motion | sMAX / sMIN · 4.8 / 0.1 | sMAX / sMIN · 14.3 / 0.1 |
| pitch | sMAX / sMIN · 11.5 / 9.7 | sMAX / sMIN · 21 / 9.7 |
| plug | iTRIG / sMIN · 3.85 / 0.1 | iHOME / iSOURCE · 0.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sMAX / sMIN · 0.5 / 0.1 | iHOME / iSOURCE · 0.7 / 0.1 |
| screw | sMAX / M3-1 · 8.25 / 0.05 | iTRIG / M3-2 · 10.5 / 0.05 |
| span | sMIN / sMAX · 72.404 / 0 | sMIN / sMAX · 67.9696 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 88 / 12 | jack shoulders · 54.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -4.4584 / 0.1 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -2.8231 / 0.1 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -1.1877 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iHOME / iSOURCE fails column. | iHOME / iSOURCE · 0 / 13.68 |
| Play | 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). iHOME / iSOURCE fails plug. | iHOME / iSOURCE · -0.1216 / 0.1 |
