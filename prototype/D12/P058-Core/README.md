# Crest Relay · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send A and B to separate filter cutoffs and PASS to a pulse display. With PLAY high, reset, set unequal RATEA and RATEB and leave ROUND low. A rises first. B leaves the top when A arrives. At B’s trough A starts down.

Only the new owner moves at minimum OVER. Raising it buys the departing wave up to about 7 ms more travel. Zoom in around PASS to see the overlap before ROUND smooths the corners.

Glance at RATEA, RATEB, OVER. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Shortlist for alternating gestures. Verify the raw transfer with ROUND down before listening to the softened version.

## Compare at equal height

Compact at 7 HP saves 7 HP against Play and saves 5 HP over the earlier 12 HP sketch. The step distinguishes the overlap within one short sweep. Prefer Play when the third track still reads as speed. Moving RATEB right by 0.35 mm preserves the common stop and the higher OVER stop.

**Hand trial on both fronts.** Pair RATEA + RATEB, OVER + ROUND. Set both rates together, then leave them fixed. With both outputs patched, sweep OVER while touching ROUND. At minimum count a single PASS per exchange and check A visits the trough before handing over at another crest. Reject a bumped rate or repeated pass.

### Compact · 7 HP

Match the first two stops as a pair. OVER starts higher on the right above ROUND.

Read left to right. Inputs RESET → PLAY sit above outputs A → B → PASS. The PLAY lead clears the PASS lettering by 0.861 mm. Lift the upper leads forward when exchanging B.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 14 HP

Find the rate pair at the top. OVER starts 26 mm lower at the outer right, across from ROUND.

Patch down the left edge, inputs RESET → PLAY, then outputs A → B → PASS. Dress the bundle left and down before reaching right.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P058-Core.md) · [Parts](../../C12/P058-Core.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 9 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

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

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sOVER / neighbour · 0.0837 / 0.05 | iPLAY / neighbour · 1.5 / 0.05 |
| body | oA / support · 0.3847 / 0.05 | iPLAY / support · 1.65 / 0.05 |
| column | iPLAY / oB · 18 / 13.68 | iPLAY / iRESET · 21 / 13.68 |
| drape | iPLAY / kROUND · 10.057 / 0.1 | iPLAY / sRATEA · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sRATEB RATEB / sRATEA RATEA · 2.6817 / 0.05 | sRATEA RATEA / oA A · 5.376 / 0.05 |
| legend | iRESET RESET / iRESET · 0.6572 / 0.05 | iRESET RESET / iRESET · 0.6572 / 0.05 |
| motion | sRATEA / sRATEB · 4.5557 / 0.1 | sRATEA / sRATEB · 9.3 / 0.1 |
| pitch | sRATEA / sRATEB · 11.2557 / 9.7 | sRATEA / sRATEB · 16 / 9.7 |
| plug | iPLAY / iRESET · 2.3452 / 0.1 | iPLAY / iRESET · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sRATEA / sRATEB · 0.2557 / 0.1 | sRATEA / sRATEB · 5 / 0.1 |
| screw | sOVER / M3-1 · 6.25 / 0.05 | oPASS / M3-2 · 11.5 / 0.05 |
| span | sOVER / kROUND · 51.5787 / 0 | sOVER / kROUND · 56.0147 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 25.8247 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 4 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iPLAY / iRESET fails column. | iPLAY / iRESET · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPLAY / iRESET fails column. | iPLAY / iRESET · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -1.3961 / 0.1 |

### Earlier bank

Reducing the original 8 HP arrangement proportionally failed even at 7 HP. The [first trials](../initial-trials.json) retain those coordinates and limits. The revised bank above changes the relationships at that same width.

| HP | Earlier limiting test | Actual / required (mm) |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iPLAY / iRESET fails column. | iPLAY / iRESET · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPLAY / iRESET fails column. | iPLAY / iRESET · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -1.6948 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -0.0943 / 0.1 |
