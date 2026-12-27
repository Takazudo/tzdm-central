# P076-B · Heel & Toe

**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**

Run 350 ms gates with ACC fixed, LIFT on and FALL high. Monitor DRUM against UP. Push DAMP just after UP to shorten the ringing answer, then repeat the same heel with DAMP left high.

Set the pitch interval, weigh THUMP and CLICK together, then straddle FALL and DAMP. Keep FALL high as the outside finger rides DAMP. Check the two pitch marks after a held-note LIFT change.

**Curation.** Prefer B for choking a long answer by hand while keeping a resonant heel. Core has one shared decay. Check that late damping cannot leak into the following attack.

Red light follows each manual fader setting from dark to a proposed 2.3 mA. Read the cap position for the setting and the outputs for events and external offsets.

Reject trial. Plug GATE and UP first, then ACC and DRUM. Fail if changing DAMP pulls FALL, if LIFT brushes SPAN or if damping changes the next heel peak or decay by more than 5%.

## Compare at equal height

Keep Compact at 9 HP. It saves 7 HP over the sketch and 7 HP over Play. Four level caps share a line. Cross from the two attack weights to the two losses without reaching around a jack. At 8 HP the reach check fails (sCLICK / sFALL · -0.9464 / 0.1 mm actual / required).

[Circuit and behavior](../../C16/P076-B.md) · [Parts](../../C16/P076-B.csv) · [Control paths and track direction](study.json) · [Review conditions](../README.md)

Use a 100% print and check the 50 mm line before trying the reach. The following distances are calculated actual / required in mm. Negative gaps mean overlap.

### Compact · 9 HP · 45.32 mm

Four level caps share a line. Cross from the two attack weights to the two losses without reaching around a jack. Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. Trace GATE → ACC → DRUM → UP.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale print](Compact-print.svg)

| Check | Limiting pair · mm / minimum |
| --- | --- |
| adjacent | kBASE / neighbour · 0.16 / 0.05 |
| body | iACC / iGATE · 0.32 / 0.1 |
| column | iACC / iGATE · 14 / 13.68 |
| drape | iGATE / sCLICK · 10.2556 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tLIFT OFF / tLIFT LIFT · 0.7461 / 0.05 |
| legend | tLIFT OFF / tLIFT · 0.1362 / 0.05 |
| motion | sCLICK / sFALL · 4.606 / 0.1 |
| pitch | sCLICK / sFALL · 11.306 / 9.7 |
| plug | iACC / iGATE · 5.56406 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sCLICK / sFALL · 0.306 / 0.1 |
| screw | kSPAN / M3-1 · 3 / 0.05 |
| span | sTHUMP / sCLICK · 72.4716 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.32 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 16 HP · 80.9 mm

The lower FALL and DAMP pair makes a second landing for the hand. LIFT marks its entrance and the pitch pair sits below. Plug from the top down on the left and dress leads down the edge. Trace GATE → ACC → DRUM → UP.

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
| screw | tLIFT / M3-1 · 13.0209 / 0.05 |
| span | tLIFT / kSPAN · 24.7439 / 0 |
| strip | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 63 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Controls and rear hardware

Each line maps to one proposed instance in either arrangement.

| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| sTHUMP | THUMP | unipolar fader | sTHUMP.panel | Attack then release | Heel |
| sCLICK | CLICK | unipolar fader | sCLICK.panel | Attack then release | Heel |
| sFALL | FALL | unipolar fader | sFALL.panel | Attack then release | Reply |
| kBASE | BASE | continuous | partkBASE | Attack side | Tuning |
| kSPAN | SPAN | continuous | partkSPAN | Response side | Tuning |
| tLIFT | LIFT | OFF / ON | parttLIFT | Mode | Arm |
| iGATE | GATE | input | iGATE.panel | Excitation | Excitation |
| iACC | ACC | input | iACC.panel | Lower patch | Excitation |
| oDRUM | DRUM | output | oDRUM.panel | Lower patch | Monitor |
| oUP | UP | output | oUP.panel | Lower patch | Monitor |
| sDAMP | DAMP | unipolar fader | sDAMP.panel | Attack then release | Reply |

## Narrowing the bank

The earlier sketch allowed 16 HP. The rear body area alone rules out widths below 5 HP. Each trial below retains full-size hardware.

| HP | Trial | Limit · mm / minimum |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iACC / oDRUM fails column. | iACC / oDRUM · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sCLICK / sFALL fails reach. | sCLICK / sFALL · -3.5158 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sCLICK / sFALL fails reach. | sCLICK / sFALL · -2.2286 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sCLICK / sFALL fails reach. | sCLICK / sFALL · -0.9464 / 0.1 |
