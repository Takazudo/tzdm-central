# Dwell Oscillator · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch WAVE to a tremolo VCA and FLAT to a scope. Mark UP, DOWN and FLOOR. Set SPEED to minimum, centre AMT and leave PACE unpatched. Sweep TOP from bottom to top. The model predicts about 0.916 s more at full brightness. Compare both FLAT widths and the climb and fall times. This is a prediction only.

Core can move both rests from PACE with one signed depth. B gives them separate sources.

All four lamps show manual positions in red. Watch FLAT to see either rest. SPEED shortens both rests clockwise. AMT at the click removes their CV movement.

**Curation.** Shortlist the common pulse if long holds stay level and only the high rest and total period grow with TOP.

## Compare at equal scale

Choose Compact at 9 HP. It saves 8 HP against Play and 7 HP against the earlier 16 HP sketch. The short span between the two lower caps makes it easy to hold one rest while changing the other. Play makes the division between the two halves easier to see.

**Try both.** Raise TOP and FLOOR together with both outputs patched. Reject a moved ramp or a change in ramp time. FLAT should cover both rests. Try a small PACE input and return AMT to the click.

[Signal path and 10 controls](../../C11/P055-Core.md) · [Parts](../../C11/P055-Core-bom.md) · [Scale and inspection](../review.md)

### Compact · 9 HP

Two short steps lead down from UP to TOP and from DOWN to FLOOR. Read the lower names together for stillness. PACE feeds the right input. Let RESET / PACE drop between or outside the red nuts. Keep all leads below the dials.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Patched](Compact-plugged.svg) · [1:1 print](Compact-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | sUP / neighbour · 0.15 / 0.05 |
| body | iRESET / support · 0.45 / 0.05 |
| centre | bAMT / label mask · 1.40277 / 0.05 |
| drape | bAMT / iPACE · 11.4662 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | bAMT + / bAMT AMT · 1.7988 / 0.05 |
| legend | oWAVE WAVE / oWAVE · 0.6044 / 0.05 |
| motion | sDOWN / sFLOOR · 4.45 / 0.1 |
| pitch | sDOWN / sFLOOR · 11.15 / 9.7 |
| plug | iPACE / oFLAT · 11.3994 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sDOWN / sFLOOR · 0.15 / 0.1 |
| screw | sDOWN / M3-1 · 8.79077 / 0.05 |
| span | sTOP / sFLOOR · 66.89 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 39.1085 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 17 HP

A deeper step and a gap between the pairs mark each restart. Reach down from TOP to SPEED and from FLOOR to AMT. Trace PACE below RESET before crossing to AMT. Hang RESET and PACE down the left. Take the foot row straight down.

85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Patched](Play-plugged.svg) · [1:1 print](Play-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | sFLOOR / neighbour · 1.46 / 0.05 |
| body | iRESET / support · 1.65 / 0.05 |
| centre | bAMT / label mask · 3.9 / 0.05 |
| column | iPACE / iRESET · 24 / 13.68 |
| drape | iPACE / sUP · 4.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | bAMT + / bAMT AMT · 1.7988 / 0.05 |
| legend | oWAVE WAVE / oWAVE · 0.6044 / 0.05 |
| motion | sDOWN / sFLOOR · 9.3 / 0.1 |
| pitch | sDOWN / sFLOOR · 16 / 9.7 |
| plug | iPACE / sUP · 3.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | iPACE / sUP · 1.5 / 0.1 |
| screw | sDOWN / M3-1 · 12.0983 / 0.05 |
| span | sTOP / sFLOOR · 57.8168 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 109.524 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The body area bound starts at 5 HP. These are failed groupings, without scaling the hardware. [Coordinates and wiring witnesses](study.json).

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bAMT / kSPEED fails reach. | bAMT / kSPEED · -6.4157 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bAMT / kSPEED fails reach. | bAMT / kSPEED · -4.0988 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDOWN / sFLOOR fails reach. | sDOWN / sFLOOR · -2.3497 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sTOP / sUP fails reach. | sTOP / sUP · -1.0851 / 0.1 |
