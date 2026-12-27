# Crest Relay · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Send A to pan and B to a resonant filter. With PLAY high, set LEAD down to B at least 50 ms before releasing RESET. Listen for the filter to descend first. Repeat with LEAD up to A and hear pan move first.

The initial owner changes at reset. The low A and high B starting levels stay the same. A live flick should leave the current exchange alone.

Glance at RATEA, RATEB, OVER. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Choose for a composed opening. Keep the lever away from the hand that rides the overlap.

## Compare at equal height

Compact at 8 HP saves 6 HP against Play and saves 4 HP over the earlier 12 HP sketch. The step distinguishes the overlap within one short sweep. Prefer Play when the third track still reads as speed.

**Hand trial on both fronts.** Pair RATEA + RATEB, OVER + ROUND. Watch PASS with both outputs fitted. Compare both starting orders with the rate pair untouched, then increase OVER beside ROUND. Reject a hidden A or B switch mark, a rate bump or a live flip that issues a pulse.

### Compact · 8 HP

Match the first two stops as a pair. OVER starts higher on the right above ROUND. LEAD sits left of ROUND above RESET.

Read each row left to right. Inputs RESET → PLAY sit above outputs A → B → PASS. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 14 HP

Find the rate pair at the top. OVER starts 26 mm lower at the outer right, across from ROUND. LEAD is tucked under RATEA with ROUND lower and to its right.

Patch down the left edge, inputs RESET → PLAY, then outputs A → B → PASS. Dress the bundle left and down before reaching right.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P058-A.md) · [Parts](../../C12/P058-A.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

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
| two-state toggle | LEAD · A · B | parttLEAD | C908280 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sOVER / neighbour · 0.9 / 0.05 | iPLAY / neighbour · 1.5 / 0.05 |
| body | sOVER / support · 0.9 / 0.05 | iPLAY / support · 1.65 / 0.05 |
| column | iPLAY / oB · 18 / 13.68 | iPLAY / iRESET · 21 / 13.68 |
| drape | iPLAY / kROUND · 10.0749 / 0.1 | iPLAY / sRATEA · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tLEAD A / tLEAD LEAD · 0.562 / 0.05 | tLEAD A / tLEAD LEAD · 0.562 / 0.05 |
| legend | tLEAD A / tLEAD · 0.05 / 0.05 | tLEAD A / tLEAD · 0.05 / 0.05 |
| motion | sRATEA / sRATEB · 5.8 / 0.1 | sRATEA / sRATEB · 9.3 / 0.1 |
| pitch | sRATEA / sRATEB · 12.5 / 9.7 | sRATEA / sRATEB · 16 / 9.7 |
| plug | iPLAY / iRESET · 4.15 / 0.1 | iPLAY / iRESET · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sRATEA / sRATEB · 1.5 / 0.1 | kROUND / tLEAD · 4.05677 / 0.1 |
| screw | sOVER / M3-1 · 6.25 / 0.05 | oPASS / M3-2 · 11.5 / 0.05 |
| span | sOVER / kROUND · 51.525 / 0 | sOVER / kROUND · 56.0147 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 28.3 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 4 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iPLAY / iRESET fails column. | iPLAY / iRESET · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPLAY / iRESET fails column. | iPLAY / iRESET · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -1.6948 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sRATEA / sRATEB fails reach. | sRATEA / sRATEB · -0.0943 / 0.1 |
