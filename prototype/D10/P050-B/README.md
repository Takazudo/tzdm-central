# Overblown Pipe · B

**Proposal on physical hold.** Hand and bench tests have not run.

Patch a steady BREATH, V-CV and a gate to TONGUE. Bring AIR into the high register. Hold TONGUE high, listen for WIND to stop and follow PIPE through the gap. Raise VENT during the gap, lower AIR and release the gate.

Core requires taking the breath away. Here the jet can stop while the register detector keeps following pressure. The remaining pipe energy should fade across the gate edge.

Watch AIR, HISS, VENT. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

The interruption discharges the pipe or freezes the threshold state.

Estimated hot margin -19.668 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep for separated syllables if a short gate leaves a measurable tail. Compare a second release with pressure still present.

## Which front to try

Choose Compact at 7 HP. It saves 6 HP against Play and 7 HP against the 14 HP sketch. TONGUE sits 2.5 mm higher between the two control inputs. The low staggered outputs let the gate lead fall between PIPE and WIND. Play puts TONGUE last in the input stack with PIPE farther to its right. Repitch during a pause without crossing the gate lead.

**Try with both fronts fully patched**

Keep all three inputs patched. Hold VENT on its mark for a complete AIR sweep. On Compact, trace TONGUE between BREATH and V-CV, 2.5 mm above their centres. On Play, trace TONGUE below V-CV at the bottom of the left input stack. Reject a fouled lower stop, a frozen register or a new attack when released at zero AIR and BREATH.

### Compact · 7 HP

Fit the lower row (PIPE, WIND) first, then the upper (BREATH, TONGUE, V-CV). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves -1.010 mm in projection. Bring the cord forward over the boot and check the bend with real leads.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

Read BREATH, V-CV, TONGUE down the left. Fan cables outward from the bottom socket up. Take PIPE, WIND straight down from the foot, away from the input stack.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 10 roles in the [signal diagram](../../C10/P050-B.md). [Parts by instance](../../C10/P050-B.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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
| TONGUE | input | iTONGUE.panel | Interrupt excitation without discharging the pipe |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | bTUNE / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iBREATH / support · 0.75 / 0.05 | iBREATH / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 8.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iBREATH / oPIPE · 18 / 13.68 | iBREATH / iV-CV · 44 / 13.68 |
| drape | bTUNE / iTONGUE · 8.38141 / 0.1 | iBREATH / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTONGUE TONGUE / iBREATH BREATH · 0.6304 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iV-CV V-CV / iV-CV · 0.6044 / 0.05 | oWIND WIND / oWIND · 0.6116 / 0.05 |
| motion | sAIR / sVENT · 4.98 / 0.1 | bTUNE / sHISS · 9.63848 / 0.1 |
| pitch | sAIR / sVENT · 11.68 / 9.7 | sAIR / sVENT · 17.82 / 9.7 |
| plug | oPIPE / oWIND · 1.98 / 0.1 | iBREATH / sAIR · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bTUNE / kFREQ · 0.481223 / 0.1 | bTUNE / sHISS · 4.48848 / 0.1 |
| screw | sHISS / M3-1 · 6.25 / 0.05 | iTONGUE / M3-2 · 9.5 / 0.05 |
| span | sVENT / iTONGUE · 33.25 / 0 | sVENT / iTONGUE · 10.3114 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 25.4346 / 12 | jack shoulders · 101.781 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oPIPE / oWIND fails column. | 0 / 13.68 | iTONGUE / oPIPE fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -1.68846 / 0.1 | iTONGUE / oPIPE fails column. | 0 / 13.68 |
