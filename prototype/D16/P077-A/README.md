# P077-A · Wire Drag

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Feed an offbeat drum within ±3 V peak to SKIN. Loop HIT and compare SNARE against SHELL. With a silent plug the wires should settle quiet while the local shell keeps ringing.

Set BEND to DROP and wait for it to settle. Raise WIRE until only the external accents pass. Support SNAP with the next finger. Mute before removing SKIN and compare the restored shell rhythm.

**Curation.** Choose A for two independent rhythms in one snare. Core follows only the local shell. A poor normal contact could leave the detector silent after unplugging.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. With HIT, SKIN, ACC and both voices patched, trace the SKIN lead past the SHELL label. Reject a hidden output name, a BEND change or any new wire burst driven by the shell through grounded SKIN.

## Compare at equal height

Keep Compact at 7 HP. It saves 3 HP over the sketch and 7 HP over Play. HIT and SKIN sit high in the patch bay. The slightly left-set SHELL caption leaves a lane for the SKIN lead. At 6 HP the reach check fails (kHIGH / kTUNE · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P077-A.md) · [Parts](../../C16/P077-A.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

HIT and SKIN sit high in the patch bay. The slightly left-set SHELL caption leaves a lane for the SKIN lead. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → SKIN → ACC → SHELL → SNARE.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iACC / neighbour · 0.15 / 0.05 |
| body | iACC / iHIT · 0.32 / 0.1 |
| column | iACC / iHIT · 14 / 13.68 |
| drape | iHIT / sWIRE · 8.51788 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tBEND FLAT / tBEND BEND · 0.6299 / 0.05 |
| legend | tBEND FLAT / tBEND · 0.1725 / 0.05 |
| motion | sRING / sSNAP · 5.08 / 0.1 |
| pitch | sRING / sSNAP · 11.78 / 9.7 |
| plug | iACC / oSHELL · 2.43 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kTUNE / tBEND · 0.194393 / 0.1 |
| screw | iACC / M3-2 · 7 / 0.05 |
| span | sWIRE / sRING · 66.4601 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 14 HP · 70.8 mm

Read SKIN between HIT and ACC in the input column. WIRE stays on the left edge of the playing bank with BEND across the shell. Plug from the top down on the left and dress leads down the edge. Trace HIT → SKIN → ACC → SHELL → SNARE.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iACC / neighbour · 1 / 0.05 |
| body | iACC / support · 1.15 / 0.05 |
| column | iACC / iSKIN · 21 / 13.68 |
| drape | iACC / sWIRE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tBEND FLAT / tBEND BEND · 0.6299 / 0.05 |
| legend | tBEND FLAT / tBEND · 0.1725 / 0.05 |
| motion | sSNAP / sWIRE · 8.3 / 0.1 |
| pitch | sSNAP / sWIRE · 15 / 9.7 |
| plug | iACC / sWIRE · 10.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sSNAP / sWIRE · 4 / 0.1 |
| screw | kTUNE / M3-1 · 11.097 / 0.05 |
| span | sWIRE / sRING · 59.3245 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| sWIRE | WIRE | unipolar fader | sWIRE.panel | Live stroke | Wires |
| sRING | RING | unipolar fader | sRING.panel | Live stroke | Shell |
| sSNAP | SNAP | unipolar fader | sSNAP.panel | Live stroke | Wires |
| kTUNE | TUNE | continuous | partkTUNE | Response side | Shell |
| kHIGH | HIGH | continuous | partkHIGH | Attack side | Wires |
| tBEND | BEND | FLAT / DROP | parttBEND | Mode | Shell |
| iHIT | HIT | input | iHIT.panel | Excitation | Excitation |
| iACC | ACC | input | iACC.panel | Lower patch | Excitation |
| oSHELL | SHELL | output | oSHELL.panel | Lower patch | Monitor |
| oSNARE | SNARE | output | oSNARE.panel | Lower patch | Monitor |
| iSKIN | SKIN | input | iSKIN.panel | Excitation | Excitation |

## Narrowing the bank

The earlier sketch allowed 10 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iACC / oSHELL fails column. | iACC / oSHELL · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kHIGH / kTUNE fails reach. | kHIGH / kTUNE · -1.8378 / 0.1 |
