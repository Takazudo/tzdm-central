# P078-A · Grain Spill

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Clock equal handfuls into HIT three seconds apart. Compare RAIN and TICK at half EMPTY, first with CUP up at DRY and then down at CUP. Returning a quarter of each loss should sustain later bounces.

Fix TONE and WIDTH, check the CUP legend and hold GRAIN low. Move LOAD and EMPTY in opposition, settle LOAD before the hit and add a brief SHAKE as the tail thins.

**Curation.** Use A for a fuller scatter at a fixed loss setting. Core dissipates the entire decrement. The hard time limit may cut off the contrast when loss is already low.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. With SHAKE and TICK occupied, reject a change of CUP during the two strokes or any collision after the two-second ceiling. Compare matched dry and returned tails for runaway energy.

## Compare at equal height

Keep Compact at 7 HP. It saves 3 HP over the sketch and 7 HP over Play. CUP lies over the middle EMPTY stop. Set it first, then come to EMPTY from below with GRAIN held. At 6 HP the reach check fails (kTONE / kWIDTH · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P078-A.md) · [Parts](../../C16/P078-A.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

CUP lies over the middle EMPTY stop. Set it first, then come to EMPTY from below with GRAIN held. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace HIT → SHAKE → RAIN → TICK.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iSHAKE / neighbour · 0.15 / 0.05 |
| body | iHIT / iSHAKE · 0.32 / 0.1 |
| column | iHIT / iSHAKE · 14 / 13.68 |
| drape | iHIT / sEMPTY · 8.77344 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tCUP DRY / tCUP CUP · 0.7145 / 0.05 |
| legend | tCUP DRY / tCUP · 0.1725 / 0.05 |
| motion | sEMPTY / sGRAIN · 5.08 / 0.1 |
| pitch | sEMPTY / sGRAIN · 11.78 / 9.7 |
| plug | iSHAKE / oRAIN · 2.43 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kTONE / tCUP · 0.194393 / 0.1 |
| screw | iSHAKE / M3-2 · 7 / 0.05 |
| span | sLOAD / sGRAIN · 66.4601 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 14 HP · 70.8 mm

The return switch occupies a low pocket between WIDTH and the click column. The upper pair can work without passing beneath the lever. Plug from the top down on the left and dress leads down the edge. Trace HIT → SHAKE → RAIN → TICK.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iHIT / neighbour · 1 / 0.05 |
| body | iHIT / support · 1.15 / 0.05 |
| column | iHIT / iSHAKE · 21 / 13.68 |
| drape | iHIT / kWIDTH · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tCUP DRY / tCUP CUP · 0.7145 / 0.05 |
| legend | tCUP DRY / tCUP · 0.1725 / 0.05 |
| motion | sEMPTY / sLOAD · 8.3 / 0.1 |
| pitch | sEMPTY / sLOAD · 15 / 9.7 |
| plug | iSHAKE / sLOAD · 10.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sEMPTY / sLOAD · 4 / 0.1 |
| screw | kTONE / M3-1 · 21.0677 / 0.05 |
| span | sLOAD / sGRAIN · 35.6008 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 63 / 12 |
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
| tCUP | CUP | DRY / CUP | tCUP.panel | Mode | Return |

## Narrowing the bank

The earlier sketch allowed 10 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iSHAKE / oRAIN fails column. | iSHAKE / oRAIN · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kTONE / kWIDTH fails reach. | kTONE / kWIDTH · -1.8378 / 0.1 |
