# Strike Position Bar · Core

**Proposal on physical hold.** Hand and bench tests have not run.

Centre TUNE, set FREQ low and leave EXC silent. Loop STRIKE into a long RING. Bring HARD up once. Listen to BODY while sliding POS into the quiet middle band, then open SPREAD with the other hand and isolate TOP. Listen for the low pitch to survive as the highest one climbs.

Use the bar to change the next attack. The centre zone should withhold one mode from a fresh hit. Moving POS in the gap should leave the previous tail alone. B adds a separate way to recolour that tail.

Watch POS, HARD, RING, SPREAD. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

The middle node also silences the fundamental or gates a stored tail.

Estimated hot margin -12.293 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Start here for a mallet voice. Compare three equal hits at fixed tuning and check the individual decays before adding a brake.

## Which front to try

Choose Compact at 9 HP. It saves 5 HP against Play and 5 HP against the 14 HP sketch. POS and HARD share a high starting line. Keeping RING and SPREAD together on the right lets the second hand stretch the upper tone without crossing the mallet. Play drops the response pair 10 mm below the mallet. Use that step to find HARD by touch after retuning.

**Try with both fronts fully patched**

With STRIKE looping, mark the quiet POS setting. Turn TUNE, then return to the mark without moving HARD. Reject a grip that catches the position lever, or a null that silences the whole bar.

### Compact · 9 HP

Fit the lower row (BODY, TOP) first, then the upper (STRIKE, EXC, P-CV). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +1.580 mm in projection. Check clearance again with angled leads.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Read STRIKE, EXC, P-CV down the left. Fan cables outward from the bottom socket up. Take BODY, TOP straight down from the foot, away from the input stack.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 11 roles in the [signal diagram](../../C10/P046-Core.md). [Parts by instance](../../C10/P046-Core.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sPOS / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iP-CV / support · 0.65 / 0.05 | iEXC / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 2.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iEXC / oBODY · 18 / 13.68 | iEXC / iP-CV · 44 / 13.68 |
| drape | bTUNE / iP-CV · 13.3148 / 0.1 | iEXC / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iP-CV P-CV / iP-CV · 0.6044 / 0.05 | iSTRIKE STRIKE / iSTRIKE · 0.6572 / 0.05 |
| motion | sHARD / sPOS · 4.573 / 0.1 | sHARD / sPOS · 6.9 / 0.1 |
| pitch | sHARD / sPOS · 11.273 / 9.7 | sHARD / sPOS · 13.6 / 9.7 |
| plug | iEXC / iP-CV · 7.16 / 0.1 | iSTRIKE / sPOS · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sHARD / sPOS · 0.273 / 0.1 | sHARD / sPOS · 2.6 / 0.1 |
| screw | oBODY / M3-2 · 8.11105 / 0.05 | iP-CV / M3-2 · 9.5 / 0.05 |
| span | sPOS / bTUNE · 47.2437 / 0 | sPOS / bTUNE · 34.7191 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 34.32 / 12 | jack shoulders · 104.469 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXC / iP-CV fails column. | 0 / 13.68 | iP-CV / oBODY fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sHARD / sPOS fails reach. | -3.5378 / 0.1 | iP-CV / oBODY fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sHARD / sPOS fails reach. | -2.2542 / 0.1 | sHARD / sPOS fails reach. | -4.2461 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sHARD / sPOS fails reach. | -0.9757 / 0.1 | sHARD / sRING fails reach. | -3.2588 / 0.1 |
