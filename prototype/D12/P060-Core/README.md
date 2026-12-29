# Reversible Contour · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send SHAPE to cutoff and POS to a scope. Patch a source at zero to MOVE. Pulse HOME, raise KNEE above half PEAK, open SPEED and set a small BRAKE. Roll DRIVE up to the shoulder, pause at the click and back out.

POS is the distance travelled. SHAPE bends at the midpoint and should follow the same curve in reverse. BRAKE widens the still region around zero demand.

Glance at SPEED, KNEE, PEAK. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Lead with this for learning to park a contour. Check the zero offset before comparing retraces.

## Compare at equal height

Compact at 8 HP saves 6 HP against Play and saves 2 HP over the earlier 10 HP sketch. The low DRIVE is close to MOVE for setting cancellation. Play keeps the whole signed sweep above the shape settings.

**Hand trial on both fronts.** Pair DRIVE + BRAKE. With MOVE, POS and SHAPE plugged, rest one hand on BRAKE while crossing centre. Apply equal opposite MOVE pulses with DRIVE centred and a pause between them. Reject a moved brake setting, creeping POS or a distinct return path.

### Compact · 8 HP

Set SPEED first and shape the KNEE and PEAK pair. Below them BRAKE and DRIVE share a baseline, with the click on the right.

Read each row left to right. Inputs HOME → MOVE sit above outputs SHAPE → POS → END. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 14 HP

Set BRAKE above SPEED. DRIVE moves to the top over the contour pair, accessible without passing the sockets.

Patch down the left edge, inputs HOME → MOVE, then outputs SHAPE → POS → END. Dress the bundle left and down before reaching right.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P060-Core.md) · [Parts](../../C12/P060-Core.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 10 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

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

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | bDRIVE / neighbour · 0.6 / 0.05 | iHOME / neighbour · 1.5 / 0.05 |
| body | oEND / support · 1.15 / 0.05 | iHOME / support · 1.65 / 0.05 |
| centre | bDRIVE / label mask · 2.9 / 0.05 | bDRIVE / label mask · 11.2996 / 0.05 |
| column | iHOME / oPOS · 18 / 13.68 | iHOME / iMOVE · 21 / 13.68 |
| drape | bDRIVE / iMOVE · 13.2503 / 0.1 | iHOME / kBRAKE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDRIVE + / bDRIVE DRIVE · 0.706 / 0.05 | bDRIVE + / bDRIVE DRIVE · 0.706 / 0.05 |
| legend | iMOVE MOVE / iMOVE · 0.6044 / 0.05 | iHOME HOME / iHOME · 0.6572 / 0.05 |
| motion | sKNEE / sPEAK · 5.8 / 0.1 | sKNEE / sPEAK · 10.3 / 0.1 |
| pitch | sKNEE / sPEAK · 12.5 / 9.7 | sKNEE / sPEAK · 17 / 9.7 |
| plug | iHOME / iMOVE · 4.15 / 0.1 | iHOME / iMOVE · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sKNEE / sPEAK · 1.5 / 0.1 | bDRIVE / kBRAKE · 5 / 0.1 |
| screw | oSHAPE / M3-2 · 7.5 / 0.05 | oEND / M3-2 · 11.5 / 0.05 |
| span | bDRIVE / kBRAKE · 83.9 / 0 | bDRIVE / kBRAKE · 82 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 28.3 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHOME / iMOVE fails column. | iHOME / iMOVE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bDRIVE / kBRAKE fails reach. | bDRIVE / kBRAKE · -2.2928 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDRIVE / neighbour fails adjacent. | bDRIVE / neighbour · -0.6244 / 0.05 |
