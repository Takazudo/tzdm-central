# Unequal Clipping · P040-B

**Physical hold · hardware and hand tests NOT RUN.**

[Compare the family](../README.md) · [Circuit and signal diagram](../../C08/P040-B.md) · [Parts](../../C08/P040-B-bom.md) · [Paths and track ends](study.json) · [Drawing review](../review.md)

## Try this phrase

Patch CLIP and CUT. Send a 3 V peak sine. Put BOTTOM at its deepest limit and TOP halfway, then raise DRIVE while leaving KNEE hard and OFFSET centred. Patch a treated CUT into RETURN and fade it back with ADD. Try a straight cable as the first treatment.

Set hard KNEE and zero OFFSET. Park BOTTOM high, TOP halfway and ADD down. Raise DRIVE. Start with a direct CUT to RETURN cable at reduced level, then try a filtered return.

Keep RETURN within ±3 V. Raising ADD should bring a straight return toward the driven waveform on CLIP. A filtered return restores only the treated peaks. CUT should stay independent.

**Watch the lamps.** TOP, BOTTOM and DRIVE show position. D-CV and the actual clip point are invisible. ADD responds to positive return excursions and DC. An empty RETURN should leave it dark.

**Try to disprove it.** Monitor both outputs into high impedance. Fail if the RETURN loop catches ADD during DRIVE, BOTTOM shifts or the return feeds CUT and builds gain.

**Curation.** Hold for current and feedback checks. Keep for replacing the missing crest in place, a path absent on Core.

**Power hold.** Exceeds the 96 mA hot screen. See the [rail budget](../../C08/README.md).

## Choose a panel

Compact at 10 HP saves 6 HP against the 16 HP sketch. The separation before DRIVE is larger than between the limits. KNEE below it allows a forward stroke followed by a turn.

Both drawings use the same signal paths and front parts. At 4 px/mm in the comparison, each face is 514 px tall. Print at 100% and measure the 50 mm line before testing.

| Compact | Play |
| --- | --- |
| ![Compact](Compact-visual_evidence.svg) | ![Play](Play-visual_evidence.svg) |

### Compact · 10 HP · 50.5 mm

Two adjacent stops beside a slightly lower gain lane. ADD ends the bank over RETURN. In a separate untested loop trial, dress the return below KNEE and clear both right-hand strokes.

Try together — ADD + DRIVE, TOP + BOTTOM, BOTTOM + DRIVE, DRIVE + KNEE.

Drop IN left of CLIP. Drop D-CV right of CUT. Drop RETURN right of D-CV. Read the straight leads from left to right — IN, CLIP, CUT, D-CV, RETURN.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

### Play · 11 HP · 55.48 mm

Upper stops and a lower right drive stroke under KNEE. DRIVE and ADD sit lower than the stops in parallel. Follow the outer lane down to RETURN before comparing dry and treated peaks.

Try together — ADD + DRIVE, TOP + BOTTOM, BOTTOM + DRIVE, DRIVE + KNEE.

Drop IN left of CLIP. Drop D-CV between CLIP and CUT. Read the straight leads from left to right — IN, CLIP, D-CV, CUT, RETURN.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

No generator errors or legend intersections with straight Ø4 leads. Curved routes are untested. Check cable bends, switch travel where fitted and both neighbours in a mock-up.

## Compare clearances

