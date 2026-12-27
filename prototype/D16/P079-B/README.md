# P079-B · Rim Distance

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Start with empty RETURN, HIT at 4 Hz and VEL fixed. Compare LATE with PAIR. Mute while inserting a sustained tone within ±3 V peak. Expect a softened slice of roughly 7 ms where the full internal knock was.

Mark TUNE and WOOD while the internal body is audible. Trim GAP and sweep PLACE with the tone inserted. Mute, unplug, then compare the restored body against the marks.

**Curation.** Choose B to put an outside voice on the delayed stroke. Core retains its resonator. WOOD and TUNE lose influence while patched, so test contact switching and listen for a closing click.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Patch RETURN with both monitors occupied. Fail if the plug hides a timing mark, if GAP shifts TUNE, if a grounded plug leaves a knock or if the empty jack truncates the natural decay.

## Compare at equal height

Keep Compact at 7 HP. It saves 5 HP over the sketch and 7 HP over Play. RETURN sits above the monitor pair. The left timing diagonal stays active while the right body settings wait for unplugging. At 6 HP the reach check fails (kGAP / kTUNE · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P079-B.md) · [Parts](../../C16/P079-B.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

RETURN sits above the monitor pair. The left timing diagonal stays active while the right body settings wait for unplugging. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → RETURN → VEL → PAIR → LATE.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iVEL / neighbour · 0.15 / 0.05 |
| body | iHIT / iVEL · 0.32 / 0.1 |
| column | iHIT / iVEL · 14 / 13.68 |
| drape | iHIT / sPLACE · 16.3576 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sWOOD WOOD / sTAIL TAIL · 4.3784 / 0.05 |
| legend | iVEL VEL / iVEL · 0.6044 / 0.05 |
| motion | sPLACE / sTAIL · 5.08 / 0.1 |
| pitch | sPLACE / sTAIL · 11.78 / 9.7 |
| plug | iVEL / oPAIR · 2.43 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kGAP / kTUNE · 0.394173 / 0.1 |
| screw | iVEL / M3-2 · 7 / 0.05 |
| span | kGAP / sPLACE · 47.4518 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 14 HP · 70.8 mm

Bring RETURN down the left loom. The low GAP control is separated from both the waiting TUNE dial and the insert point. Plug from the top down on the left and dress leads down the edge. Trace HIT → RETURN → VEL → PAIR → LATE.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iHIT / neighbour · 1 / 0.05 |
| body | iHIT / support · 1.15 / 0.05 |
| column | iHIT / iRETURN · 21 / 13.68 |
| drape | iHIT / kGAP · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | oLATE LATE / kGAP GAP · 5.6164 / 0.05 |
| legend | iRETURN RETURN / iRETURN · 0.265865 / 0.05 |
| motion | kGAP / sTAIL · 7.87099 / 0.1 |
| pitch | sTAIL / sWOOD · 16 / 9.7 |
| plug | iRETURN / sPLACE · 10.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kGAP / sTAIL · 2.72099 / 0.1 |
| screw | oLATE / M3-2 · 14.5 / 0.05 |
| span | kGAP / sPLACE · 45.7416 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| iHIT | HIT | input | iHIT.panel | Excitation | Excitation |
| iVEL | VEL | input | iVEL.panel | Lower patch | Excitation |
| oPAIR | PAIR | output | oPAIR.panel | Lower patch | Monitor |
| oLATE | LATE | output | oLATE.panel | Lower patch | Monitor |
| sPLACE | PLACE | unipolar fader | sPLACE.panel | Live stroke | Stick |
| sTAIL | TAIL | unipolar fader | sTAIL.panel | Live stroke | Body |
| sWOOD | WOOD | unipolar fader | sWOOD.panel | Live stroke | Body |
| kTUNE | TUNE | continuous | partkTUNE | Response side | Body |
| kGAP | GAP | continuous | partkGAP | Attack side | Stick |
| iRETURN | RETURN | input | iRETURN.panel | Excitation | Excitation |

## Narrowing the bank

The earlier sketch allowed 12 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHIT / iRETURN fails column. | iHIT / iRETURN · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kGAP / kTUNE fails reach. | kGAP / kTUNE · -1.8378 / 0.1 |
