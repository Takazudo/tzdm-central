# Harmonic Lock · Core

**Proposed front · physical hold · hand and bench tests NOT RUN**

Feed 110 Hz into AUDIO. Raise RANGE and listen to TRACK at 220 Hz in 2X, then 330 Hz in 3X. Raise BLEND towards wet and extend GLIDE. Step to 165 Hz and listen for the approach to 495 Hz through MIX.

The chase follows a played reference. Unlike hard sync, the route to a new harmonic is itself audible.

Use a clean ±2 V sine. Mark CENTER and RANGE once. Flip X3 up for 2X or down for 3X. Watch ERROR while listening to MIX. GLIDE plus G-CV selects three response regions.

The red fader lamps follow handle travel. They go dark at the foot and exclude external modulation. Check visibility at low settings. Brightness remains open.

Loss of edges can drive ERROR positive and stall tracking. A zero crossing on ERROR alone cannot prove a lock.

**Curation.** Keep for monophonic lines. Time capture, overshoot and loss of lock against the expected 220 and 330 Hz plateaux.

## Compare both arrangements

Connect AUDIO and G-CV. Lower GLIDE as you flip X3, then raise BLEND while holding GLIDE. Reject a moved RANGE mark or an unreadable throw.

Prefer Compact at 10 HP. It saves 4 HP against Play and 4 HP against the 14 HP sketch. The division lever can be reached from the GLIDE end without crossing RANGE.

10 front controls and sockets · X3 up 2X, down 3X. Both drawings use the same names, states and roles.

[Diagram and interface](../../C06/P029-Core.md) · [Parts](../../C06/P029-Core-bom.md) · [Paths, polarity and simultaneous grips](study.json) · [Scale review](../review.md)

### Compact · 10 HP

Read the division switch at the left of CENTER and RANGE. GLIDE starts directly below the switch. Monitor leads exit above the source row. Use the outside left finger for X3.

Trace top to bottom, left to right within a row (TRACK / ERROR / MIX → AUDIO / G-CV). Let cords fall straight. Repeat with bent leads in reverse insertion order.

50.5 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1](Compact-print.svg)

### Play · 14 HP

Find X3 beside the moving GLIDE hand, well below the separate capture knobs. Follow the patch column down to MIX. Approach the lever sideways below CENTER.

Trace top to bottom, left to right within a row (AUDIO → G-CV → TRACK → ERROR → MIX). Let cords fall straight. Repeat with bent leads in reverse insertion order.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1](Play-print.svg)

## Closest approaches

Actual / required in mm. Span reports room left within the 105 mm reach. Feature is the generator threshold. See [motion and tolerance assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kRANGE / neighbour · 0.5 / 0.05 | iAUDIO / neighbour · 1.5 / 0.05 |
| body | oMIX / support · 0.65 / 0.05 | iAUDIO / support · 1.65 / 0.05 |
| column | — | iAUDIO / iG-CV · 22.5 / 13.68 |
| drape | oMIX / sBLEND · 11.4159 / 0.1 | iAUDIO / kCENTER · 9.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tX3 2X / tX3 X3 · 0.7174 / 0.05 | tX3 2X / tX3 X3 · 0.7174 / 0.05 |
| legend | tX3 2X / tX3 · 0.1725 / 0.05 | tX3 2X / tX3 · 0.1725 / 0.05 |
| motion | kCENTER / kRANGE · 8 / 0.1 | sGLIDE / tX3 · 8.34208 / 0.1 |
| pitch | sBLEND / sGLIDE · 34.5 / 9.7 | sBLEND / sGLIDE · 27.8 / 9.7 |
| plug | iAUDIO / iG-CV · 9.75 / 0.1 | iAUDIO / kCENTER · 9.59733 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCENTER / kRANGE · 2 / 0.1 | sGLIDE / tX3 · 3.09208 / 0.1 |
| screw | kRANGE / M3-1 · 6 / 0.05 | oMIX / M3-2 · 8.5 / 0.05 |
| span | tX3 / sGLIDE · 49.4937 / 0 | sBLEND / sGLIDE · 63.7315 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 39.5 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Start where the summed rear rectangles could first fit by area on the 109.8 mm support. Keep the grouping and vertical positions fixed, scaling only horizontal centres. These measurements reject these arrangements only.

| HP | Reason | Pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iAUDIO / iG-CV fails column. | iAUDIO / iG-CV · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kCENTER / kRANGE fails reach. | kCENTER / kRANGE · -8.099 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kCENTER / kRANGE fails reach. | kCENTER / kRANGE · -6.1188 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kCENTER / kRANGE fails reach. | kCENTER / kRANGE · -4.0753 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kCENTER / kRANGE fails reach. | kCENTER / kRANGE · -2.0396 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kRANGE / neighbour fails adjacent. | kRANGE / neighbour · -0.4745 / 0.05 |
