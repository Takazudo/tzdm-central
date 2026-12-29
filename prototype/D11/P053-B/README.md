# Held-time Release · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Drive a VCA with ENV and display AGE. Hold RESET for at least 20 ms and release it with GATE low. Select LAST and play a long key followed by a short one. The first tail starts with zero previous age and the second should linger.

B lets the previous note phrase the new one. Switch to NOW for Core behavior while AGE continues to show the present key.

RISE and BASE lamps indicate their settings. EXTRA shows its scaled age contribution in red and can be dark at full travel. AGE still reports the current note during the tail.

**Curation.** Reserve for call and response until copy before clear survives repeated resets.

## Compare at equal scale

Choose Compact at 7 HP. It saves 6 HP against Play and 3 HP against the earlier 10 HP sketch. BASE and EXTRA fall within a short sideways move. Play leaves a larger break after attack to protect BASE on a quick return.

**Try both.** Allow at least 20 ms low and 40 ms high. Alternate keys, sweep EXTRA with BASE marked and touch LIMIT. Reject a bumped mode or loss of the old duration during capture. Compare equal previous keys for the baseline.

[Signal path and 9 controls](../../C11/P053-B.md) · [Parts](../../C11/P053-B-bom.md) · [Scale and inspection](../review.md)

### Compact · 7 HP

Start at RISE and move right to BASE and EXTRA. LIMIT sits just below the extra time. Find LAST below RISE, away from EXTRA. Let GATE / RESET drop between or outside the red nuts. Keep all leads below the dials.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Patched](Compact-plugged.svg) · [1:1 print](Compact-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | iGATE / neighbour · 0.3 / 0.05 |
| body | iGATE / support · 0.45 / 0.05 |
| column | iGATE / oENV · 18 / 13.68 |
| drape | iRESET / kLIMIT · 11.2501 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tLAST NOW / tLAST LAST · 0.67075 / 0.05 |
| legend | tLAST NOW / tLAST · 0.10485 / 0.05 |
| motion | sBASE / sEXTRA · 4.6 / 0.1 |
| pitch | sBASE / sEXTRA · 11.3 / 9.7 |
| plug | iGATE / iRESET · 6.373 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sBASE / sEXTRA · 0.3 / 0.1 |
| screw | sEXTRA / M3-1 · 7.25 / 0.05 |
| span | sEXTRA / kLIMIT · 54.583 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 30.4499 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 13 HP

RISE is lowered on the left. A wide break leads to the paired release settings. Touch LIMIT below EXTRA. Read NOW over LAST before reaching right to LIMIT. Hang GATE and RESET down the left. Take the foot row straight down.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Patched](Play-plugged.svg) · [1:1 print](Play-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | kLIMIT / neighbour · 0.64 / 0.05 |
| body | iRESET / sRISE · 1.5 / 0.1 |
| column | iGATE / iRESET · 24 / 13.68 |
| drape | iRESET / sRISE · 3.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tLAST NOW / tLAST LAST · 0.67075 / 0.05 |
| legend | tLAST NOW / tLAST · 0.10485 / 0.05 |
| motion | sBASE / sEXTRA · 8.3 / 0.1 |
| pitch | sBASE / sEXTRA · 15 / 9.7 |
| plug | iRESET / sRISE · 2.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | iRESET / sRISE · 0.5 / 0.1 |
| screw | sEXTRA / M3-1 · 7.25 / 0.05 |
| span | sEXTRA / kLIMIT · 47.6715 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 97.49 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The body area bound starts at 4 HP. These are failed groupings, without scaling the hardware. [Coordinates and wiring witnesses](study.json).

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iGATE / iRESET fails column. | iGATE / iRESET · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sBASE / sEXTRA fails reach. | sBASE / sEXTRA · -2.9653 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sBASE / sEXTRA fails reach. | sBASE / sEXTRA · -1.3583 / 0.1 |
