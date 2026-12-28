# Spring Return · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Route POS to filter pitch and VEL to a scope. Feed a slow PUSH and trigger a bend. Hold BRAKE near the top for a beat. Centre FORCE while raising DAMP, then let go. Listen for a return from the held pitch.

The brake holds displacement and drains velocity. It does not return to zero. A strike timer can keep running under the hold, so release during a strike may pass its remainder.

Glance at KICK, RATE, DAMP. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Keep for suspended accents after verifying leakage over a long hold and the short-pulse release case.

## Compare at equal height

Compact at 8 HP saves 6 HP against Play and saves 6 HP over the earlier 14 HP sketch. The lower FORCE click stays above the leads. Play separates it further from DRAG for a broad grip.

**Hand trial on both fronts.** Pair DAMP + FORCE. Patch BRAKE between sustained notes and keep the PUSH and VEL leads in place. Reach FORCE and DAMP together without brushing RATE. Strike during the hold and release well after the pulse. Reject drift, residual VEL or a fresh kick.

### Compact · 8 HP

KICK starts the row. RATE and DAMP sit together. Leave DRAG at the left and feel for FORCE on the right. BRAKE sits on the input row beyond PUSH.

Read each row left to right. Inputs TRIG → PUSH → BRAKE sit above outputs POS → VEL. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 14 HP

KICK sits high on the left of the tracks. DAMP ends the right pair above the low FORCE dial. DRAG is higher and further left. BRAKE separates PUSH from POS.

Patch down the left edge, inputs TRIG → PUSH → BRAKE, then outputs POS → VEL. Dress the bundle left and down before reaching right.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P057-A.md) · [Parts](../../C12/P057-A.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 10 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| unipolar fader | KICK | partsKICK | C17590043 |
| unipolar fader | RATE | partsRATE | C17590043 |
| unipolar fader | DAMP | partsDAMP | C17590043 |
| continuous | DRAG | partkDRAG | C5830005 |
| centre click | FORCE | partbFORCE | C5440403 |
| input | TRIG | iTRIG.panel | C56407603 |
| input | PUSH | iPUSH.panel | C56407603 |
| output | POS | oPOS.panel | C56407603 |
| output | VEL | oVEL.panel | C56407603 |
| input | BRAKE | iBRAKE.panel | C56407603 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sKICK / neighbour · 0.9 / 0.05 | iBRAKE / neighbour · 1.5 / 0.05 |
| body | iBRAKE / support · 1.15 / 0.05 | iBRAKE / support · 1.65 / 0.05 |
| centre | bFORCE / label mask · 4.9 / 0.05 | bFORCE / label mask · 11.2996 / 0.05 |
| column | iBRAKE / oVEL · 18 / 13.68 | iBRAKE / iPUSH · 21 / 13.68 |
| drape | bFORCE / iBRAKE · 10.3776 / 0.1 | iBRAKE / kDRAG · 10.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bFORCE + / bFORCE FORCE · 0.6676 / 0.05 | bFORCE + / bFORCE FORCE · 0.6676 / 0.05 |
| legend | oVEL VEL / oVEL · 0.6044 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | sDAMP / sRATE · 6.1 / 0.1 | sDAMP / sRATE · 9.3 / 0.1 |
| pitch | sDAMP / sRATE · 12.8 / 9.7 | sDAMP / sRATE · 16 / 9.7 |
| plug | iBRAKE / iPUSH · 4.15 / 0.1 | kDRAG / oPOS · 10.5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDAMP / sRATE · 1.8 / 0.1 | sDAMP / sRATE · 5 / 0.1 |
| screw | oPOS / M3-2 · 7.86638 / 0.05 | oVEL / M3-2 · 11.5 / 0.05 |
| span | sDAMP / bFORCE · 54.6283 / 0 | sDAMP / bFORCE · 37.6311 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 28.3 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iBRAKE / iPUSH fails column. | iBRAKE / iPUSH · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bFORCE / kDRAG fails reach. | bFORCE / kDRAG · -2.8884 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bFORCE / kDRAG fails reach. | bFORCE / kDRAG · -0.2892 / 0.1 |
