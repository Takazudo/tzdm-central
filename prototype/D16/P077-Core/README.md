# P077-Core · Wire Drag

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Loop HIT at fixed ACC. Take SHELL and SNARE to separate channels. Set a long RING and BEND up at FLAT. Raise WIRE from low until only the first strong crests admit short noise bursts.

Choose TUNE and HIGH by ear. Hold SNAP steady beside WIRE and run the threshold end to end. Look at BEND before comparing the isolated shell length.

**Curation.** Start with Core to hear a shell gate its own wires. A can disconnect that detector feed. Check for chatter on the last crest before choosing the threshold.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Populate both inputs and outputs. Fail if a WIRE pass catches BEND, if a higher threshold adds more bursts at fixed pitch or if SHELL decay changes by over 5%.

## Compare at equal height

Keep Compact at 7 HP. It saves 3 HP over the sketch and 7 HP over Play. WIRE is the outside left stroke with SNAP adjacent. BEND sits above SNAP, offset from the WIRE stop. At 6 HP the reach check fails (kHIGH / kTUNE · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P077-Core.md) · [Parts](../../C16/P077-Core.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

WIRE is the outside left stroke with SNAP adjacent. BEND sits above SNAP, offset from the WIRE stop. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → ACC → SHELL → SNARE.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iACC / neighbour · 0.15 / 0.05 |
| body | iACC / iHIT · 0.32 / 0.1 |
| column | iACC / iHIT · 14 / 13.68 |
| drape | iHIT / sWIRE · 8.66122 / 0.1 |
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

The two wire controls sit under HIGH. BEND moves to the foot of the separate TUNE and RING column. Plug from the top down on the left and dress leads down the edge. Trace HIT → ACC → SHELL → SNARE.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iACC / neighbour · 1 / 0.05 |
| body | iACC / support · 1.15 / 0.05 |
| column | iACC / iHIT · 21 / 13.68 |
| drape | iACC / sWIRE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tBEND FLAT / tBEND BEND · 0.6299 / 0.05 |
| legend | tBEND FLAT / tBEND · 0.1725 / 0.05 |
| motion | sSNAP / sWIRE · 8.3 / 0.1 |
| pitch | sSNAP / sWIRE · 15 / 9.7 |
| plug | oSHELL / sWIRE · 10.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sSNAP / sWIRE · 4 / 0.1 |
| screw | kTUNE / M3-1 · 11.097 / 0.05 |
| span | sWIRE / sRING · 59.3245 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 63 / 12 |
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

## Narrowing the bank

The earlier sketch allowed 10 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iACC / oSHELL fails column. | iACC / oSHELL · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kHIGH / kTUNE fails reach. | kHIGH / kTUNE · -1.8378 / 0.1 |
