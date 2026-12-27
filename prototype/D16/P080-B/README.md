# P080-B · Clap Room

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Patch L and R to separate channels and BURST to a mono monitor. Drive HIT with CUT low. At equal tap heights increase PAN. Expect odd attacks on the left, even attacks on the right and the same room on both.

Set GAP wide and AIR modest. Rake ONE through FOUR up, drop only TWO, then raise PAN. Watch the lamp at TWO and listen for a missing right attack. Mute FOUR as well and retrigger.

**Curation.** Choose B for alternating reflections around a shared centre tail. Core has a single CLAP output. Check that opposite-side bleed falls as PAN rises without pulling the room sideways.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Fit all five leads. Reject any brush with PAN during the rake, any change in THREE or a shift in the mono BURST level over 1 dB across PAN. Check CUT with both returns up.

## Compare at equal height

Keep Compact at 9 HP. It saves 5 HP over the sketch and 8 HP over Play. PAN finishes a staggered crown over FOUR. L, R and BURST form the bottom row. Approach the outer knobs from the front with neighbours fitted. At 8 HP the reach check fails (kAIR / kGAP · -1.85163 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P080-B.md) · [Parts](../../C16/P080-B.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 9 HP · 45.32 mm

PAN finishes a staggered crown over FOUR. L, R and BURST form the bottom row. Approach the outer knobs from the front with neighbours fitted. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → CUT → L → R → BURST.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | kGAP / neighbour · 0.14 / 0.05 |
| body | iCUT / oBURST · 0.32 / 0.1 |
| column | iCUT / oBURST · 14 / 13.68 |
| drape | iCUT / sTHREE · 7.83713 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sTWO TWO / iHIT HIT · 0.6716 / 0.05 |
| legend | iCUT CUT / iCUT · 0.6404 / 0.05 |
| motion | sFOUR / sTHREE · 4.573 / 0.1 |
| pitch | sFOUR / sTHREE · 11.273 / 9.7 |
| plug | iHIT / oL · 5.56406 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kAIR / kGAP · 0.13216 / 0.1 |
| screw | kAIR / M3-1 · 4.83477 / 0.05 |
| span | sTWO / kPAN · 54.9395 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.32 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 17 HP · 85.96 mm

PAN moves down under FOUR, clear of the three room and timing dials. Trace L and R on the side column before raking. Plug from the top down on the left and dress leads down the edge. Trace HIT → CUT → L → R → BURST.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iCUT / neighbour · 1 / 0.05 |
| body | iCUT / support · 1.15 / 0.05 |
| column | iCUT / iHIT · 21 / 13.68 |
| drape | iHIT / kGAP · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | kGAP GAP / iCUT CUT · 6.1468 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 |
| motion | sFOUR / sTHREE · 8.3 / 0.1 |
| pitch | sFOUR / sTHREE · 15 / 9.7 |
| plug | iHIT / kGAP · 9.39608 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kAIR / kTAIL · 3 / 0.1 |
| screw | kAIR / M3-1 · 9.6443 / 0.05 |
| span | sTWO / kPAN · 45.6151 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| kGAP | GAP | continuous | partkGAP | Time and image | Clock |
| kTAIL | TAIL | continuous | partkTAIL | Time and image | Room |
| kAIR | AIR | continuous | partkAIR | Time and image | Room |
| sONE | ONE | unipolar fader | sONE.panel | Early taps | Tap rake |
| sTWO | TWO | unipolar fader | sTWO.panel | Early taps | Tap rake |
| sTHREE | THREE | unipolar fader | sTHREE.panel | Early taps | Tap rake |
| sFOUR | FOUR | unipolar fader | sFOUR.panel | Early taps | Tap rake |
| iHIT | HIT | input | iHIT.panel | Excitation | Excitation |
| iCUT | CUT | input | iCUT.panel | Excitation | Excitation |
| oBURST | BURST | output | oBURST.panel | Lower patch | Monitor |
| kPAN | PAN | continuous | partkPAN | Time and image | Stereo return |
| oL | L | output | oL.panel | Lower patch | Monitor |
| oR | R | output | oR.panel | Lower patch | Monitor |

## Narrowing the bank

The earlier sketch allowed 14 HP. The rear body area alone rules out widths below 6 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kAIR / kGAP fails reach. | kAIR / kGAP · -5.90853 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kAIR / kGAP fails reach. | kAIR / kGAP · -3.87911 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kAIR / kGAP fails reach. | kAIR / kGAP · -1.85163 / 0.1 |
