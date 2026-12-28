# Held-time Release · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Drive a VCA from ENV and monitor AGE. Set a fast RISE, a short BASE and a generous LIMIT. Alternate GATE lengths of 50 ms, 500 ms and 5 s with gaps long enough to hear the entire tail. Raise EXTRA.

Core reads the note you just released. B can borrow an earlier duration instead.

RISE and BASE lamps indicate their settings. EXTRA shows its scaled age contribution in red and can be dark at full travel. AGE still reports the current note during the tail.

**Curation.** Shortlist for expressive keys after checking retention through the longest release.

## Compare at equal scale

Choose Compact at 7 HP. It saves 6 HP against Play and 3 HP against the earlier 10 HP sketch. BASE and EXTRA fall within a short sideways move. Play leaves a larger break after attack to protect BASE on a quick return.

**Try both.** Keep a finger on LIMIT and sweep EXTRA without moving BASE. Compare tails from matching peaks. Reject a shifted zero-age baseline or continued growth beyond the ceiling. A short nonzero gate can still contribute a little.

[Signal path and 8 controls](../../C11/P053-Core.md) · [Parts](../../C11/P053-Core-bom.md) · [Scale and inspection](../review.md)

### Compact · 7 HP

Start at RISE and move right to BASE and EXTRA. LIMIT sits just below the extra time. The blank space below RISE protects the attack. Let GATE / RESET drop between or outside the red nuts. Keep all leads below the dials.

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
| label | sEXTRA EXTRA / sBASE BASE · 3.7604 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 |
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

RISE is lowered on the left. A wide break leads to the paired release settings. Touch LIMIT below EXTRA. RESET sits below GATE away from LIMIT. Hang GATE and RESET down the left. Take the foot row straight down.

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
| label | sEXTRA EXTRA / sBASE BASE · 7.4604 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 |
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
