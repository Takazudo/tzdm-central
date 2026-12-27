# P077-B · Wire Drag

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Set a slow HIT loop, steady ACC and short RING. Listen to SNARE separately from SHELL. With WIRE just admitting one crest, turn RASP up to mix a second slow return behind the snap.

Fix TUNE and HIGH, then compare SNAP against RASP. Hold the RASP setting while sweeping WIRE through silence. Check BEND by eye and wait for the old wash to die before counting new bursts.

**Curation.** Keep B for a lingering wire sound without lengthening the shell. Core cannot mix that slow cell. RASP sets its return level, so a long wash can mask the threshold.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Occupy both outputs and inputs. Reject a WIRE stroke that clips the RASP grip or moves BEND. At zero RASP check for a surviving long branch against the full setting.

## Compare at equal height

Keep Compact at 8 HP. It saves 6 HP over the sketch and 6 HP over Play. RASP occupies a middle shelf between BEND and the low fader bank. Insert the four lower plugs before setting the slow level. At 7 HP the column check fails (iACC / iHIT · 1.5 / 13.68 mm actual / required).

[Circuit and behavior](../../C16/P077-B.md) · [Parts](../../C16/P077-B.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 8 HP · 40.3 mm

RASP occupies a middle shelf between BEND and the low fader bank. Insert the four lower plugs before setting the slow level. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → ACC → SHELL → SNARE.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iHIT / neighbour · 0.1 / 0.05 |
| body | iHIT / support · 0.25 / 0.05 |
| drape | iHIT / sWIRE · 6.76718 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sSNAP SNAP / oSHELL SHELL · 0.1476 / 0.05 |
| legend | tBEND FLAT / tBEND · 0.1725 / 0.05 |
| motion | kRASP / sSNAP · 6.4 / 0.1 |
| pitch | sRING / sSNAP · 14.35 / 9.7 |
| plug | iACC / iHIT · 0.14451 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | iACC / iHIT · 0.14451 / 0.1 |
| screw | kTUNE / M3-1 · 3 / 0.05 |
| span | sWIRE / kRASP · 56.575 / 0 |
| strip | M3 / rail · 2.505 / 0 |
| support | jack shoulders · 30.1374 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 14 HP · 70.8 mm

RASP lands below the wire pair. The far-right BEND lever belongs to the shell and stays clear of the WIRE hand. Plug from the top down on the left and dress leads down the edge. Trace HIT → ACC → SHELL → SNARE.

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
| span | sWIRE / kRASP · 53.5067 / 0 |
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
| iHIT | HIT | input | iHIT.panel | Shell and wires | Excitation |
| iACC | ACC | input | iACC.panel | Shell and wires | Excitation |
| oSHELL | SHELL | output | oSHELL.panel | Shell and wires | Monitor |
| oSNARE | SNARE | output | oSNARE.panel | Shell and wires | Monitor |
| kRASP | RASP | continuous | partkRASP | Long wire | Wires |

## Narrowing the bank

The earlier sketch allowed 14 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iACC / iHIT fails column. | iACC / iHIT · 1.5 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iACC / iHIT fails column. | iACC / iHIT · 1.5 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iACC / iHIT fails column. | iACC / iHIT · 1.5 / 13.68 |
