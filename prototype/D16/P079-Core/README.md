# P079-Core · Rim Distance

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Send HIT every quarter second at constant VEL. Monitor PAIR and LATE separately. Set GAP nearly closed, then move PLACE inward in steps. Listen for the delayed wood attack to sink toward a low knock as the gap shrinks.

Set TAIL once. Balance WOOD against TUNE, mark the pointer, then trim GAP and sweep PLACE. Stop moving before comparing each pair of onsets.

**Curation.** Choose Core for a fixed rim lead and continuous control of the follow-up. A adds order reversal. Close spacing risks partial cancellation.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. With LATE and PAIR patched, fail if GAP drags TUNE or if the combined peak within 5 ms drops below half the isolated edge. The delay should remain positive.

## Compare at equal height

Keep Compact at 7 HP. It saves 5 HP over the sketch and 7 HP over Play. GAP starts the left diagonal above PLACE. The right dial belongs to WOOD, leaving TAIL in the middle. At 6 HP the reach check fails (kGAP / kTUNE · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P079-Core.md) · [Parts](../../C16/P079-Core.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

GAP starts the left diagonal above PLACE. The right dial belongs to WOOD, leaving TAIL in the middle. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → VEL → PAIR → LATE.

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

PLACE has a dedicated GAP dial below it. Diagonally opposite, TUNE sits over the lower body pair. Plug from the top down on the left and dress leads down the edge. Trace HIT → VEL → PAIR → LATE.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iHIT / neighbour · 1 / 0.05 |
| body | iHIT / support · 1.15 / 0.05 |
| column | iHIT / iVEL · 21 / 13.68 |
| drape | iHIT / kGAP · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sPLACE PLACE / oLATE LATE · 6.176 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 |
| motion | kGAP / sTAIL · 7.87099 / 0.1 |
| pitch | sTAIL / sWOOD · 16 / 9.7 |
| plug | iVEL / sPLACE · 10.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kGAP / sTAIL · 2.72099 / 0.1 |
| screw | kTUNE / M3-1 · 17.2905 / 0.05 |
| span | kGAP / sPLACE · 45.7416 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 63 / 12 |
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

## Narrowing the bank

The earlier sketch allowed 12 HP. The rear body area alone rules out widths below 4 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iVEL / oPAIR fails column. | iVEL / oPAIR · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iVEL / oPAIR fails column. | iVEL / oPAIR · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kGAP / kTUNE fails reach. | kGAP / kTUNE · -1.8378 / 0.1 |
