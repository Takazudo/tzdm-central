# Crest Relay · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch A and B to matched scope channels and PASS to a counter. Set OVER and ROUND low. Hold PLAY high and reset. At the first transfer mark A’s resting crest. At the next transfer B parks at its trough and A starts down. Raise OPPOSE during B’s rest. Compare the new B level with the earlier A crest.

Only the smoothed B output changes to its complement about 2.5 V. The ownership circuit still sees the original wave. A live polarity step may be audible.

Glance at RATEA, RATEB, OVER. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Choose Compact for a fixed six-lead patch and Play for frequent swaps. Avoid an exposed pitch destination unless the step is wanted.

## Compare at equal height

Compact at 7 HP saves 7 HP against Play and saves 5 HP over the earlier 12 HP sketch. The step distinguishes the overlap within one short sweep. Prefer Play when the third track still reads as speed. RATEB moves right by 0.35 mm. Restaggering all six sockets puts 0.12 mm between the closest plug bodies. Moving the PASS name right by 0.85 mm leaves 0.298 mm to the OPPOSE shadow.

**Hand trial on both fronts.** Pair RATEA + RATEB, OVER + ROUND. Fit all six leads. Find OPPOSE, set both rates and ride OVER beside ROUND. Return OVER to minimum. Count one normal PASS per handover. Between handovers, toggle OPPOSE twice while B remains parked. Reject a rate bump, any additional PASS caused by OPPOSE or a pair of settled B readings with the gate low and high that fail to sum to about 5 V.

### Compact · 7 HP

Match the first two stops as a pair. OVER starts higher on the right above ROUND. OPPOSE is third along the upper row.

Read left to right. Inputs RESET → PLAY → OPPOSE sit above outputs A → B → PASS. Fit A, B and PASS before RESET, PLAY and OPPOSE. Bring the upper cords forward over the plug bodies. With all six fitted, follow PASS just right of OPPOSE. Choose Play if the lower plugs need frequent changes.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 14 HP

Find the rate pair at the top. OVER starts 26 mm lower at the outer right, across from ROUND. OPPOSE is the last black socket above A.

Patch down the left edge, inputs RESET → PLAY → OPPOSE, then outputs A → B → PASS. Dress the bundle left and down before reaching right.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P058-B.md) · [Parts](../../C12/P058-B.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 10 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| input | RESET | iRESET.panel | C56407603 |
| input | PLAY | iPLAY.panel | C56407603 |
| output | A | oA.panel | C56407603 |
| output | B | oB.panel | C56407603 |
| output | PASS | oPASS.panel | C56407603 |
| unipolar fader | RATEA | partsRATEA | C17590043 |
| unipolar fader | RATEB | partsRATEB | C17590043 |
| unipolar fader | OVER | partsOVER | C17590043 |
| continuous | ROUND | partkROUND | C5830005 |
| input | OPPOSE | iOPPOSE.panel | C56407603 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iRESET / neighbour · 0.08 / 0.05 | iOPPOSE / neighbour · 1.5 / 0.05 |
| body | iRESET / support · 0.23 / 0.05 | iOPPOSE / support · 1.65 / 0.05 |
| column | iOPPOSE / oB · 18 / 13.68 | iOPPOSE / iPLAY · 17.5 / 13.68 |
| drape | iOPPOSE / kROUND · 10 / 0.1 | iPLAY / sRATEA · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iPLAY PLAY / iOPPOSE OPPOSE · 1.2448 / 0.05 | sRATEB RATEB / sRATEA RATEA · 7.426 / 0.05 |
| legend | iOPPOSE OPPOSE / iOPPOSE · 0.6572 / 0.05 | iRESET RESET / iRESET · 0.6572 / 0.05 |
| motion | sRATEA / sRATEB · 4.5557 / 0.1 | sRATEA / sRATEB · 9.3 / 0.1 |
| pitch | sRATEA / sRATEB · 11.2557 / 9.7 | sRATEA / sRATEB · 16 / 9.7 |
| plug | iOPPOSE / iPLAY · 0.12 / 0.1 | iOPPOSE / iPLAY · 7.5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iOPPOSE / iPLAY · 0.12 / 0.1 | sRATEA / sRATEB · 5 / 0.1 |
| screw | sOVER / M3-1 · 6.25 / 0.05 | oPASS / M3-2 · 8 / 0.05 |
| span | sOVER / kROUND · 51.5787 / 0 | sOVER / kROUND · 56.0147 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 30.8058 / 12 | jack shoulders · 90.5 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iOPPOSE / iPLAY fails column. | iOPPOSE / iPLAY · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iOPPOSE / iPLAY fails column. | iOPPOSE / iPLAY · 0 / 13.68 |

### Earlier bank

Reducing the original 8 HP arrangement proportionally failed even at 7 HP. The [first trials](../initial-trials.json) retain those coordinates and limits. The revised bank above changes the relationships at that same width.

| HP | Earlier limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iOPPOSE / iPLAY fails column. | iOPPOSE / iPLAY · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iOPPOSE / iPLAY fails column. | iOPPOSE / iPLAY · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -0.0943 / 0.1 |
