# Accumulating Accent · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch ENV to filter cutoff and LIMIT to a gate display. Give TRIG six 20 ms taps at 2 Hz, clear, then repeat at 10 Hz. Set STEP once and ease LEAK down until the faster phrase sounds brighter.

Core gives you ENV and a LIMIT gate near CAP. B keeps both outputs and adds MARK and HIGH to isolate the upper part of the accent.

Red STEP and CAP lamps track settings. LEAK shows the fraction of the stored level sent to the bleed and can go dark at silence. Turning KNEE up widens the soft approach.

**Curation.** Try first for phrase dynamics if fast taps remain distinct and the ceiling holds.

## Compare at equal scale

Choose Compact at 7 HP. It saves 6 HP against Play and 5 HP against the earlier 12 HP sketch. One vertical reach links CAP to KNEE while STEP stays at the opposite edge. Play gives the ceiling hand more side room.

**Try both.** While taps repeat, lower CAP and roll KNEE wider. Reject any movement of STEP or a double count on one held input. Hold CLEAR at least 5 ms and release with TRIG low. Listen for a clean return.

[Signal path and 8 controls](../../C11/P052-Core.md) · [Parts](../../C11/P052-Core-bom.md) · [Scale and inspection](../review.md)

### Compact · 7 HP

Move from STEP across LEAK to CAP. Reach straight down the right edge for KNEE. CLEAR is the right input. Let TRIG / CLEAR drop between or outside the red nuts. Keep all leads below the dials.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Patched](Compact-plugged.svg) · [1:1 print](Compact-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | iTRIG / neighbour · 0.3 / 0.05 |
| body | iTRIG / support · 0.45 / 0.05 |
| column | iCLEAR / oENV · 18 / 13.68 |
| drape | iCLEAR / kKNEE · 11.2501 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sSTEP STEP / sLEAK LEAK · 4.7668 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 |
| motion | sLEAK / sSTEP · 4.5 / 0.1 |
| pitch | sLEAK / sSTEP · 11.2 / 9.7 |
| plug | iCLEAR / iTRIG · 6.373 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sLEAK / sSTEP · 0.2 / 0.1 |
| screw | sCAP / M3-1 · 7.25 / 0.05 |
| span | sCAP / kKNEE · 54.591 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 30.4499 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 13 HP

The wider break and lower CAP slot separate the ceiling from the STEP and LEAK pair. Pinch KNEE below CAP. CLEAR is the second left socket. Hang TRIG and CLEAR down the left. Take the foot row straight down.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Patched](Play-plugged.svg) · [1:1 print](Play-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | kKNEE / neighbour · 0.64 / 0.05 |
| body | iCLEAR / sSTEP · 1.5 / 0.1 |
| column | iCLEAR / iTRIG · 24 / 13.68 |
| drape | iCLEAR / sSTEP · 3.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sSTEP STEP / sLEAK LEAK · 7.5668 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 |
| motion | sLEAK / sSTEP · 7.3 / 0.1 |
| pitch | sLEAK / sSTEP · 14 / 9.7 |
| plug | iCLEAR / sSTEP · 2.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | iCLEAR / sSTEP · 0.5 / 0.1 |
| screw | sCAP / M3-1 · 12.25 / 0.05 |
| span | sCAP / kKNEE · 52.6639 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 97.49 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The body area bound starts at 4 HP. These are failed groupings, without scaling the hardware. [Coordinates and wiring witnesses](study.json).

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iCLEAR / iTRIG fails column. | iCLEAR / iTRIG · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLEAK / sSTEP fails reach. | sLEAK / sSTEP · -3.0364 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLEAK / sSTEP fails reach. | sLEAK / sSTEP · -1.4437 / 0.1 |
