# Plucked Charge Line · B

**Proposal on physical hold.** Hand and bench tests have not run.

Patch PLUCK, EXC and a long gate to TOUCH. Set LENGTH high, ease LOSS down and raise PICK. Let a note ring, hold TOUCH for several returns, pluck once more while held, then release. Follow the last packet on RAW and the fading colour on STRING.

TOUCH attenuates the recirculating signal while the gate stays high. A fresh attack still enters and stored charge can emerge. Core needs a manual LOSS move for a similar stop.

Watch LENGTH, LOSS, BRIGHT, PICK. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

A delayed packet survives damping and restarts the note.

Estimated hot margin -3.043 mA against the proposed 96 mA screen. This fails the screen. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep for rhythmically shortened tails. Check a one-pass pluck during the gate before treating it as a reliable mute.

## Which front to try

Choose Compact at 9 HP. It saves 6 HP against Play and 3 HP against the 12 HP sketch. TOUCH lies between EXC and RAW in the lower row. The attack hand can stay above EXC while the return is cut. Play puts TOUCH last on the left and sets STRING farther inward so their legends separate even with both leads hanging.

**Try with both fronts fully patched**

Adjust BURST while scrubbing PICK beside the patched leads. With LENGTH still on its mark, trace TOUCH and release after several returns. Reject a revived note or a reach that grazes the clock control.

### Compact · 9 HP

Fit the lower row (EXC, TOUCH, RAW) first, then the upper (PLUCK, L-CV, STRING). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves -0.136 mm in projection. Bring the cord forward over the boot and check the bend with real leads.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP

Read PLUCK, EXC, L-CV, TOUCH down the left. Fan cables outward from the bottom socket up. Take STRING, RAW straight down from the foot, away from the input stack.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 11 roles in the [signal diagram](../../C10/P047-B.md). [Parts by instance](../../C10/P047-B.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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
| TOUCH | input | iTOUCHPanel | Attenuate the return while held |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sLENGTH / neighbour · 0.25 / 0.05 | iEXC / neighbour · 1.5 / 0.05 |
| body | iPLUCK / support · 0.65 / 0.05 | iEXC / support · 1.65 / 0.05 |
| column | iEXC / iL-CV · 18 / 13.68 | iEXC / iL-CV · 29.3333 / 13.68 |
| drape | iPLUCK / kBURST · 13.3148 / 0.1 | iEXC / kBURST · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOSS LOSS / sLENGTH LENGTH · 2.109 / 0.05 | oSTRING STRING / iTOUCH TOUCH · 2.6772 / 0.05 |
| legend | iL-CV L-CV / iL-CV · 0.6044 / 0.05 | iL-CV L-CV / kBURST · 0.38365 / 0.05 |
| motion | sBRIGHT / sPICK · 4.573 / 0.1 | sBRIGHT / sLOSS · 8.566 / 0.1 |
| pitch | sBRIGHT / sPICK · 11.273 / 9.7 | sBRIGHT / sLOSS · 15.266 / 9.7 |
| plug | iEXC / iTOUCH · 3.728 / 0.1 | iL-CV / kBURST · 7.11154 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBRIGHT / sPICK · 0.273 / 0.1 | iL-CV / kBURST · 4.11154 / 0.1 |
| screw | iEXC / M3-2 · 7.72981 / 0.05 | iTOUCH / M3-2 · 9.5 / 0.05 |
| span | sPICK / iTOUCH · 10.5338 / 0 | sPICK / iTOUCH · 14.2376 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 38.7539 / 12 | jack shoulders · 107.246 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXC / iTOUCH fails column. | 0 / 13.68 | iTOUCH / oSTRING fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iEXC / iTOUCH fails column. | 0 / 13.68 | iTOUCH / oSTRING fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBRIGHT / sPICK fails reach. | -2.2542 / 0.1 | iL-CV L-CV / kBURST fails legend. | -5.06227 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sBRIGHT / sPICK fails reach. | -0.9757 / 0.1 | iL-CV L-CV / kBURST fails legend. | -5.06227 / 0.05 |
