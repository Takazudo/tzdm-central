# Bowed Mode · A

**Proposal on physical hold.** Hand and bench tests have not run.

With both CV inputs parked at zero, choose a steady SPEED and ride PRESS into a repeating BODY tone. Keep pressure still. Move REV from FWD above to REV below, then back. Compare the change on SLIP with a fresh EXC tap.

Where Core changes speed magnitude, this switch reverses the summed velocity. A brief change of direction should be audible without a second pressure attack.

Watch PRESS, SPEED, LOSS. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

A direction change steps pressure or latches the nonlinear loop.

Estimated hot margin +7.402 mA against the proposed 96 mA screen. Actual hot loads still need qualification. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep for phrasing if the switch transient stays brief. Compare the two directions at matched speed and loss.

## Which front to try

Choose Compact at 8 HP. It saves 5 HP against Play and 4 HP against the 12 HP sketch. The lever sits in the dip below the pitch pair. Read the direction at its tip before returning to the common-height bow bank. Play spaces the lever between the knobs at equal height. Its longer approach from PRESS separates a deliberate reverse from a bow stroke.

**Try with both fronts fully patched**

Hold SPEED low and cycle PRESS with both CVs patched. Keep PRESS fixed to flip the lever between the pitch knobs. Reject an unreadable lower REV, a moved TUNE or a persistent latch.

### Compact · 8 HP

Fit the lower row (BODY, SLIP) first, then the upper (P-CV, S-CV, EXC). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves +0.325 mm in projection. Check clearance again with angled leads.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

Read P-CV, S-CV, EXC down the left. Fan cables outward from the bottom socket up. Take BODY, SLIP straight down from the foot, away from the input stack.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 11 roles in the [signal diagram](../../C10/P049-A.md). [Parts by instance](../../C10/P049-A.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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
| REV | two-state toggle | leverREV | FWD / REV |

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | sLOSS / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iEXC / support · 0.65 / 0.05 | iEXC / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 0.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iEXC / oSLIP · 18 / 13.68 | iEXC / iS-CV · 44 / 13.68 |
| drape | iS-CV / tREV · 5.3 / 0.1 | iP-CV / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREV FWD / tREV REV · 0.62675 / 0.05 | tREV FWD / tREV REV · 0.62675 / 0.05 |
| legend | tREV FWD / tREV · 0.10485 / 0.05 | tREV FWD / tREV · 0.10485 / 0.05 |
| motion | bTUNE / tREV · 6.49253 / 0.1 | bTUNE / tREV · 8.42 / 0.1 |
| pitch | sLOSS / sSPEED · 14.4 / 9.7 | sLOSS / sSPEED · 17.82 / 9.7 |
| plug | iEXC / iS-CV · 4.65 / 0.1 | iP-CV / sPRESS · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bTUNE / tREV · 0.392534 / 0.1 | bTUNE / tREV · 2.32 / 0.1 |
| screw | sLOSS / M3-1 · 7.25 / 0.05 | iEXC / M3-2 · 9.5 / 0.05 |
| span | sPRESS / tREV · 41.8853 / 0 | sPRESS / tREV · 41.2896 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 29.3 / 12 | jack shoulders · 101.781 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXC / iS-CV fails column. | 0 / 13.68 | iEXC / oBODY fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -1.995 / 0.1 | iEXC / oBODY fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bTUNE / neighbour fails adjacent. | -0.7989 / 0.05 | kFREQ / tREV fails reach. | -5.0261 / 0.1 |
