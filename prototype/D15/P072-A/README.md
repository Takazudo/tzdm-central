# Selective Redraw · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch a repeating ±3 V step to SOURCE and pulse TRIG every tenth of a second. Monitor KEPT, SPARE and MISS. Start with SLEW low, pinch MIN and MAX together around 1 V and turn MERCY halfway.

Listen for a break in the spare rhythm. The first draw after expiry can enter KEPT even with the window closed. Core can reject indefinitely.

**Curation.** Keep for a line that should resurface after a run of rejects.

Watch MIN, MAX. Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.

## Compare at the same scale

Choose Compact at 7 HP. It saves 3 HP against the 10 HP sketch and 4 HP against Play. Reach for MERCY first below the window and SLEW one step farther down. Ride MAX with a second hand on the timeout. Compare the 11 HP Play front. Swing right from MAX for MERCY. SLEW stays between the columns below both endpoints, distinct from the deadline.

**Try on both.** Hold MIN fixed while setting MAX against MERCY. Check that neither cap follows the dial and SLEW stays put. Stop the clock past expiry. A write before the next edge or a short second wait would undermine the timeout.

Simultaneous reaches through full travel · MIN + MAX and MAX + MERCY.

### Compact · 7 HP · 35.16 × 128.5 mm

Reach for MERCY first below the window and SLEW one step farther down. Ride MAX with a second hand on the timeout. Read down the left edge (SOURCE → TRIG → KEPT → SPARE → MISS). Patch from the bottom up, dressing each upper cord left of the next plug.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Openings](Compact-cut.svg) · [Leads and hands](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

Swing right from MAX for MERCY. SLEW stays between the columns below both endpoints, distinct from the deadline. Read across the foot (TRIG → SOURCE → KEPT → SPARE → MISS). Hang leads below the row so the full bank above stays open.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Openings](Play-cut.svg) · [Leads and hands](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the front

[Signal diagram and patch limits](../../C15/P072-A.md) · [Parts](../../C15/P072-A.csv) · [Control paths and fader terminals](study.json) · [Review](../review.md)

Both drawings use the same 9 front instances. Each name follows the circuit label. Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.

| Front identity | Count | Legends |
| --- | ---: | --- |
| PTV09A-4025F-B104 | 2 | SLEW, MERCY |
| PTL30-10R0-103B2 | 2 | MIN, MAX |
| HYCW-PJ301CM-146B | 2 | TRIG, SOURCE |
| HYCW-PJ301CM-146B | 3 | KEPT, SPARE, MISS |

## Limiting dimensions

Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sMAX / neighbour · 0.36 / 0.05 | kMERCY / neighbour · 0.48 / 0.05 |
| body | iSOURCE / support · 0.75 / 0.05 | oMISS / support · 0.63 / 0.05 |
| column | iSOURCE / iTRIG · 19 / 13.68 | — |
| drape | iSOURCE / sMIN · 4.7 / 0.1 | iSOURCE / kSLEW · 17.4429 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oSPARE SPARE / kMERCY MERCY · 2.0932 / 0.05 | oKEPT KEPT / iSOURCE SOURCE · 2.4704 / 0.05 |
| legend | iSOURCE SOURCE / iSOURCE · 0.6404 / 0.05 | iSOURCE SOURCE / iSOURCE · 0.6404 / 0.05 |
| motion | sMAX / sMIN · 4.8 / 0.1 | kMERCY / sMAX · 6.19228 / 0.1 |
| pitch | sMAX / sMIN · 11.5 / 9.7 | sMAX / sMIN · 21 / 9.7 |
| plug | iTRIG / sMIN · 3.85 / 0.1 | iSOURCE / iTRIG · 1 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sMAX / sMIN · 0.5 / 0.1 | iSOURCE / iTRIG · 1 / 0.1 |
| screw | sMAX / M3-1 · 8.25 / 0.05 | iTRIG / M3-2 · 10.5 / 0.05 |
| span | sMAX / kMERCY · 55.4656 / 0 | sMAX / kMERCY · 65.206 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 87 / 12 | jack shoulders · 44 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

Rear body area alone first fits at 4 HP. Each trial scales x centres to the listed width without moving y or shrinking controls. These are rejections of particular arrangements.

| Bank | HP | Failure | Actual / required mm |
| --- | ---: | --- | --- |
| Compact | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). oMISS MISS / kSLEW fails legend. | oMISS MISS / kSLEW · -4.9531 / 0.05 |
| Compact | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -2.8231 / 0.1 |
| Compact | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sMAX / sMIN fails reach. | sMAX / sMIN · -1.1877 / 0.1 |
| Play | 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iSOURCE / iTRIG fails column. | iSOURCE / iTRIG · 0 / 13.68 |
| Play | 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kMERCY / neighbour fails adjacent. | kMERCY / neighbour · -0.3709 / 0.05 |
