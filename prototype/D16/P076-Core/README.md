# P076-Core · Heel & Toe

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Send alternating 100 and 500 ms gates to GATE. Monitor DRUM and count UP pulses. With LIFT down at ON, expect a softer answer on release and a wider pitch step on the longer gate.

Set BASE once and bring THUMP above CLICK. Hold the next gate, throw LIFT up to OFF and read both pitch pointers. The current note keeps its answer. Re-arm before a fresh rise and open SPAN.

**Curation.** Keep Core for accenting finger lifts with one gate. A needs a separate edge for the answer. Compare durations below the pitch stop before judging the interval.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Fill GATE, ACC, DRUM and UP. Mark both dials. Reject a lever throw that moves either mark, a second UP on one fall or a short gate that inherits the preceding long pitch.

## Compare at equal height

Keep Compact at 7 HP. It saves 5 HP over the sketch and 7 HP over Play. A small triangle puts LIFT below the diagonal BASE and SPAN pair. Touch the lever from below between strikes. At 6 HP the reach check fails (kBASE / kSPAN · -1.8378 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P076-Core.md) · [Parts](../../C16/P076-Core.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 7 HP · 35.16 mm

A small triangle puts LIFT below the diagonal BASE and SPAN pair. Touch the lever from below between strikes. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace GATE → ACC → DRUM → UP.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iACC / neighbour · 0.15 / 0.05 |
| body | iACC / iGATE · 0.32 / 0.1 |
| column | iACC / iGATE · 14 / 13.68 |
| drape | iGATE / sTHUMP · 8.66122 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tLIFT OFF / tLIFT LIFT · 0.7461 / 0.05 |
| legend | tLIFT OFF / tLIFT · 0.1362 / 0.05 |
| motion | sCLICK / sFALL · 5.08 / 0.1 |
| pitch | sCLICK / sFALL · 11.78 / 9.7 |
| plug | iACC / oDRUM · 2.43 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | kSPAN / tLIFT · 0.194393 / 0.1 |
| screw | iACC / M3-2 · 7 / 0.05 |
| span | sTHUMP / sCLICK · 72.3042 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 14 HP · 70.8 mm

LIFT sits above FALL, away from both low tuning dials. Shape the heel with two fingers on the higher left pair. Plug from the top down on the left and dress leads down the edge. Trace GATE → ACC → DRUM → UP.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale print](Play-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | iACC / neighbour · 1 / 0.05 |
| body | iACC / support · 1.15 / 0.05 |
| column | iACC / iGATE · 21 / 13.68 |
| drape | iACC / kBASE · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tLIFT OFF / tLIFT LIFT · 0.7461 / 0.05 |
| legend | tLIFT OFF / tLIFT · 0.1362 / 0.05 |
| motion | sCLICK / sTHUMP · 8.3 / 0.1 |
| pitch | sCLICK / sTHUMP · 15 / 9.7 |
| plug | iACC / iGATE · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sCLICK / sTHUMP · 4 / 0.1 |
| screw | tLIFT / M3-1 · 7.86142 / 0.05 |
| span | tLIFT / kSPAN · 24.7439 / 0 |
| strip | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 63 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| sTHUMP | THUMP | unipolar fader | sTHUMP.panel | Live stroke | Heel |
| sCLICK | CLICK | unipolar fader | sCLICK.panel | Live stroke | Heel |
| sFALL | FALL | unipolar fader | sFALL.panel | Live stroke | Reply |
| kBASE | BASE | continuous | partkBASE | Attack side | Tuning |
| kSPAN | SPAN | continuous | partkSPAN | Response side | Tuning |
| tLIFT | LIFT | OFF / ON | parttLIFT | Mode | Arm |
| iGATE | GATE | input | iGATE.panel | Excitation | Excitation |
| iACC | ACC | input | iACC.panel | Lower patch | Excitation |
| oDRUM | DRUM | output | oDRUM.panel | Lower patch | Monitor |
| oUP | UP | output | oUP.panel | Lower patch | Monitor |

## Narrowing the bank

The earlier sketch allowed 12 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iACC / oDRUM fails column. | iACC / oDRUM · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kBASE / kSPAN fails reach. | kBASE / kSPAN · -1.8378 / 0.1 |
