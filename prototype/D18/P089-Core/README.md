# Spectral Balance · Core

**Proposed. Physical hold. Hand and bench tests NOT RUN.**

Send a slowly brightening drone to IN. Patch HIGH and LOW to separate modulation depths and WIN to an accent gate. Set SMOOTH high and raise SENSE. Centre TILT, sweep SPLIT through the drone, then bias the accent toward the treble.

Compared with B, both measured levels always follow the sound. Lower the input and check where the veto suppresses the accent.

The two caps glow with manual position. SMOOTH selects three speeds with hysteresis. Raising SENSE lowers the silence threshold. TILT changes the vote while HIGH and LOW keep their original levels. Verify electrical balance at the click.

**Curation.** Start here for a level comparison. Hysteresis and click offset can move the apparent crossover.

## Compare the fronts

Compact at 8 HP saves 4 HP against the 12 HP sketch and saves 5 HP against Play. Set the crossover and vote together along the top. Move down either column to change averaging or sensitivity.

**Try both.** Fit HIGH, LOW and WIN. Park a finger on SPLIT and return TILT to its centre mark from both directions. Reject an obscured tick, a shifted split or a gate that stays high after silence settles.

### Compact · 8 HP · 40.3 × 128.5 mm

architecture/dimensions.mdx · project panel table

Read left to right below the moving bank. IN → HIGH → LOW → WIN. Let leads hang down so no return climbs over a cap.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP · 65.64 × 128.5 mm

Reach across the two high knobs above the deeper response bank. Read the tick from above with the level leads dropping left.

Read down the left edge from IN → HIGH → LOW → WIN. Fit the lowest plug first. Bring upper cords forward of the plugs, then down the left seam.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Diagram and 8 front roles](../../C18/P089-Core.md) · [186 proposed parts](../../C18/P089-Core.csv) · [Contour paths and grip pairs](study.json) · [Review](../review.md)

Each socket and moving control keeps its circuit legend. Both drawings use the same signal paths. The vertical cord model leaves all names exposed. Check diagonal leads on a mock-up.

## Clearance ledger

Actual / required in mm. The span entry is unused reach within 105 mm. Feature reports the tested print threshold. See the [screen definitions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.45 / 0.05 | bTILT / neighbour · 1.64 / 0.05 |
| body | iIN / oHIGH · 0.3 / 0.1 | iIN / support · 2.15 / 0.05 |
| centre | bTILT / label mask · 11.2996 / 0.05 | bTILT / label mask · 11.2996 / 0.05 |
| column | — | oHIGH / oLOW · 28.66 / 13.68 |
| drape | iIN / sSMOOTH · 19.6342 / 0.1 | iIN / kSPLIT · 14 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bTILT + / bTILT TILT · 1.9392 / 0.05 | bTILT + / bTILT TILT · 1.9392 / 0.05 |
| legend | oLOW LOW / oLOW · 0.6116 / 0.05 | kSPLIT SPLIT / kSPLIT · 1.0216 / 0.05 |
| motion | bTILT / kSPLIT · 8 / 0.1 | bTILT / kSPLIT · 11 / 0.1 |
| pitch | sSENSE / sSMOOTH · 20 / 9.7 | sSENSE / sSMOOTH · 23 / 9.7 |
| plug | iIN / oHIGH · 0.584895 / 0.1 | iIN / kSPLIT · 14.318 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / oHIGH · 0.584895 / 0.1 | bTILT / kSPLIT · 5 / 0.1 |
| screw | bTILT / M3-1 · 6.0105 / 0.05 | bTILT / M3-1 · 9.0217 / 0.05 |
| span | kSPLIT / bTILT · 85 / 0 | kSPLIT / bTILT · 82 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 29.6709 / 12 | jack shoulders · 86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangle area first fits at 4 HP on a 109.8 mm support inset 0.1 mm per side. The 4 low jacks alone need at least 38.9 mm across with this shallow stagger. Even putting the outer plugs at the seam allowance exceeds 35.16 mm at 7 HP. Each trial contracts only x centres. Other bank shapes remain possible.

| HP | First limiting measurement by deficit | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iIN / oHIGH fails column. | 4 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iIN / oHIGH fails column. | 4 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN / oHIGH fails column. | 4 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iIN / oHIGH fails column. | 4 / 13.68 |
