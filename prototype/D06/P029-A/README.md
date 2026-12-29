# Harmonic Lock · A

**Proposed front · physical hold · hand and bench tests NOT RUN**

Select 3X and catch 330 Hz from a 110 Hz input. Raise HOLD before a rest, mute AUDIO and compare the held TRACK with moving ERROR. Restore AUDIO before releasing the gate.

The store freezes tuning after the capture range control. A long glide would continue following the live filter.

Use a clean ±2 V sine. Mark CENTER and RANGE once. Flip X3 up for 2X or down for 3X. Watch ERROR while listening to MIX. GLIDE plus G-CV selects three response regions.

The red fader lamps follow handle travel. They go dark at the foot and exclude external modulation. Check visibility at low settings. Brightness remains open.

Loss of edges can drive ERROR positive and stall tracking. A zero crossing on ERROR alone cannot prove a lock.

**Curation.** Keep for rests only if drift and the reacquisition jump are acceptable. Startup reset takes precedence over HOLD.

## Compare both arrangements

Patch HOLD, AUDIO and G-CV. Flip X3 against a falling GLIDE before the rest. Release HOLD as BLEND rises, with RANGE still at its mark.

Prefer Compact at 8 HP. It saves 6 HP against Play and 2 HP against the 10 HP sketch. The division lever can be reached from the GLIDE end without crossing RANGE.

11 front controls and sockets · X3 up 2X, down 3X. Both drawings use the same names, states and roles.

[Diagram and interface](../../C06/P029-A.md) · [Parts](../../C06/P029-A-bom.md) · [Paths, polarity and simultaneous grips](study.json) · [Scale review](../review.md)

### Compact · 8 HP

Set CENTER at the top, then reach down and right for RANGE. Flip X3 from the left as the other hand lowers GLIDE. Monitor leads exit above the source row. The extra width carries HOLD at the right end of the low row. X3 and GLIDE span 47.61 mm at opposite stops, leaving 57.39 mm within the proposed 105 mm reach.

Trace top to bottom, left to right within a row (TRACK / ERROR / MIX → AUDIO / G-CV / HOLD). Let cords fall straight. Repeat with bent leads in reverse insertion order.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1](Compact-print.svg)

### Play · 14 HP

Find X3 beside the moving GLIDE hand, well below the separate capture knobs. Follow the patch column down to MIX. Find HOLD immediately above TRACK. X3 and GLIDE span 40.59 mm at opposite stops, leaving 64.41 mm within the proposed 105 mm reach.

Trace top to bottom, left to right within a row (AUDIO → G-CV → HOLD → TRACK → ERROR → MIX). Let cords fall straight. Repeat with bent leads in reverse insertion order.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1](Play-print.svg)

## Closest approaches

Actual / required in mm. Span reports room left within the 105 mm reach. Feature is the generator threshold. See [motion and tolerance assumptions](../../panel-tools/README.md#width-and-motion-assumptions).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iHOLD / neighbour · 0.2 / 0.05 | iAUDIO / neighbour · 1.5 / 0.05 |
| body | iHOLD / support · 0.35 / 0.05 | iAUDIO / support · 1.65 / 0.05 |
| column | iAUDIO / oERROR · 18 / 13.68 | iAUDIO / iG-CV · 18 / 13.68 |
| drape | oTRACK / sGLIDE · 11.3672 / 0.1 | iAUDIO / kCENTER · 9.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tX3 2X / tX3 X3 · 0.7174 / 0.05 | tX3 2X / tX3 X3 · 0.7174 / 0.05 |
| legend | tX3 2X / tX3 · 0.1725 / 0.05 | tX3 2X / tX3 · 0.1725 / 0.05 |
| motion | sGLIDE / tX3 · 6.14553 / 0.1 | sGLIDE / tX3 · 8.34208 / 0.1 |
| pitch | sBLEND / sGLIDE · 25.7 / 9.7 | sBLEND / sGLIDE · 27.8 / 9.7 |
| plug | oERROR / oMIX · 0.7 / 0.1 | iAUDIO / iG-CV · 8 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oERROR / oMIX · 0.7 / 0.1 | sGLIDE / tX3 · 3.09208 / 0.1 |
| screw | iAUDIO / M3-2 · 7.64363 / 0.05 | oMIX / M3-2 · 8.5 / 0.05 |
| span | tX3 / sGLIDE · 57.3944 / 0 | sBLEND / sGLIDE · 63.7315 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 34.9 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Start where the summed rear rectangles could first fit by area on the 109.8 mm support. Keep the grouping and vertical positions fixed, scaling only horizontal centres. These measurements reject these arrangements only.

| HP | Reason | Pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iAUDIO / iG-CV fails column. | iAUDIO / iG-CV · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iAUDIO / iG-CV fails column. | iAUDIO / iG-CV · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iAUDIO / iG-CV fails column. | iAUDIO / iG-CV · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oERROR / oMIX fails column. | oERROR / oMIX · 0 / 13.68 |
