# P080-A · Clap Room

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

At mid GAP patch a slow 0–5 V envelope to FLAM. Feed HIT, keep CUT low and monitor BURST against CLAP. Higher voltage should bunch all intervals, including the wait to the room.

Keep AIR and TAIL fixed. Rake the four caps up, lower only TWO and compare two held FLAM levels. Mute FOUR as well and listen for two attacks on a mid-burst restart.

**Curation.** Choose A for a clap that closes under an envelope while the hand shapes accents. Core requires a GAP turn. Check recovery at the shortest spacing before trusting the last tap.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Populate all five jacks. Reject a FLAM lead across the rake, a change in THREE while isolating TWO or overlapping strobes at full compression. Check that CUT still silences the tail.

## Compare at equal height

Keep Compact at 9 HP. It saves 3 HP over the sketch and 7 HP over Play. HIT and FLAM enter in the upper patch row. CUT remains visible below, away from the four-cap stroke. At 8 HP the reach check fails (sFOUR / sTHREE · -0.9757 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P080-A.md) · [Parts](../../C16/P080-A.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 9 HP · 45.32 mm

HIT and FLAM enter in the upper patch row. CUT remains visible below, away from the four-cap stroke. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → FLAM → CUT → CLAP → BURST.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | sFOUR / neighbour · 0.25 / 0.05 |
| body | iCUT / iHIT · 0.32 / 0.1 |
| column | iCUT / iHIT · 14 / 13.68 |
| drape | iFLAM / sTHREE · 9.28475 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sFOUR FOUR / iFLAM FLAM · 2.0948 / 0.05 |
| legend | iCUT CUT / iCUT · 0.6404 / 0.05 |
| motion | sFOUR / sTHREE · 4.573 / 0.1 |
| pitch | sFOUR / sTHREE · 11.273 / 9.7 |
| plug | iCUT / iHIT · 5.56406 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sFOUR / sTHREE · 0.273 / 0.1 |
| screw | kAIR / M3-1 · 3 / 0.05 |
| span | sONE / sFOUR · 59.4583 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.32 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 16 HP · 80.9 mm

HIT, FLAM and CUT stack down the left. GAP heads the tap bank, leaving the other hand free to ride the envelope source. Plug from the top down on the left and dress leads down the edge. Trace HIT → FLAM → CUT → CLAP → BURST.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iCUT / neighbour · 1 / 0.05 |
| body | iCUT / support · 1.15 / 0.05 |
| column | iCUT / iFLAM · 21 / 13.68 |
| drape | iHIT / kGAP · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | kGAP GAP / iFLAM FLAM · 5.2084 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 |
| motion | sFOUR / sTHREE · 8.3 / 0.1 |
| pitch | sFOUR / sTHREE · 15 / 9.7 |
| plug | iHIT / kGAP · 9.39608 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kAIR / kTAIL · 3 / 0.1 |
| screw | kAIR / M3-1 · 8.25676 / 0.05 |
| span | sONE / sFOUR · 50.6378 / 0 |
| strip | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| kGAP | GAP | continuous | partkGAP | Clock | Clock |
| kTAIL | TAIL | continuous | partkTAIL | Room | Room |
| kAIR | AIR | continuous | partkAIR | Room | Room |
| sONE | ONE | unipolar fader | sONE.panel | Early taps | Tap rake |
| sTWO | TWO | unipolar fader | sTWO.panel | Early taps | Tap rake |
| sTHREE | THREE | unipolar fader | sTHREE.panel | Early taps | Tap rake |
| sFOUR | FOUR | unipolar fader | sFOUR.panel | Early taps | Tap rake |
| iHIT | HIT | input | iHIT.panel | Excitation | Excitation |
| iCUT | CUT | input | iCUT.panel | Lower patch | Excitation |
| oCLAP | CLAP | output | oCLAP.panel | Lower patch | Monitor |
| oBURST | BURST | output | oBURST.panel | Lower patch | Monitor |
| iFLAM | FLAM | input | iFLAM.panel | Excitation | Excitation |

## Narrowing the bank

The earlier sketch allowed 12 HP. The rear body area alone rules out widths below 6 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sFOUR / sTHREE fails reach. | sFOUR / sTHREE · -3.5378 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sFOUR / sTHREE fails reach. | sFOUR / sTHREE · -2.2542 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sFOUR / sTHREE fails reach. | sFOUR / sTHREE · -0.9757 / 0.1 |
