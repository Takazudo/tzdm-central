# Strike Position Bar · B

**Proposal on physical hold.** Hand and bench tests have not run.

Set pitch once, put POS near the low end and strike with HARD partway up. Sustain with RING. Slide PICK from bottom to middle to top during the tail. Compare BODY and TOP. Expect a missing middle component, then its return with a stronger top.

Here the listener moves after the modes store energy. Keep PICK still and move POS between hits for the Core comparison. The proposed pickup has three zones, so listen for steps.

Watch POS, HARD, RING, SPREAD, PICK. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

A pickup switch unloads a resonator or substitutes for strike weighting.

Estimated hot margin -21.538 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep as a separate listening experiment. Check recovery when PICK returns and listen for clicks near each boundary.

## Which front to try

Choose Compact at 12 HP. It saves 5 HP against Play and 2 HP against the 14 HP sketch. The two outside levers are POS and PICK. The long reach buys a clear distinction between striking and listening. Play brings PICK inward between HARD and RING. Use the shorter diagonal from POS when moving both points together.

**Try with both fronts fully patched**

Return to the POS null after tuning. With HARD parked, take POS and PICK to opposite ends on successive hits. Reject a layout that makes the two weights easy to exchange or a pickup that drains the stored mode.

### Compact · 12 HP

Fit the lower row (BODY, TOP) first, then the upper (STRIKE, EXC, P-CV). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +5.400 mm in projection. Check clearance again with angled leads.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 17 HP

Read STRIKE, EXC, P-CV down the left. Fan cables outward from the bottom socket up. Take BODY, TOP straight down from the foot, away from the input stack.

85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 12 roles in the [signal diagram](../../C10/P046-B.md). [Parts by instance](../../C10/P046-B.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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
| PICK | unipolar fader | sPICK.panel | Select pickup weights after the modes |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sPICK / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iP-CV / support · 0.65 / 0.05 | iEXC / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 2.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | — | iEXC / iP-CV · 44 / 13.68 |
| drape | bTUNE / iP-CV · 13.3148 / 0.1 | iEXC / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iP-CV P-CV / iP-CV · 0.6044 / 0.05 | iSTRIKE STRIKE / iSTRIKE · 0.6572 / 0.05 |
| motion | sHARD / sPOS · 5.575 / 0.1 | sHARD / sPICK · 7.29 / 0.1 |
| pitch | sHARD / sPOS · 12.275 / 9.7 | sHARD / sPICK · 13.99 / 9.7 |
| plug | iEXC / oBODY · 11.8577 / 0.1 | iSTRIKE / sPOS · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sHARD / sPOS · 1.275 / 0.1 | sHARD / sPICK · 2.99 / 0.1 |
| screw | sPICK / M3-1 · 8.25 / 0.05 | iP-CV / M3-2 · 9.5 / 0.05 |
| span | sPOS / bTUNE · 37.9831 / 0 | sPOS / bTUNE · 25.531 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 49.6 / 12 | jack shoulders · 113.36 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 6 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sHARD / sRING fails reach. | -4.9233 / 0.1 | iP-CV / oBODY fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sHARD / sRING fails reach. | -3.8781 / 0.1 | iP-CV / oBODY fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sHARD / sPOS fails reach. | -2.8369 / 0.1 | sHARD / sPICK fails reach. | -4.4412 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bTUNE / neighbour fails adjacent. | -1.9702 / 0.05 | bTUNE / neighbour fails adjacent. | -3.7278 / 0.05 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). bTUNE / neighbour fails adjacent. | -1.1667 / 0.05 | bTUNE / neighbour fails adjacent. | -3.1252 / 0.05 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bTUNE / neighbour fails adjacent. | -0.3942 / 0.05 | bTUNE / neighbour fails adjacent. | -2.5458 / 0.05 |
