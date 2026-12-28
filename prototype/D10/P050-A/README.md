# Overblown Pipe · A

**Proposal on physical hold.** Hand and bench tests have not run.

Set AIR low, patch BREATH and V-CV, and hold VENT steady. Sweep AIR into the upper register with BORE up at 2. Repeat with BORE down at 3. Compare the high PIPE pitch against the same low note and check WIND for an unchanged source.

The upper target moves from twice to three times the lower frequency. Core keeps the first interval. Change BORE between phrases first because the upper tail may still be present.

Watch AIR, HISS, VENT. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

Only one upper integrator changes rate and the interval lands near √6.

Estimated hot margin -16.908 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep if the two upper states are distinct. Check both integrators if the ratio lands near the square root of six.

## Which front to try

Choose Compact at 8 HP. It saves 5 HP against Play and 4 HP against the 12 HP sketch. BORE sits below the pitch knobs. Set it before the pressure sweep, away from the HISS stroke. Play aligns the lever with FREQ and TUNE. More lateral space helps a second hand choose the interval while AIR is held.

**Try with both fronts fully patched**

Reach both AIR stops with VENT marked. Read both BORE numbers and switch without brushing either knob. Reject an indistinct number, a pressure obstruction or an interval between the two targets.

### Compact · 8 HP

Fit the lower row (PIPE, WIND) first, then the upper (BREATH, V-CV). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +2.766 mm in projection. Check clearance again with angled leads.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

Read BREATH, V-CV down the left. Fan cables outward from the bottom socket up. Take PIPE, WIND straight down from the foot, away from the input stack.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 10 roles in the [signal diagram](../../C10/P050-A.md). [Parts by instance](../../C10/P050-A.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

| Legend | Role | Front instance | Action or switch up / down |
|---|---|---|---|
| AIR | unipolar fader | sAIR.panel | Raise drive and cross the register break |
| HISS | unipolar fader | sHISS.panel | Blend in bright turbulence |
| VENT | unipolar fader | sVENT.panel | Raise both transition thresholds |
| FREQ | continuous | kFREQ.panel | Raise the common frequency |
| TUNE | centre click | bTUNE.panel | Trim all modes above or below centre |
| BREATH | input | iBREATH.panel | Apply external wind pressure |
| V-CV | input | iV-CV.panel | Raise vent setting electrically |
| PIPE | output | oPIPE.panel | Combine lower and upper resonances |
| WIND | output | oWIND.panel | Hear the gated jet independently |
| BORE | two-state toggle | leverBORE | 2 / 3 |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sAIR / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iBREATH / support · 0.65 / 0.05 | iBREATH / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 1.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | — | iBREATH / iV-CV · 88 / 13.68 |
| drape | iV-CV / tBORE · 6.27042 / 0.1 | iBREATH / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBORE 2 / tBORE BORE · 0.578 / 0.05 | tBORE 2 / tBORE BORE · 0.578 / 0.05 |
| legend | tBORE 2 / tBORE · 0.05 / 0.05 | tBORE 2 / tBORE · 0.05 / 0.05 |
| motion | kFREQ / sAIR · 5.8449 / 0.1 | bTUNE / tBORE · 8.42 / 0.1 |
| pitch | sAIR / sVENT · 14.4 / 9.7 | sAIR / sVENT · 17.82 / 9.7 |
| plug | iV-CV / tBORE · 6.37042 / 0.1 | iBREATH / sAIR · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bTUNE / tBORE · 0.392534 / 0.1 | bTUNE / tBORE · 2.32 / 0.1 |
| screw | sHISS / M3-1 · 6.25 / 0.05 | iV-CV / M3-2 · 9.5 / 0.05 |
| span | sAIR / tBORE · 42.8585 / 0 | sAIR / tBORE · 41.2896 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.3874 / 12 | jack shoulders · 101.781 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -4.6626 / 0.1 | iV-CV / oPIPE fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -1.995 / 0.1 | iV-CV / oPIPE fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bTUNE / neighbour fails adjacent. | -0.7989 / 0.05 | kFREQ / tBORE fails reach. | -5.0261 / 0.1 |
