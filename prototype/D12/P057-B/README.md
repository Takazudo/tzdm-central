# Spring Return · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch HIT to an accent, POS to a short pitch bend and VEL to a scope. Start with a low WALL. Raise KICK until the accent appears, then slide WALL up to move the bounce later.

The limit catches an approaching spring. A departing spring or a slow brush can pass quietly. Seek a fresh approach above +180 mV on VEL to test a reliable pickup.

Glance at KICK, RATE, DAMP, WALL. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Reserve for rhythmic collisions. Compare fast hits with slow brushes before treating it as a trigger source.

## Compare at equal height

Compact at 9 HP saves 8 HP against Play and saves 7 HP over the earlier 16 HP sketch. The lower FORCE click stays above the leads. Play separates it further from DRAG for a broad grip.

**Hand trial on both fronts.** Pair DAMP + FORCE, WALL + KICK. Keep TRIG, PUSH and all three sends patched. Ride WALL against KICK, then centre FORCE while damping without nudging RATE. Reject an obscured HIT, a second accent on recession or a strong hit without a velocity reversal.

### Compact · 9 HP

KICK starts the row. RATE and DAMP sit together. Leave DRAG at the left and feel for FORCE on the right. WALL follows DAMP above the HIT end of the outputs.

Read each row left to right. Inputs TRIG → PUSH sit above outputs POS → VEL → HIT. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 17 HP

KICK sits high on the left of the tracks. DAMP ends the right pair above the low FORCE dial. DRAG is higher and further left. WALL joins KICK as a separate upper pair. HIT is last on the left.

Patch down the left edge, inputs TRIG → PUSH, then outputs POS → VEL → HIT. Dress the bundle left and down before reaching right.

85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P057-B.md) · [Parts](../../C12/P057-B.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 11 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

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
| unipolar fader | WALL | partsWALL | C17590043 |
| output | HIT | oHIT.panel | C56407603 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sKICK / neighbour · 0.3 / 0.05 | iPUSH / neighbour · 1.5 / 0.05 |
| body | sKICK / support · 0.95 / 0.05 | iPUSH / support · 1.65 / 0.05 |
| centre | bFORCE / label mask · 5.34357 / 0.05 | bFORCE / label mask · 11.2996 / 0.05 |
| column | iPUSH / oHIT · 18 / 13.68 | iPUSH / iTRIG · 21 / 13.68 |
| drape | bFORCE / iPUSH · 10.4418 / 0.1 | iPUSH / kDRAG · 10.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bFORCE + / bFORCE FORCE · 0.6676 / 0.05 | bFORCE + / bFORCE FORCE · 0.6676 / 0.05 |
| legend | oVEL VEL / oVEL · 0.6044 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | sDAMP / sRATE · 4.5 / 0.1 | sKICK / sWALL · 8.3 / 0.1 |
| pitch | sDAMP / sRATE · 11.2 / 9.7 | sKICK / sWALL · 15 / 9.7 |
| plug | iPUSH / iTRIG · 6.66 / 0.1 | kDRAG / oVEL · 10.5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDAMP / sRATE · 0.2 / 0.1 | sKICK / sWALL · 4 / 0.1 |
| screw | sWALL / M3-1 · 7.25 / 0.05 | oHIT / M3-2 · 11.5 / 0.05 |
| span | sDAMP / bFORCE · 54.2481 / 0 | sDAMP / bFORCE · 37.6311 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.32 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPUSH / iTRIG fails column. | iPUSH / iTRIG · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sDAMP / sWALL fails reach. | sDAMP / sWALL · -3.5861 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDAMP / sRATE fails reach. | sDAMP / sRATE · -2.3109 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sDAMP / sRATE fails reach. | sDAMP / sRATE · -1.0406 / 0.1 |
