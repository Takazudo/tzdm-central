# P078-B · Grain Spill

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Repeat a fixed HIT pattern into RAIN and record TICK. Leave SHAKE steady, GRAIN at a quarter and alternate zero and +2.5 V on SIZE. Expect longer clicks with the same event times.

Set WIDTH and TONE, lower GRAIN and hold it down. Counter-move LOAD and EMPTY, then settle both and compare two SIZE values. Watch the GRAIN lamp stay at its manual setting.

**Curation.** Choose B to animate the grain length over a steady pattern. A changes the energy history. Merged clicks could sound like an increased population even with identical timestamps.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. With all five leads hanging, reject contact between the SIZE lead and a held cap. Compare matched runs. Any shifted TICK or extra event when only SIZE changes defeats the patch.

## Compare at equal height

Keep Compact at 7 HP. It saves 3 HP over the sketch and 7 HP over Play. HIT and SIZE sit above SHAKE and the two monitors. Keep the active SIZE cable below the bank while testing the right-hand stop. At 6 HP the reach check fails (kTONE / kWIDTH · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P078-B.md) · [Parts](../../C16/P078-B.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

HIT and SIZE sit above SHAKE and the two monitors. Keep the active SIZE cable below the bank while testing the right-hand stop. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → SIZE → SHAKE → RAIN → TICK.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iSHAKE / neighbour · 0.15 / 0.05 |
| body | iHIT / iSHAKE · 0.32 / 0.1 |
| column | iHIT / iSHAKE · 14 / 13.68 |
| drape | iSIZE / sGRAIN · 16.3825 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sGRAIN GRAIN / sEMPTY EMPTY · 2.9216 / 0.05 |
| legend | oRAIN RAIN / oRAIN · 0.626 / 0.05 |
| motion | sEMPTY / sGRAIN · 5.08 / 0.1 |
| pitch | sEMPTY / sGRAIN · 11.78 / 9.7 |
| plug | iHIT / iSIZE · 2 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kTONE / kWIDTH · 0.394173 / 0.1 |
| screw | iSHAKE / M3-2 · 7 / 0.05 |
| span | sLOAD / sGRAIN · 66.4601 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 14 HP · 70.8 mm

Read SIZE beside the input loom. The lower GRAIN and its TONE dial isolate click colour from the opposing population strokes. Plug from the top down on the left and dress leads down the edge. Trace HIT → SIZE → SHAKE → RAIN → TICK.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iHIT / neighbour · 1 / 0.05 |
| body | iHIT / support · 1.15 / 0.05 |
| column | iHIT / iSIZE · 21 / 13.68 |
| drape | iHIT / kWIDTH · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | oTICK TICK / kWIDTH WIDTH · 4.772 / 0.05 |
| legend | iSHAKE SHAKE / iSHAKE · 0.706432 / 0.05 |
| motion | sEMPTY / sLOAD · 8.3 / 0.1 |
| pitch | sEMPTY / sLOAD · 15 / 9.7 |
| plug | iSIZE / sLOAD · 10.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sEMPTY / sLOAD · 4 / 0.1 |
| screw | oTICK / M3-2 · 14.5 / 0.05 |
| span | sLOAD / sGRAIN · 35.6008 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| kTONE | TONE | continuous | partkTONE | Response side | Click |
| kWIDTH | WIDTH | continuous | partkWIDTH | Attack side | Scatter |
| sLOAD | LOAD | unipolar fader | sLOAD.panel | Live stroke | Handful |
| sEMPTY | EMPTY | unipolar fader | sEMPTY.panel | Live stroke | Handful |
| sGRAIN | GRAIN | unipolar fader | sGRAIN.panel | Live stroke | Click |
| iHIT | HIT | input | iHIT.panel | Excitation | Excitation |
| iSHAKE | SHAKE | input | iSHAKE.panel | Lower patch | Excitation |
| oRAIN | RAIN | output | oRAIN.panel | Lower patch | Monitor |
| oTICK | TICK | output | oTICK.panel | Lower patch | Monitor |
| iSIZE | SIZE | input | iSIZE.panel | Excitation | Excitation |

## Narrowing the bank

The earlier sketch allowed 10 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHIT / iSIZE fails column. | iHIT / iSIZE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kTONE / kWIDTH fails reach. | kTONE / kWIDTH · -1.8378 / 0.1 |
