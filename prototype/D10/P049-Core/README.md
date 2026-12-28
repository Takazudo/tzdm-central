# Bowed Mode · Core

**Proposal on physical hold.** Hand and bench tests have not run.

Set FREQ, centre TUNE and use moderate LOSS. Cable P-CV and S-CV at zero. Keep SPEED barely raised, give EXC a short nudge and bring PRESS up slowly. Compare BODY with SLIP. Back off PRESS and listen for the body to settle.

This is the clean onset test for B. SLIP monitors inverted relative velocity, so a speed command can stay visible after the ringing displacement fades.

Watch PRESS, SPEED, LOSS. Each red lamp follows local travel and goes dark at the bottom. External modulation can change the sound without changing that light.

**Risk to test**

The friction slope never overcomes loss, or the body sticks against a limit.

Estimated hot margin +16.582 mA against the proposed 96 mA screen. Actual hot loads still need qualification. Assembly, supply, heat and physical fit remain open.

**Curation**  Keep for mapping onset. Allow at least 100 cycles after each speed change and look for a bounded repeating region before considering texture.

## Which front to try

Choose Compact at 7 HP. It saves 6 HP against Play and 5 HP against the 12 HP sketch. The slightly lower TUNE knob leaves a diagonal route back to SPEED. P-CV and S-CV follow the order of the bow pair. Play sets LOSS apart below the live pair and moves both modulation leads left. Approach SPEED from the bottom with the tuning hand clear.

**Try with both fronts fully patched**

Hold SPEED near its lower stop with one finger while sweeping PRESS with another. Release, turn TUNE and repeat with both CV plugs in. Reject a blocked low-speed stroke or a latched tone.

### Compact · 7 HP

Fit the lower row (BODY, SLIP) first, then the upper (P-CV, S-CV, EXC). Drop the leads below the strokes. A straight Ø4 cord beside the nearest lower Ø10 plug leaves -1.010 mm in projection. Bring the cord forward over the boot and check the bend with real leads.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

Read P-CV, S-CV, EXC down the left. Fan cables outward from the bottom socket up. Take BODY, SLIP straight down from the foot, away from the input stack.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Trace the controls

Both drawings preserve all 10 roles in the [signal diagram](../../C10/P049-Core.md). [Parts by instance](../../C10/P049-Core.csv) · [Paths, track ends and paired reaches](study.json) · [Drawing review](../review.md)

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

## Limiting measurements

Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).

| Check | Compact | Play |
|---|---|---|
| adjacent | bTUNE / neighbour · 0.25 / 0.05 | bTUNE / neighbour · 1 / 0.05 |
| body | iEXC / support · 0.75 / 0.05 | iEXC / support · 1.65 / 0.05 |
| centre | bTUNE / label mask · 8.9 / 0.05 | bTUNE / label mask · 3.9 / 0.05 |
| column | iEXC / oSLIP · 18 / 13.68 | iEXC / iS-CV · 44 / 13.68 |
| drape | bTUNE / iEXC · 9.33033 / 0.1 | iP-CV / kFREQ · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | sPRESS PRESS / iS-CV S-CV · 1.148 / 0.05 |
| legend | iP-CV P-CV / iP-CV · 0.6044 / 0.05 | iP-CV P-CV / iP-CV · 0.6044 / 0.05 |
| motion | sLOSS / sSPEED · 4.98 / 0.1 | bTUNE / sLOSS · 9.63848 / 0.1 |
| pitch | sLOSS / sSPEED · 11.68 / 9.7 | sLOSS / sSPEED · 17.82 / 9.7 |
| plug | iEXC / iS-CV · 1.98 / 0.1 | iP-CV / sPRESS · 8.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bTUNE / kFREQ · 0.481223 / 0.1 | bTUNE / sLOSS · 4.48848 / 0.1 |
| screw | sLOSS / M3-1 · 6.25 / 0.05 | iEXC / M3-2 · 9.5 / 0.05 |
| span | sSPEED / bTUNE · 50.1142 / 0 | sSPEED / bTUNE · 44.8943 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 25.4346 / 12 | jack shoulders · 101.781 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 5 HP on a 109.8 mm support inset 0.1 mm each side. From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. A failure excludes only that trial.

| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |
|---|---|---|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXC / iS-CV fails column. | 0 / 13.68 | iEXC / oBODY fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTUNE / kFREQ fails reach. | -1.68846 / 0.1 | iEXC / oBODY fails column. | 0 / 13.68 |
