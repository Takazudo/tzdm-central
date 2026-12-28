# Sympathetic Bridge · Core

**Proposal on physical hold.** Hand and bench tests have not run.

Patch LINK at zero and monitor A and B separately. Set FREQ, centre DETUNE and match long tails. Pulse HIT with BRIDGE down. Raise BRIDGE and repeat. Listen for B to peak after A, then turn DETUNE until the exchange weakens.

The two outer controls set independent decay times. BRIDGE changes the exchange in both directions. Unlike A, this reference keeps the two coupling gains matched. MIX can hide opposing displacements.

Watch BRIDGE, TAILA, TAILB. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

Wrong difference polarity adds energy or synchronizes the bodies without exchange.

Estimated hot margin -3.228 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Prioritise this pair for listening. Keep the separate outputs in the comparison even when MIX sounds quiet.

## Which front to try

Choose Compact at 9 HP. It saves 4 HP against Play and 3 HP against the 12 HP sketch. BRIDGE sits 4 mm lower than the two tails. The input pair straddles LINK above the three listening sockets. Play deepens the centre step to 10 mm and puts MIX between A and B below the pitch pair. Find the coupler from the middle output.

**Try with both fronts fully patched**

With A, B and LINK cabled, park both tails halfway. Move BRIDGE alone by touch, then compare the two outputs after a single hit. Reject a mistaken tail movement or a rising combined envelope under fixed settings.

### Compact · 9 HP

Fit the lower row (A, MIX, B) first, then the upper (HIT, A-IN, LINK, B-IN). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves -1.280 mm in projection. Bring the cord forward over the boot and check the bend with real leads.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

Read HIT, A-IN, B-IN, LINK down the left. Fan cables outward from the bottom socket up. Take A, MIX, B straight down from the foot, away from the input stack.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 12 roles in the [signal diagram](../../C10/P048-Core.md). [Parts by instance](../../C10/P048-Core.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

| Legend | Role | Front instance | Action or switch up / down |
|---|---|---|---|
| FREQ | continuous | kFREQ.panel | Raise the common frequency |
| DETUNE | centre click | bDETUNE.panel | Trim only body B |
| BRIDGE | unipolar fader | sBRIDGE.panel | Exchange displacement through a spring term |
| TAILA | unipolar fader | sTAILA.panel | Lengthen A |
| TAILB | unipolar fader | sTAILB.panel | Lengthen B |
| HIT | input | iHIT.panel | Pulse body A only |
| A-IN | input | iA-IN.panel | Add a continuous force to A |
| B-IN | input | iB-IN.panel | Add a continuous force to B |
| LINK | input | iLINK.panel | Increase coupling electrically |
| A | output | oA.panel | Isolate body A |
| B | output | oB.panel | Isolate body B |
| MIX | output | oMIX.panel | Hear the signed sum of both displacements |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sTAILA / neighbour · 0.25 / 0.05 | bDETUNE / neighbour · 1 / 0.05 |
| body | iB-IN / support · 0.65 / 0.05 | iA-IN / support · 1.65 / 0.05 |
| centre | bDETUNE / label mask · 4.9 / 0.05 | bDETUNE / label mask · 9.47287 / 0.05 |
| column | iA-IN / oA · 18 / 13.68 | iA-IN / iB-IN · 29.3333 / 13.68 |
| drape | bDETUNE / iB-IN · 13.3148 / 0.1 | iA-IN / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDETUNE + / bDETUNE DETUNE · 0.622 / 0.05 | bDETUNE + / bDETUNE DETUNE · 0.622 / 0.05 |
| legend | iA-IN A-IN / iA-IN · 0.626 / 0.05 | iHIT HIT / iHIT · 0.71 / 0.05 |
| motion | sBRIDGE / sTAILA · 10.21 / 0.1 | sBRIDGE / sTAILA · 11.12 / 0.1 |
| pitch | sBRIDGE / sTAILA · 16.91 / 9.7 | sBRIDGE / sTAILA · 17.82 / 9.7 |
| plug | iA-IN / iHIT · 1.44 / 0.1 | oA / oMIX · 5.32 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iA-IN / iHIT · 1.44 / 0.1 | iB-IN / kFREQ · 3.51269 / 0.1 |
| screw | sTAILB / M3-1 · 6.25 / 0.05 | sTAILB / M3-1 · 7.25 / 0.05 |
| span | sBRIDGE / bDETUNE · 56.8867 / 0 | sBRIDGE / bDETUNE · 53.5685 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.32 / 12 | jack shoulders · 101.781 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA-IN / iHIT fails column. | 0 / 13.68 | iLINK / oA fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iA-IN / iHIT fails column. | 0 / 13.68 | iLINK / oA fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iA-IN / iHIT fails column. | 0 / 13.68 | oA / oMIX fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bDETUNE / neighbour fails adjacent. | -0.6412 / 0.05 | oA / oMIX fails column. | 0 / 13.68 |
