# Reversible Contour · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send SHAPE to a folder, POS to a scope and END to a counter. HOME, raise SPEED and put TURN down to AUTO. Hold a positive MOVE. Ease DRIVE toward cancellation while keeping BRAKE fixed, pause, then increase demand.

AUTO uses the magnitude of combined demand. Only an endpoint reverses the latch. Changing sign alone cannot turn it around. MAN gives signed travel back to the hand.

Glance at SPEED, KNEE, PEAK. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Choose for repeating sweeps if each endpoint produces one departure. Compare the pause with the manual version before trusting the latch.

## Compare at equal height

Compact at 8 HP saves 8 HP against Play and saves 2 HP over the earlier 10 HP sketch. The low DRIVE is close to MOVE for setting cancellation. Play keeps the whole signed sweep above the shape settings. Moving TURN down to 79.5 mm clears both grips. At 95 mm the input row stays 15 mm above the sends.

**Hand trial on both fronts.** Pair DRIVE + BRAKE. With all leads fitted, first cross centre in MAN with MOVE at zero. Repeat in AUTO, reversing the source and watching END. Reject an accidental BRAKE change, two turns at a boundary or a mid-course reversal caused by sign alone.

### Compact · 8 HP

Set SPEED first and shape the KNEE and PEAK pair. Below them BRAKE and DRIVE share a baseline, with the click on the right. TURN sits lower between the two grips.

Read left to right. Inputs HOME → MOVE sit above outputs SHAPE → POS → END. The outer cords are tangent to the lower plugs in projection. Bring them forward before pulling SHAPE or END. Check both TURN positions with MOVE fitted.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 16 HP

Set BRAKE above SPEED. DRIVE moves to the top over the contour pair, accessible without passing the sockets. TURN continues the top row beyond DRIVE.

Patch down the left edge, inputs HOME → MOVE, then outputs SHAPE → POS → END. Dress the bundle left and down before reaching right.

80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P060-B.md) · [Parts](../../C12/P060-B.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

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
| two-state toggle | TURN · MAN · AUTO | parttTURN | C908280 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bDRIVE / neighbour · 0.2 / 0.05 | iHOME / neighbour · 1.5 / 0.05 |
| body | oEND / support · 1.15 / 0.05 | iHOME / support · 1.65 / 0.05 |
| centre | bDRIVE / label mask · 2.9 / 0.05 | bDRIVE / label mask · 11.2996 / 0.05 |
| column | iHOME / oPOS · 15 / 13.68 | iHOME / iMOVE · 21 / 13.68 |
| drape | iHOME / tTURN · 7.72717 / 0.1 | iHOME / kBRAKE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tTURN MAN / tTURN TURN · 0.6299 / 0.05 | tTURN MAN / tTURN TURN · 0.6299 / 0.05 |
| legend | tTURN MAN / tTURN · 0.11475 / 0.05 | tTURN MAN / tTURN · 0.11475 / 0.05 |
| motion | sKNEE / sPEAK · 5.8 / 0.1 | sKNEE / sPEAK · 10.3 / 0.1 |
| pitch | sKNEE / sPEAK · 12.5 / 9.7 | sKNEE / sPEAK · 17 / 9.7 |
| plug | oEND / oPOS · 4.15 / 0.1 | iHOME / iMOVE · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bDRIVE / tTURN · 0.240178 / 0.1 | bDRIVE / tTURN · 4.5 / 0.1 |
| screw | oSHAPE / M3-2 · 7.5 / 0.05 | oEND / M3-2 · 11.5 / 0.05 |
| span | bDRIVE / kBRAKE · 83.1 / 0 | bDRIVE / kBRAKE · 82 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 28.3 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHOME / iMOVE fails column. | iHOME / iMOVE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bDRIVE / neighbour fails adjacent. | bDRIVE / neighbour · -2.1514 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDRIVE / neighbour fails adjacent. | bDRIVE / neighbour · -0.9734 / 0.05 |

### Earlier bank

Reducing the original 9 HP arrangement proportionally failed even at 8 HP. The [first trials](../initial-trials.json) retain those coordinates and limits. The revised bank above changes the relationships at that same width.

| HP | Earlier limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHOME / iMOVE fails column. | iHOME / iMOVE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bDRIVE / tTURN fails reach. | bDRIVE / tTURN · -3.61165 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDRIVE / tTURN fails reach. | bDRIVE / tTURN · -2.28833 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bDRIVE / tTURN fails reach. | bDRIVE / tTURN · -0.933733 / 0.1 |
