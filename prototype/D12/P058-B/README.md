# Crest Relay · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch A and B to matched scope channels and PASS to a counter. Hold PLAY high and reset. At B’s parked trough raise OPPOSE. The B trace should jump toward the same high resting level as A without a new transfer.

Only the smoothed B output changes to its complement about 2.5 V. The ownership circuit still sees the original wave. A live polarity step may be audible.

Glance at RATEA, RATEB, OVER. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Keep as a comparison of output and stored state. Avoid an exposed pitch destination unless the step is wanted.

## Compare at equal height

Compact at 8 HP saves 6 HP against Play and saves 4 HP over the earlier 12 HP sketch. The step distinguishes the overlap within one short sweep. Prefer Play when the third track still reads as speed.

**Hand trial on both fronts.** Pair RATEA + RATEB, OVER + ROUND. Fit all six leads. Identify OPPOSE by sight, set both rates and vary OVER beside ROUND. With B parked, toggle the gate twice. Reject a disturbed rate, an extra PASS or two settled readings that fail to sum to about 5 V.

### Compact · 8 HP

Match the first two stops as a pair. OVER starts higher on the right above ROUND. OPPOSE is third along the upper row.

Read each row left to right. Inputs RESET → PLAY → OPPOSE sit above outputs A → B → PASS. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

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
| adjacent | iRESET / neighbour · 0.6 / 0.05 | iOPPOSE / neighbour · 1.5 / 0.05 |
| body | iRESET / support · 0.75 / 0.05 | iOPPOSE / support · 1.65 / 0.05 |
| column | iOPPOSE / oB · 18 / 13.68 | iOPPOSE / iPLAY · 17.5 / 13.68 |
| drape | iOPPOSE / kROUND · 10.001 / 0.1 | iPLAY / sRATEA · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iPLAY PLAY / iOPPOSE OPPOSE · 2.7248 / 0.05 | sRATEB RATEB / sRATEA RATEA · 7.426 / 0.05 |
| legend | iOPPOSE OPPOSE / iOPPOSE · 0.6572 / 0.05 | iRESET RESET / iRESET · 0.6572 / 0.05 |
| motion | sRATEA / sRATEB · 5.8 / 0.1 | sRATEA / sRATEB · 9.3 / 0.1 |
| pitch | sRATEA / sRATEB · 12.5 / 9.7 | sRATEA / sRATEB · 16 / 9.7 |
| plug | iOPPOSE / iPLAY · 1.6 / 0.1 | iOPPOSE / iPLAY · 7.5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sRATEA / sRATEB · 1.5 / 0.1 | sRATEA / sRATEB · 5 / 0.1 |
| screw | sOVER / M3-1 · 6.25 / 0.05 | oPASS / M3-2 · 8 / 0.05 |
| span | sOVER / kROUND · 51.525 / 0 | sOVER / kROUND · 56.0147 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 34.1321 / 12 | jack shoulders · 90.5 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iOPPOSE / iPLAY fails column. | iOPPOSE / iPLAY · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iOPPOSE / iPLAY fails column. | iOPPOSE / iPLAY · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -0.0943 / 0.1 |
