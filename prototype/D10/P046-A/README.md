# Strike Position Bar · A

**Proposal on physical hold.** Hand and bench tests have not run.

Clock STRIKE slowly, set POS near one end and raise RING. Feed a delayed pulse to DAMP. Listen to BODY with TOP beside it. Move the pulse closer to the following hit until the next attack cuts across the roughly 26 ms brake window.

This gives a short, timed stop where Core would require riding RING by hand. A new strike should cancel the brake. Let both gates fall before trying another stop.

Watch POS, HARD, RING, SPREAD. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

Stored brake time steals the next attack.

Estimated hot margin -14.023 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep for interlocking rhythms if the next hit survives pulses on either side of the trigger edge.

## Which front to try

Choose Compact at 9 HP. It saves 5 HP against Play and 5 HP against the 14 HP sketch. DAMP starts the lower row under the mallet. It leaves the right end free for the BODY and TOP returns. Play moves DAMP to the foot of the input stack. Swap the brake cable there while keeping a finger on POS.

**Try with both fronts fully patched**

Hold a POS null with HARD fixed. Reach for the DAMP lead, adjust TUNE and return. Hold DAMP through a fresh strike and reject a stolen attack or a brake that fires again on release.

### Compact · 9 HP

Fit the lower row (DAMP, BODY, TOP) first, then the upper (STRIKE, EXC, P-CV). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves -0.136 mm in projection. Bring the cord forward over the boot and check the bend with real leads.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Read STRIKE, EXC, P-CV, DAMP down the left. Fan cables outward from the bottom socket up. Take BODY, TOP straight down from the foot, away from the input stack.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 12 roles in the [signal diagram](../../C10/P046-A.md). [Parts by instance](../../C10/P046-A.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

| Legend | Role | Front instance | Action or switch up / down |
|---|---|---|---|
| STRIKE | input | iSTRIKE.panel | Fire a short mallet pulse |
| EXC | input | iEXC.panel | Add excitation continuously before position weighting |
| P-CV | input | iP-CV.panel | Shift the strike point |
| BODY | output | oBODY.panel | Read the weighted body |
| TOP | output | oTOP.panel | Hear the upper mode separately |
| POS | unipolar fader | sPOS.panel | Cross the middle-mode node |
| HARD | unipolar fader | sHARD.panel | Open the high-mode excitation |
| RING | unipolar fader | sRING.panel | Reduce dissipation in all modes |
| SPREAD | unipolar fader | sSPREAD.panel | Raise the uppermost ratio |
| FREQ | continuous | kFREQ.panel | Raise the common frequency |
| TUNE | centre click | bTUNE.panel | Trim all modes above or below centre |
| DAMP | input | iDAMP.panel | Pulse the brake until timeout or next strike |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sPOS / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iSTRIKE / support · 0.65 / 0.05 | iDAMP / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 2.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iDAMP / iEXC · 18 / 13.68 | iDAMP / iP-CV · 29.3333 / 13.68 |
| drape | bTUNE / iP-CV · 13.1823 / 0.1 | iEXC / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iP-CV P-CV / iP-CV · 0.6044 / 0.05 | iSTRIKE STRIKE / iSTRIKE · 0.6572 / 0.05 |
| motion | sHARD / sPOS · 4.573 / 0.1 | sHARD / sPOS · 6.9 / 0.1 |
| pitch | sHARD / sPOS · 11.273 / 9.7 | sHARD / sPOS · 13.6 / 9.7 |
| plug | iDAMP / oBODY · 3.728 / 0.1 | iP-CV / kFREQ · 6.51269 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sHARD / sPOS · 0.273 / 0.1 | sHARD / sPOS · 2.6 / 0.1 |
| screw | iDAMP / M3-2 · 7.72981 / 0.05 | iDAMP / M3-2 · 9.5 / 0.05 |
| span | sPOS / iDAMP · 13.5106 / 0 | sPOS / iDAMP · 14.2376 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 38.7539 / 12 | jack shoulders · 104.469 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 6 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iDAMP / oBODY fails column. | 0 / 13.68 | iDAMP / oBODY fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sHARD / sPOS fails reach. | -2.2542 / 0.1 | iP-CV / kFREQ fails reach. | -5.28387 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sHARD / sPOS fails reach. | -0.9757 / 0.1 | iP-CV / kFREQ fails reach. | -4.01662 / 0.1 |
