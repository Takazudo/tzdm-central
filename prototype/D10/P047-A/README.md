# Plucked Charge Line · A

**Proposal on physical hold.** Hand and bench tests have not run.

Set LENGTH for a slow return, BRIGHT halfway and BURST short. Send even PLUCK pulses with a quiet EXC signal. Compare STRING in INVERT up (POS) and down (NEG) at the same PICK level. Use RAW to check that the initial packet spacing holds.

A changes the feedback sign after excitation. Listen for a different set of reinforced pitches at fixed delay, a comparison Core cannot make by shortening the line alone.

Watch LENGTH, LOSS, BRIGHT, PICK. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

A polarity change alters gain or selects both branches for too long.

Estimated hot margin -4.593 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep as a polarity comparison if the spacing survives a level match. Check switch bounce between strikes.

## Which front to try

Choose Compact at 9 HP. It saves 6 HP against Play and 3 HP against the 12 HP sketch. INVERT sits below the return side, across from BURST. Choose the sign with the right hand while the left repeats the attack. Play leaves a longer approach from BRIGHT to the lever. Read POS above the pivot and NEG below before starting the run.

**Try with both fronts fully patched**

Hold LENGTH fixed while scrubbing PICK and adjusting BURST. Reach across to flip INVERT without nudging BRIGHT. Reject an obscured state, a sustained level jump or a gain change mistaken for a pitch shift.

### Compact · 9 HP

Fit the lower row (EXC, RAW) first, then the upper (PLUCK, L-CV, STRING). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +1.580 mm in projection. Check clearance again with angled leads.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP

Read PLUCK, EXC, L-CV down the left. Fan cables outward from the bottom socket up. Take STRING, RAW straight down from the foot, away from the input stack.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 11 roles in the [signal diagram](../../C10/P047-A.md). [Parts by instance](../../C10/P047-A.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

| Legend | Role | Front instance | Action or switch up / down |
|---|---|---|---|
| LENGTH | unipolar fader | sLENGTH.panel | Lengthen the clock period and lower the return pitch |
| LOSS | unipolar fader | sLOSS.panel | Increase loss |
| BRIGHT | unipolar fader | sBRIGHT.panel | Admit more wideband return |
| PICK | unipolar fader | sPICK.panel | Set burst gain independently of delay |
| BURST | continuous | kBURST.panel | Prolong excitation after the leading edge |
| PLUCK | input | iPLUCKPanel | Start a noise window |
| EXC | input | iEXC.panel | Mix external excitation inside the pluck window |
| L-CV | input | iL-CV.panel | Add or subtract electrical length |
| STRING | output | oSTRING.panel | Hear the coloured return before LOSS |
| RAW | output | oRAW.panel | Monitor the reconstructed delay tap before colour |
| INVERT | two-state toggle | leverINVERT | POS / NEG |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sLENGTH / neighbour · 0.25 / 0.05 | iEXC / neighbour · 1.5 / 0.05 |
| body | iPLUCK / support · 0.65 / 0.05 | iEXC / support · 1.65 / 0.05 |
| column | iEXC / iL-CV · 18 / 13.68 | iEXC / iL-CV · 44 / 13.68 |
| drape | iPLUCK / kBURST · 13.3148 / 0.1 | iEXC / kBURST · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 |
| legend | tINVERT POS / tINVERT · 0.1362 / 0.05 | tINVERT POS / tINVERT · 0.1362 / 0.05 |
| motion | sBRIGHT / sPICK · 4.573 / 0.1 | sBRIGHT / sLOSS · 8.566 / 0.1 |
| pitch | sBRIGHT / sPICK · 11.273 / 9.7 | sBRIGHT / sLOSS · 15.266 / 9.7 |
| plug | iEXC / oRAW · 7.16 / 0.1 | iPLUCK / sPICK · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBRIGHT / sPICK · 0.273 / 0.1 | sBRIGHT / sLOSS · 4.266 / 0.1 |
| screw | iEXC / M3-2 · 8.11105 / 0.05 | iL-CV / M3-2 · 9.5 / 0.05 |
| span | sBRIGHT / tINVERT · 51.6672 / 0 | sBRIGHT / tINVERT · 49.6971 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.32 / 12 | jack shoulders · 107.246 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXC / oRAW fails column. | 0 / 13.68 | iL-CV / oSTRING fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sBRIGHT / sPICK fails reach. | -3.5378 / 0.1 | iL-CV / oSTRING fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBRIGHT / sPICK fails reach. | -2.2542 / 0.1 | sBRIGHT / sLOSS fails reach. | -3.9188 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sBRIGHT / sPICK fails reach. | -0.9757 / 0.1 | sBRIGHT / sLOSS fails reach. | -2.8836 / 0.1 |
