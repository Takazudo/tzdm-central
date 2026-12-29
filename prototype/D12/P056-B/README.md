# Rotating Ellipse · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Feed X to a filter, Y to a folder and DIAG to an attenuated echo send. With LEAN centred and equal radii, listen for the echo to crest between the other two. Pull WIDTH to zero without changing HEIGHT.

A third jack follows half the sum of the finished axes. The weights stay fixed. The angle can move as the ellipse flattens, leaving half of Y on DIAG when X closes.

Glance at RATE, WIDTH, HEIGHT. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Choose this for three related modulations. Avoid promising a fixed phase away from equal amplitudes and quadrature.

## Compare at equal height

Compact at 8 HP saves 5 HP against Play and saves 2 HP over the earlier 10 HP sketch. Use the short reach across the radii for flattening. Play gives the speed hand a separate starting height.

**Hand trial on both fronts.** Pair WIDTH + HEIGHT. Trace all three output leads back from their destinations. Move WIDTH and HEIGHT together, then only WIDTH. Reject a mistaken DIAG plug, a shifted RATE or an echo that vanishes with X while Y is moving.

### Compact · 8 HP

Find the two aligned radii to the right of the slightly raised RATE. ROUND and LEAN sit below the bank. DIAG follows X and Y on the lower row.

Read each row left to right. Inputs SPEED → SYNC sit above outputs X → Y → DIAG. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 13 HP

RATE drops by 20 mm relative to the radii. Find LEAN below HEIGHT and step down left to ROUND. DIAG finishes the output column.

Patch down the left edge, inputs SPEED → SYNC, then outputs X → Y → DIAG. Dress the bundle left and down before reaching right.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P056-B.md) · [Parts](../../C12/P056-B.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 10 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| continuous | ROUND | partkROUND | C5830005 |
| centre click | LEAN | partbLEAN | C5440403 |
| unipolar fader | RATE | partsRATE | C17590043 |
| unipolar fader | WIDTH | partsWIDTH | C17590043 |
| unipolar fader | HEIGHT | partsHEIGHT | C17590043 |
| input | SPEED | iSPEED.panel | C56407603 |
| input | SYNC | iSYNC.panel | C56407603 |
| output | X | oX.panel | C56407603 |
| output | Y | oY.panel | C56407603 |
| output | DIAG | oDIAG.panel | C56407603 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kROUND / neighbour · 1 / 0.05 | iSPEED / neighbour · 1.5 / 0.05 |
| body | oDIAG / support · 1.15 / 0.05 | iSPEED / support · 1.65 / 0.05 |
| centre | bLEAN / label mask · 3.9 / 0.05 | bLEAN / label mask · 11.2996 / 0.05 |
| column | iSPEED / oX · 18 / 13.68 | iSPEED / iSYNC · 21 / 13.68 |
| drape | bLEAN / iSYNC · 10.1826 / 0.1 | iSPEED / sRATE · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bLEAN + / bLEAN LEAN · 1.2816 / 0.05 | bLEAN + / bLEAN LEAN · 1.2816 / 0.05 |
| legend | iSYNC SYNC / iSYNC · 0.626 / 0.05 | iSPEED SPEED / iSPEED · 0.6572 / 0.05 |
| motion | sHEIGHT / sWIDTH · 6.1 / 0.1 | sHEIGHT / sWIDTH · 8.3 / 0.1 |
| pitch | sHEIGHT / sWIDTH · 12.8 / 9.7 | sHEIGHT / sWIDTH · 15 / 9.7 |
| plug | iSPEED / iSYNC · 4.15 / 0.1 | iSPEED / iSYNC · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sHEIGHT / sWIDTH · 1.8 / 0.1 | sHEIGHT / sWIDTH · 4 / 0.1 |
| screw | oX / M3-2 · 7.5 / 0.05 | sHEIGHT / M3-1 · 9.25 / 0.05 |
| span | sWIDTH / sHEIGHT · 71.923 / 0 | sWIDTH / sHEIGHT · 71.011 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.3 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iSPEED / iSYNC fails column. | iSPEED / iSYNC · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bLEAN / kROUND fails reach. | bLEAN / kROUND · -3.1117 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bLEAN / kROUND fails reach. | bLEAN / kROUND · -0.5509 / 0.1 |
