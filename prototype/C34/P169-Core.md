# P169-Core · Decibel Steps

Drone into IN, slow LFO into G-CV, MOVE to a percussion voice. Loudness comes down like steps on a staircase.

A new target is reached rung by rung. Each rung has its own FADE and its own MOVE.

**On paper only. Physical work is on hold, hardware tests are NOT RUN.** [How this study works](engineering.md#p169) · [Compared with real modules](research.md) · [Grouped parts](P169-Core-bom.md) · [Every part](P169-Core.csv)

## Controls

| ID | What it does | Range | Without a cable, or at rest | Load | Priority | Lamp or positions | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | Audio or slow voltage | ±5 V nominal, ±10 V before clipping | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| iG-CV | Adds to GAIN | −5…+5 V, 12 dB per volt | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| sGAIN | Level that the ladder walks to | 0…−60 dB, silence at the bottom | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| kSTEP | Height of one rung | 12 zones 1…12 dB | Stays where it is put | Own follower | live | — | PTV09A-4025F-B104 |
| kFADE | Time for one rung | 0…200 ms | Stays where it is put | Own follower | live | — | PTV09A-4025F-B104 |
| oOUT | IN at the present rung | ±10 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oMOVE | One pulse when a rung is left | 0/5 V, 2 ms | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |

## Signal path

```mermaid
flowchart LR
  rack["rack<br/>engine board, power"]
  hands["hands<br/>front board, mixed"]
  send["send<br/>front board, analog"]
  path["path<br/>engine board, analog"]
  brain["brain<br/>engine board, mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF 5V · supply"| path
  rack -->|"VCC GND +REF 5V CREF · supply"| brain
  hands -->|"G-CV · setting or voltage"| brain
  hands -->|"GAIN · setting or voltage"| brain
  hands -->|"STEP · setting or voltage"| brain
  hands -->|"FADE · setting or voltage"| brain
  hands -->|"IN · signal"| path
  brain -->|"DA · level command"| path
  path -->|"OUTB · stepped audio"| send
  brain -->|"MOVE · 0/5 V event"| send
```

| Block | Job | How | Parts in order | Fitted |
| --- | --- | --- | --- | --- |
| rack | Protect the bus and make the references | Both rails rise through a Schottky and a PTC. The 5 V reference feeds every track and every decision level | Shrouded bus header, REF5050 with inverter, 5 V regulator, CREF divider | 28 |
| hands | Read what the player touches and patches | Each wiper has its own follower beside it. Tips are clamped before anything else sees them | Lit faders, dials, levers and switched jacks | 24 |
| send | Drive the cables | Every output has its own driver behind 1.5 kΩ | Pitch and level outputs sense the tip, gate outputs do not | 6 |
| path | Set the level of IN with one exponential gain cell | The control voltage is 0 V for full level and 33 mV more for each decibel less. Code zero is silence. | DA → inverting stage with an upward bias → VC. IN → 51 kΩ → gain cell → two inverting stages → OUTB → driver | 24 |
| brain | Walk the ladder of decibels | Every 21 µs: move the level along the running fade. Every 1 ms: find the wanted rung. If it is another one, take one step towards it. | GP40…44 read GAIN, STEP, FADE, G-CV and the reference. SPI1 writes the DAC. GP12 is MOVE. | 92 |

## States

| Case | What happens |
| --- | --- |
| Timing | The level is written 48000 times per second while it moves. MOVE lasts 2 ms. Two rungs are at least 3 ms apart, even with FADE at 0. |
| Startup | Silence. After about 60 ms the level climbs from the lowest rung to GAIN with the present FADE. |
| Reset | Power off or the service button. The level falls to silence at once and climbs again. |
| Simultaneous | A new STEP is taken first: the level goes to the nearest rung of the new ladder. Then it walks on. GAIN and G-CV are added before the rung is chosen. |
| Clipping | GAIN + G-CV above 0 dB stays at 0 dB. IN clips softly in the output amplifiers near ±10.5 V. |
| Inactive | Fader at the bottom: silence, limited by the cell to about −100 dB. A DC voltage at IN is stepped like audio. |
| Failure | Each step is a jump in level. Without a fade it clicks. A stopped processor leaves the last voltage at the output. |
| Recovery | Cut the power for a second. Outputs are safe to patch while the rails come up. |
| Impedance | Sources up to 1 kΩ at every input. |
| Depth with cable | Front board 10 mm behind the panel, 12 mm posts, about 43 mm with the bus plug and 58 mm with the bend of the ribbon. Not measured. |
| Processing | RP2354B, internal flash. 48 kHz: one interpolation and one 24 bit DAC word at 4.5 MHz take 7 of 21 µs. Decisions run in the 1 ms frame. State under 64 bytes. No firmware exists. |

## Numbers

Calculated from data sheet limits. None of them was measured.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Setting resolution | 3208 mV / 4096 × 4.2 | 3.28945 mV | One internal converter step at a ±5 V source. Tracks use half of the 3.2 V span and are twice as fine |
| Track settling | 5 kΩ × 10 nF × ln(8192) | 0.45054 ms | Down to half a step after a full jump. Shorter than the 1 ms frame that reads it |
| Rest attenuation | 5 × 51/175 × (1 + 73/51) / 0.033 | 107.359 dB | Code zero, 3.54 V at the control pin. The cell reaches −100 dB typically, so its floor decides |
| Most gain possible | (2.5 × 73/51 − 3.54) / 0.033 | 1.07801 dB | Top code. A processor fault cannot make the output louder than this |
| Level resolution | 2.5/65536 × 73/51 / 0.033 | 0.00165 dB | One code |
| Law drift | 60 dB × 0.33%/K × 10 K | 1.98 dB | At the −60 dB rung, 10 K from calibration. A 3 dB step becomes 2.9 or 3.1 dB |
| Control settling | 73 kΩ × 22 pF | 1.606 µs | Smooths the 48 kHz updates of a fade |
| Packages on both rails | 6 × 4 + 8 × 1 + 0.05 × 0 | 32 mA | Quad op amps at 1.5 mA per section, gain cells at their maximum, switches |
| Fader lamps | 1 × 2.31 | 2.31 mA | All levers at the top |
| Reference load | 0.625 × 1 + 0.063 × 2 + 1.25 × 0 + 2.5 | 3.251 mA | Tracks 20% low, dividers, inverter. The REF5050 may give 10 mA |
| 5 V load | 9 + 0.54 × 1 | 9.54 mA | Regulator, logic and every 10 kΩ pull-up low at once |
| Processor feed from +12 V | 4.5 × 45/(11.3 × 0.8) + 3 | 25.4004 mA | 45 mA at the converter output for processor and converters, 80% efficiency, 3 mA reserve |
| Positive rail | 32.00 + 2.31 + 3.25 + 1.2 + 9.54 + 25.40 + 1 + 6 | 80.7014 mA | Everything above plus reference chip, comparators and 6 mA for cables |
| Negative rail | 32.00 + 1.25 × 0 + 8 | 40 mA | Packages, negative track end, cables |
| Margin on the worse rail | 96 − rail | 15.2986 mA | 96 mA is 80% of the PTC hold current at 50 °C. Start-up current is not included |

## The test that can sink it

Risk: Each step is a jump in level. Without a fade it clicks.

Do: 100 Hz sine of ±5 V, STEP at 12 dB, one step from 0 to −12 dB. Record OUT with FADE at 0, 2, 5, 20 and 200 ms. Measure the peak above 2 kHz. Repeat with 1 V DC and with the fader at the bottom.

Pass: Compared with FADE at 0 the click is at least 20 dB lower from 5 ms on. DC steps to the same decibels within 0.5 dB. The bottom is at least 90 dB below 0 dB.

## Chips

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontiIN sense follower, local feedback · 7/6/5 hands/frontiG-CV sense follower, local feedback · 8/9/10 hands/frontsGAIN plus wiper, minus E, drive B · 14/13/12 hands/frontkSTEP unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontkFADE unity wiper buffer · 7/6/5 send/frontoOUT plus audio, unity feedback before limit · 8/9/10 send/frontoMOVE plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pair | 1 Level command | 2 Code zero, output open | pairVDD, pairbulk, pairVREFIO |
| pathamp1 | 1/2/3 VC from + vcPlus and − vcMinus · 7/6/5 turn from + GND and − turnsum · 8/9/10 OUTB from + GND and − OUTBminus | 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| braincmp1 | 1/2/3 MOVE open collector, + GP12 and − CREF | 7/6/5 plus ground, minus +REF, output isolated | braincmp1VCC |
| cell1 | 2/3/4 gainI, control VC, current into turnsum | 7/6/5 Ground I, VC and O · 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

## Board links

| Link | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / NC |
| mate8 | mate8.plug | mate8.socket | G-CV / GAIN / STEP |
| mate11 | mate11.plug | mate11.socket | FADE / NC / NC |
| mate12 | mate12.plug | mate12.socket | IN / NC / NC |
| mate14 | mate14.plug | mate14.socket | OUTB / NC / NC |
| mate15 | mate15.plug | mate15.socket | MOVE / NC / NC |

## Open questions about parts

Assembly is open for every line. These questions come on top.

| MPN | What | If it goes wrong | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80502DRXT | dynamic accuracy | Unverified conversion during reference and lamp transients | Log code residual during full steps, boot and hot operation |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Not counted as fitted

| Kind | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
