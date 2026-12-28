# Sympathetic Bridge · A

**Proposal on physical hold.** Hand and bench tests have not run.

Match the two pitches and tails. Keep BRIDGE steady with LINK at zero. Send equal, isolated short pulses into A-IN and B-IN in turn. Increase WEIGHT between pairs and compare the first peaks at B and A. Listen for B to respond more slowly.

Core offers a common transfer level. WEIGHT biases the two responses in opposite directions. Hold the knob still during each decay because moving the coupling can add energy.

Watch BRIDGE, TAILA, TAILB. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

A nominally reciprocal control changes both gains in the same direction.

Estimated hot margin -6.291 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep as a second study after matching the bodies. Repeat with the input cables swapped to rule out unequal sources.

## Which front to try

Choose Compact at 10 HP. It saves 5 HP against Play and 2 HP against the 12 HP sketch. WEIGHT drops below FREQ and DETUNE, directly under BRIDGE. The triangle makes the reciprocal balance the lowest knob. Play levels the three knobs. The larger horizontal gaps let one hand stay on WEIGHT while the other changes the bridge.

**Try with both fronts fully patched**

Start with A, B and LINK patched and both tails halfway. Slide BRIDGE alone, then pinch WEIGHT under it without turning DETUNE. Reject confused controls or both transfers strengthening together.

### Compact · 10 HP

Fit the lower row (A, MIX, B) first, then the upper (HIT, A-IN, LINK, B-IN). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves -0.417 mm in projection. Bring the cord forward over the boot and check the bend with real leads.

50.5 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP

Read HIT, A-IN, B-IN, LINK down the left. Fan cables outward from the bottom socket up. Take A, MIX, B straight down from the foot, away from the input stack.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 13 roles in the [signal diagram](../../C10/P048-A.md). [Parts by instance](../../C10/P048-A.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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
| WEIGHT | continuous | kWEIGHT.panel | Shift bridge response toward A and reduce B reciprocally |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sTAILA / neighbour · 0.25 / 0.05 | bDETUNE / neighbour · 1 / 0.05 |
| body | iB-IN / support · 0.65 / 0.05 | iA-IN / support · 1.65 / 0.05 |
| centre | bDETUNE / label mask · 1.9 / 0.05 | bDETUNE / label mask · 11.2996 / 0.05 |
| column | iA-IN / oA · 18 / 13.68 | iA-IN / iB-IN · 29.3333 / 13.68 |
| drape | iA-IN / kWEIGHT · 7.23008 / 0.1 | iA-IN / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDETUNE + / bDETUNE DETUNE · 0.622 / 0.05 | bDETUNE + / bDETUNE DETUNE · 0.622 / 0.05 |
| legend | iA-IN A-IN / iA-IN · 0.626 / 0.05 | iHIT HIT / iHIT · 0.71 / 0.05 |
| motion | bDETUNE / kWEIGHT · 6.74093 / 0.1 | bDETUNE / kWEIGHT · 8.9 / 0.1 |
| pitch | sBRIDGE / sTAILA · 19.5 / 9.7 | sBRIDGE / sTAILA · 22.9 / 9.7 |
| plug | iA-IN / iLINK · 3.166 / 0.1 | iB-IN / kFREQ · 6.51269 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bDETUNE / kWEIGHT · 0.740931 / 0.1 | bDETUNE / kWEIGHT · 2.9 / 0.1 |
| screw | sTAILB / M3-1 · 6.25 / 0.05 | sTAILB / M3-1 · 7.25 / 0.05 |
| span | sBRIDGE / kWEIGHT · 51.75 / 0 | sBRIDGE / bDETUNE · 51.8815 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 39.5 / 12 | jack shoulders · 107.246 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA-IN / iHIT fails column. | 0 / 13.68 | iLINK / oA fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iA-IN / iHIT fails column. | 0 / 13.68 | iLINK / oA fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iA-IN / iHIT fails column. | 0 / 13.68 | oA / oMIX fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bDETUNE / kWEIGHT fails reach. | -1.87589 / 0.1 | kFREQ / kWEIGHT fails reach. | -6.8883 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bDETUNE / kWEIGHT fails reach. | -0.612422 / 0.1 | bDETUNE / kWEIGHT fails reach. | -5.5041 / 0.1 |
