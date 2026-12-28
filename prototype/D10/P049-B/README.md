# Bowed Mode · B

**Proposal on physical hold.** Hand and bench tests have not run.

Start with ROSIN down and both CV leads at zero. Set LOSS for a fragile onset. Hold SPEED steady, ease PRESS up, then bring in ROSIN until SLIP sounds rough. Compare BODY at the same pitch. Lower PRESS again with ROSIN still raised.

B adds filtered grain before friction. A rough SLIP signal can persist while BODY dies away. Compare with Core at the same SPEED to separate a texture change from a pitch change.

Watch PRESS, SPEED, LOSS, ROSIN. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

Wideband grain or logic feedthrough overwhelms the velocity signal.

Estimated hot margin -8.853 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep as a texture option only after a repeatable clean onset. Listen separately for noise bleeding into the resting body.

## Which front to try

Choose Compact at 9 HP. It saves 6 HP against Play and 5 HP against the 14 HP sketch. ROSIN ends the row beyond LOSS. The outermost lever can introduce grain while the two left controls keep their positions. Play puts ROSIN next to SPEED and moves LOSS to the far edge. Compare the onset with two adjacent fingers before resetting the damping.

**Try with both fronts fully patched**

With P-CV and S-CV fitted, sustain a slow SPEED and sweep PRESS. Reach to ROSIN without moving LOSS, then retune. Reject a covered low stop or grain that swamps the body.

### Compact · 9 HP

Fit the lower row (BODY, SLIP) first, then the upper (P-CV, S-CV, EXC). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +1.580 mm in projection. Check clearance again with angled leads.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP

Read P-CV, S-CV, EXC down the left. Fan cables outward from the bottom socket up. Take BODY, SLIP straight down from the foot, away from the input stack.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 11 roles in the [signal diagram](../../C10/P049-B.md). [Parts by instance](../../C10/P049-B.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

| Legend | Role | Front instance | Action or switch up / down |
|---|---|---|---|
| P-CV | input | iP-CV.panel | Add pressure before friction control |
| S-CV | input | iS-CV.panel | Offset speed before direction |
| EXC | input | iEXC.panel | Apply an independent force to the body |
| BODY | output | oBODY.panel | Monitor body displacement |
| SLIP | output | oSLIP.panel | Monitor inverted bow minus body velocity |
| PRESS | unipolar fader | sPRESS.panel | Increase the strength of friction |
| SPEED | unipolar fader | sSPEED.panel | Raise bow velocity magnitude |
| LOSS | unipolar fader | sLOSS.panel | Increase loss |
| FREQ | continuous | kFREQ.panel | Raise the common frequency |
| TUNE | centre click | bTUNE.panel | Trim all modes above or below centre |
| ROSIN | unipolar fader | sROSIN.panel | Add filtered grain to relative velocity |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sPRESS / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iEXC / support · 0.65 / 0.05 | iEXC / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 0.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iEXC / oSLIP · 18 / 13.68 | iEXC / iS-CV · 44 / 13.68 |
| drape | bTUNE / iEXC · 13.3148 / 0.1 | iP-CV / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | sPRESS PRESS / iS-CV S-CV · 1.148 / 0.05 |
| legend | iP-CV P-CV / iP-CV · 0.6044 / 0.05 | iP-CV P-CV / iP-CV · 0.6044 / 0.05 |
| motion | sLOSS / sROSIN · 4.573 / 0.1 | sROSIN / sSPEED · 8.566 / 0.1 |
| pitch | sLOSS / sROSIN · 11.273 / 9.7 | sROSIN / sSPEED · 15.266 / 9.7 |
| plug | iEXC / iS-CV · 7.16 / 0.1 | iP-CV / sPRESS · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLOSS / sROSIN · 0.273 / 0.1 | sROSIN / sSPEED · 4.266 / 0.1 |
| screw | oBODY / M3-2 · 8.11105 / 0.05 | iEXC / M3-2 · 9.5 / 0.05 |
| span | sSPEED / bTUNE · 53.1815 / 0 | sSPEED / bTUNE · 40.5707 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.32 / 12 | jack shoulders · 107.246 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXC / iS-CV fails column. | 0 / 13.68 | iEXC / oBODY fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLOSS / sROSIN fails reach. | -3.5378 / 0.1 | iEXC / oBODY fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sLOSS / sROSIN fails reach. | -2.2542 / 0.1 | bTUNE / neighbour fails adjacent. | -4.3615 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sLOSS / sROSIN fails reach. | -0.9757 / 0.1 | bTUNE / neighbour fails adjacent. | -3.6834 / 0.05 |