Each cell gives the limiting pair and actual / required mm. Span is unused reach. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sADD / neighbour · 0.5 / 0.05 | sADD / neighbour · 0.612 / 0.05 |
| body | sADD / support · 1.15 / 0.05 | iRETURN / support · 1.262 / 0.05 |
| centre | bOFFSET / label mask · 7.90585 / 0.05 | bOFFSET / label mask · 4.9 / 0.05 |
| column | iD-CV / oCUT · 19 / 13.68 | iD-CV / oCLIP · 18 / 13.68 |
| drape | bOFFSET / iIN · 8.23538 / 0.1 | bOFFSET / iD-CV · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bOFFSET + / bOFFSET OFFSET · 0.6676 / 0.05 | bOFFSET + / bOFFSET OFFSET · 0.6676 / 0.05 |
| legend | iD-CV D-CV / iD-CV · 0.6044 / 0.05 | iD-CV D-CV / iD-CV · 0.6044 / 0.05 |
| motion | sADD / sDRIVE · 4.8 / 0.1 | sBOTTOM / sTOP · 5.837 / 0.1 |
| pitch | sADD / sDRIVE · 11.5 / 9.7 | sBOTTOM / sTOP · 12.537 / 9.7 |
| plug | iD-CV / iRETURN · 1.04536 / 0.1 | iD-CV / iIN · 3.321 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sADD / sDRIVE · 0.5 / 0.1 | kKNEE / sBOTTOM · 1.173 / 0.1 |
| screw | sADD / M3-1 · 7.25 / 0.05 | kKNEE / M3-1 · 8.85481 / 0.05 |
| span | sDRIVE / kKNEE · 55.6587 / 0 | sBOTTOM / sDRIVE · 41.3364 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 37.0135 / 12 | jack shoulders · 46.7068 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone rules out widths below 5 HP with 109.8 mm support height and 0.1 mm side insets. For each bank, reduce x in proportion to width, keeping y, orientation, grip, bodies and print size fixed. Only that arrangement fails. Other groupings remain possible. All dimensions in mm. [Width sources and provisional sizes](../../panel-tools/README.md#width-and-motion-assumptions).

| Bank | HP | Width | Failed screen | Limiting pair · actual / required |
| --- | --- | --- | --- | --- |
| Compact | 5 | 25.0 | column | oCLIP / oCUT · 0 / 13.68 |
| Compact | 6 | 30.0 | column | oCLIP / oCUT · 0 / 13.68 |
| Compact | 7 | 35.16 | column | oCLIP / oCUT · 0 / 13.68 |
| Compact | 8 | 40.3 | column | iD-CV / iRETURN · 1 / 13.68 |
| Compact | 9 | 45.32 | reach | sADD / sDRIVE · -0.6796 / 0.1 |
| Play | 5 | 25.0 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 6 | 30.0 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 7 | 35.16 | column | iD-CV / iIN · 0 / 13.68 |
| Play | 8 | 40.3 | reach | kKNEE / sBOTTOM · -3.1153 / 0.1 |
| Play | 9 | 45.32 | reach | kKNEE / sBOTTOM · -1.6972 / 0.1 |
| Play | 10 | 50.5 | reach | kKNEE / sBOTTOM · -0.2339 / 0.1 |

## Front register

Quantities are for one option. The same legend and circuit instance serve both arrangements. Coordinates are x, y from top left in mm. An arrow gives upper then lower switch text.

| ID | Legend | Function | Compact | Play | Fitted instance |
| --- | --- | --- | --- | --- | --- |
| sTOP | TOP | Raise ceiling | 6, 34 | 7.053, 34 | sTOP.panel |
| sBOTTOM | BOTTOM | Move the floor farther below zero | 18, 34 | 19.59, 34 | sBOTTOM.panel |
| sDRIVE | DRIVE | Raise gain before offset | 33, 38 | 36.046, 65 | sDRIVE.panel |
| kKNEE | KNEE | Turn toward diode rounding before the stops | 30, 72 | 35.263, 21 | kKNEE |
| bOFFSET | OFFSET | Move the waveform against fixed stops | 10, 72 | 19.59, 69 | bOFFSET.panel |
| iIN | IN | Source for asymmetric saturation | 7, 91 | 6.269, 90 | iIN.panel |
| iD-CV | D-CV | Positive raises gain | 33, 91 | 19.59, 90 | iD-CV.panel |
| oCLIP | CLIP | hard plus ADD · driver takes postOut | 14, 110 | 12.538, 108 | oCLIP.panel |
| oCUT | CUT | Driven minus hard, includes soft rounding · driver takes CUT | 26, 110 | 30.561, 108 | oCUT.panel |
| iRETURN | RETURN | External processed CUT, empty is silent | 44, 90 | 49.368, 108 | iRETURN.panel |
| sADD | ADD | Return level after subtraction | 44.5, 34 | 49.368, 65 | sADD |
