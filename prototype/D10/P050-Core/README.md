# Overblown Pipe · Core

**Proposal on physical hold.** Hand and bench tests have not run.

Set FREQ and TUNE once, then use modest HISS. With BREATH and V-CV cabled at zero, raise AIR past the register break and relax it. Compare PIPE against WIND. Repeat using a slow BREATH ramp with AIR and VENT both at 40%.

Core targets a second partial above the break. VENT should raise both switching points. Compare the up and down crossings against the continuous jet before trying A’s extra interval.

Watch AIR, HISS, VENT. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

The thresholds collapse or the two registers continue together.

Estimated hot margin -16.408 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep for the clearest register comparison. At the stated 40% settings and zero V-CV, check the predicted BREATH crossings near 1.45 and 0.45 V.

## Which front to try

Choose Compact at 7 HP. It saves 6 HP against Play and 5 HP against the 12 HP sketch. The pressure pair shares one baseline. Pitch sits between the lower stops and the two rows of plugs, leaving AIR a straight return. Play puts BREATH above V-CV along the left edge and drops HISS below the pair. Change colour independently after locating the break.

**Try with both fronts fully patched**

Leave VENT on a mark. Ride AIR over the break and back to its lower stop without catching a plug, then return both pressure sources to zero. Reject identical switch points or a sustained pipe at rest.

### Compact · 7 HP

Fit the lower row (PIPE, WIND) first, then the upper (BREATH, V-CV). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +0.986 mm in projection. Check clearance again with angled leads.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

Read BREATH, V-CV down the left. Fan cables outward from the bottom socket up. Take PIPE, WIND straight down from the foot, away from the input stack.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 9 roles in the [signal diagram](../../C10/P050-Core.md). [Parts by instance](../../C10/P050-Core.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | bTUNE / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iBREATH / support · 0.75 / 0.05 | iBREATH / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 8.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iBREATH / oPIPE · 18 / 13.68 | iBREATH / iV-CV · 88 / 13.68 |
| drape | bTUNE / iV-CV · 9.46484 / 0.1 | iBREATH / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iV-CV V-CV / iV-CV · 0.6044 / 0.05 | oWIND WIND / oWIND · 0.6116 / 0.05 |
| motion | sAIR / sVENT · 4.98 / 0.1 | bTUNE / sHISS · 9.63848 / 0.1 |
| pitch | sAIR / sVENT · 11.68 / 9.7 | sAIR / sVENT · 17.82 / 9.7 |
| plug | iBREATH / iV-CV · 5.973 / 0.1 | iBREATH / sAIR · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bTUNE / kFREQ · 0.481223 / 0.1 | bTUNE / sHISS · 4.48848 / 0.1 |
| screw | sHISS / M3-1 · 6.25 / 0.05 | iV-CV / M3-2 · 9.5 / 0.05 |
| span | sAIR / sHISS · 66.582 / 0 | sAIR / sHISS · 51.7979 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 29.968 / 12 | jack shoulders · 101.781 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 4 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iBREATH / iV-CV fails column. | 0 / 13.68 | iV-CV / oPIPE fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -3.70584 / 0.1 | iV-CV / oPIPE fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -1.68846 / 0.1 | iV-CV / oPIPE fails column. | 0 / 13.68 |
