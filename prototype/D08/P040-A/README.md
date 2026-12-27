# Unequal Clipping · P040-A

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P040-A.md) · [Parts](../../C08/P040-A-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Patch CLIP and CUT. Send a 3 V peak sine. Put BOTTOM at its deepest limit and TOP halfway, then raise DRIVE while leaving KNEE hard and OFFSET centred. Engage LINK. Lower BOTTOM to remove makeup without moving either threshold.

Begin in SPLIT with hard KNEE, centred OFFSET and a high BOTTOM. Raise DRIVE against a halfway TOP. Switch to LINK and lower BOTTOM.

Both onsets should now follow TOP. BOTTOM changes CLIP makeup alone. Monitor CUT for an unchanged residual as makeup falls.

**Watch the lamps.** TOP, BOTTOM and DRIVE show position. D-CV and the actual clip point are invisible. In LINK the BOTTOM light follows the makeup setting.

**Try to disprove it.** Patch CLIP and CUT. Fail if DRIVE knocks BOTTOM, a linked BOTTOM changes the floor or bounce restores SPLIT. Check the level jump before comparing by ear.

**Curation.** Hold for current and switching. Retain for matching the loudness of symmetric clipping without a separate gain hand on Core.

**Power hold.** Exceeds the 96 mA hot screen. See the [rail budget](../../C08/README.md).

## Choose a panel

Compact at 8 HP saves 4 HP against the 12 HP sketch. The separation before DRIVE is larger than between the limits. KNEE below it allows a forward stroke followed by a turn.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 8 HP · 40.3 mm

Two adjacent stops beside a slightly lower gain lane. Read SPLIT and LINK between the two incoming leads. Decide the meaning of BOTTOM before touching the stops.

Try together — TOP + BOTTOM, BOTTOM + DRIVE, DRIVE + KNEE.

Drop IN left of CLIP. Drop D-CV right of CUT. Read the straight leads from left to right — IN, CLIP, CUT, D-CV.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 10 HP · 50.5 mm

Upper stops and a lower right drive stroke under KNEE. LINK is below TOP, to the left of OFFSET. Keep the right hand on DRIVE and change modes with the left.

Try together — TOP + BOTTOM, BOTTOM + DRIVE, DRIVE + KNEE.

Drop IN left of CLIP. Drop D-CV between CLIP and CUT. Read the straight leads from left to right — IN, CLIP, D-CV, CUT.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sTOP / neighbour · 0.5 / 0.05 | kKNEE / neighbour · 0.539 / 0.05 |
| body | sTOP / support · 1.15 / 0.05 | sBOTTOM / support · 1.9 / 0.05 |
| centre | bOFFSET / label mask · 7.90585 / 0.05 | bOFFSET / label mask · 4.9 / 0.05 |
| column | iD-CV / oCUT · 19 / 13.68 | iD-CV / oCLIP · 18 / 13.68 |
| drape | iD-CV / tLINK · 6.5 / 0.1 | iIN / tLINK · 9.3 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bOFFSET + / bOFFSET OFFSET · 0.6676 / 0.05 | bOFFSET + / bOFFSET OFFSET · 0.6676 / 0.05 |
| legend | tLINK SPLIT / tLINK · 0.1362 / 0.05 | tLINK SPLIT / tLINK · 0.1362 / 0.05 |
| motion | sBOTTOM / sTOP · 5.3 / 0.1 | sBOTTOM / sTOP · 7.864 / 0.1 |
| pitch | sBOTTOM / sTOP · 12 / 9.7 | sBOTTOM / sTOP · 14.564 / 9.7 |
| plug | oCLIP / oCUT · 2 / 0.1 | iD-CV / iIN · 5.474 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBOTTOM / sTOP · 1 / 0.1 | bOFFSET / tLINK · 1.974 / 0.1 |
| screw | oCLIP / M3-2 · 8.08941 / 0.05 | kKNEE / M3-1 · 6 / 0.05 |
| span | sDRIVE / kKNEE · 55.6587 / 0 | sBOTTOM / sDRIVE · 40.5979 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 26.8701 / 12 | jack shoulders · 33.4694 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 5 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 5 | 25.0 | column | oCLIP / oCUT · 0 / 13.68 |
| Compact | 6 | 30.0 | column | oCLIP / oCUT · 0 / 13.68 |
| Compact | 7 | 35.16 | reach | bOFFSET / kKNEE · -0.5509 / 0.1 |
| Play | 5 | 25.0 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 6 | 30.0 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 7 | 35.16 | reach | bOFFSET / tLINK · -2.7264 / 0.1 |
| Play | 8 | 40.3 | adjacent | kKNEE / neighbour · -1.3877 / 0.05 |
| Play | 9 | 45.32 | adjacent | kKNEE / neighbour · -0.4395 / 0.05 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| sTOP | TOP | Raise ceiling, linked symmetric magnitude | 6, 34 | 8.192, 34 | sTOP.panel |
| sBOTTOM | BOTTOM | Move the floor farther below zero, linked makeup | 18, 34 | 22.756, 34 | sBOTTOM.panel |
| sDRIVE | DRIVE | Raise gain before offset | 33, 38 | 41.871, 65 | sDRIVE.panel |
| kKNEE | KNEE | Turn toward diode rounding before the stops | 30, 72 | 40.961, 21 | kKNEE |
| bOFFSET | OFFSET | Move the waveform against fixed stops | 10, 72 | 22.756, 69 | bOFFSET.panel |
| iIN | IN | Source for asymmetric saturation | 7, 91 | 7.282, 90 | iIN.panel |
| iD-CV | D-CV | Positive raises gain | 33, 91 | 22.756, 90 | iD-CV.panel |
| oCLIP | CLIP | hard after linked makeup · driver takes postOut | 14, 110 | 14.564, 108 | oCLIP.panel |
| oCUT | CUT | Driven minus hard, includes soft rounding · driver takes CUT | 26, 110 | 35.499, 108 | oCUT.panel |
| tLINK | LINK · SPLIT → LINK | Split uses each limit. Link mirrors TOP and maps BOTTOM to makeup. | 20, 90 | 7.282, 71 | tLINK |
