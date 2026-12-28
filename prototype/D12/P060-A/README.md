# Reversible Contour · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch POS horizontally and SHAPE vertically on a scope. Hold MOVE at zero, set KNEE high and BACK low and start at HOME. Advance with DRIVE, pause near mid travel, then reverse. Look for the return to take a lower shoulder.

The last direction survives the pause. Reversing away from an endpoint can step SHAPE even while POS remains continuous. HOME restores the forward shoulder.

Glance at SPEED, KNEE, PEAK. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Keep for an intentional jump in timbre. Use matched shoulders for a continuous return.

## Compare at equal height

Compact at 9 HP saves 7 HP against Play and saves 1 HP over the earlier 10 HP sketch. The low DRIVE is close to MOVE for setting cancellation. Play keeps the whole signed sweep above the shape settings. Dropping BACK to 80.4 mm and the input pair to 95 mm lets DRIVE turn clear of BACK. HOME and BACK have 0.45 mm body separation.

**Hand trial on both fronts.** Pair DRIVE + BRAKE, KNEE + BACK. Keep BRAKE fixed through centre. Match BACK to KNEE with two hands, then separate them. Reject a change of shoulder while parked, a clipped centre mark or a return that still tracks KNEE when the settings differ.

### Compact · 9 HP

Set SPEED first and shape the KNEE and PEAK pair. Below them BRAKE and DRIVE share a baseline, with the click on the right. BACK sits in a dip between the main grips.

Read left to right. Inputs HOME → MOVE sit above outputs SHAPE → POS → END. Use the gap between HOME and MOVE to locate BACK. Leave the dial still while inserting MOVE and watch the DRIVE tick.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 16 HP

Set BRAKE above SPEED. DRIVE moves to the top over the contour pair, accessible without passing the sockets. BACK sits high at the far right above PEAK.

Patch down the left edge, inputs HOME → MOVE, then outputs SHAPE → POS → END. Dress the bundle left and down before reaching right.

80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P060-A.md) · [Parts](../../C12/P060-A.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 11 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| continuous | BRAKE | partkBRAKE | C5830005 |
| centre click | DRIVE | partbDRIVE | C5440403 |
| unipolar fader | SPEED | partsSPEED | C17590043 |
| unipolar fader | PEAK | partsPEAK | C17590043 |
| unipolar fader | KNEE | partsKNEE | C17590043 |
| input | MOVE | iMOVE.panel | C56407603 |
| input | HOME | iHOME.panel | C56407603 |
| output | SHAPE | oSHAPE.panel | C56407603 |
| output | POS | oPOS.panel | C56407603 |
| output | END | oEND.panel | C56407603 |
| continuous | BACK | partkBACK | C5830005 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bDRIVE / neighbour · 0.2 / 0.05 | kBACK / neighbour · 0.9 / 0.05 |
| body | iHOME / kBACK · 0.45 / 0.1 | iHOME / support · 1.65 / 0.05 |
| centre | bDRIVE / label mask · 2.9 / 0.05 | bDRIVE / label mask · 11.2996 / 0.05 |
| column | iHOME / oPOS · 15 / 13.68 | iHOME / iMOVE · 21 / 13.68 |
| drape | iHOME / kBACK · 6.23559 / 0.1 | iHOME / kBRAKE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDRIVE + / bDRIVE DRIVE · 0.706 / 0.05 | bDRIVE + / bDRIVE DRIVE · 0.706 / 0.05 |
| legend | iMOVE MOVE / iMOVE · 0.6044 / 0.05 | iHOME HOME / iHOME · 0.6572 / 0.05 |
| motion | sKNEE / sPEAK · 5.8 / 0.1 | sKNEE / sPEAK · 10.3 / 0.1 |
| pitch | sKNEE / sPEAK · 12.5 / 9.7 | sKNEE / sPEAK · 17 / 9.7 |
| plug | iHOME / kBACK · 6.23559 / 0.1 | iHOME / iMOVE · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bDRIVE / kBACK · 0.301137 / 0.1 | bDRIVE / kBRAKE · 5 / 0.1 |
| screw | oSHAPE / M3-2 · 7.5 / 0.05 | oEND / M3-2 · 11.5 / 0.05 |
| span | sKNEE / kBACK · 44.2397 / 0 | sKNEE / kBACK · 50.1907 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 33.32 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oEND / oPOS fails column. | oEND / oPOS · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bDRIVE / neighbour fails adjacent. | bDRIVE / neighbour · -2.91 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDRIVE / neighbour fails adjacent. | bDRIVE / neighbour · -1.8625 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bDRIVE / neighbour fails adjacent. | bDRIVE / neighbour · -0.8191 / 0.05 |

### Earlier bank

Reducing the original 10 HP arrangement proportionally failed even at 9 HP. The [first trials](../initial-trials.json) retain those coordinates and limits. The revised bank above changes the relationships at that same width.

| HP | Earlier limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bDRIVE / kBACK fails reach. | bDRIVE / kBACK · -5.58574 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bDRIVE / kBACK fails reach. | bDRIVE / kBACK · -4.56407 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDRIVE / kBACK fails reach. | bDRIVE / kBACK · -3.41182 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bDRIVE / kBACK fails reach. | bDRIVE / kBACK · -2.18655 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDRIVE / kBACK fails reach. | bDRIVE / kBACK · -0.93121 / 0.1 |
