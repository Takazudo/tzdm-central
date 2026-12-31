# P146-Core · Two Scale Fade

Two scales are one fader apart. The way from one to the other goes note by note, so a change of mood can take eight bars.

**Try it:** Random voltage → IN, OUT → oscillator, MOVE → envelope. SCALE A on MINOR, SCALE B on MAJOR. Push BLEND up over a minute: ♭6, ♭7 and ♭3 leave one after the other, then 7, 6 and 3 come in.

**Physical hold. Hardware and listening tests NOT RUN.** [Design notes](engineering.md#p146) · [Other quantizers](research.md) · [Grouped parts](P146-Core-bom.md) · [Every part](P146-Core.csv)

## How the note is found

List the notes that differ between A and B in the fixed order ♯4, ♭2, ♭6, ♭7, ♭3, 7, 6, 2, 4, 3, 5 above ROOT. BLEND sets how many of them already follow B.

```text
IN → processor converter → nearest note of the mixed scale → DAC A → OUT
SCALE A, SCALE B, BLEND + B-CV → mixed scale (one note changes per step)
new note → 2 ms wait → MOVE
```

```mermaid
flowchart LR
  subgraph front board
    hands["hands: Read jacks, dials, faders and switches"]
    send["send: Drive one cable per output"]
  end
  subgraph engine board
    rack["rack: Take ±12 V from the case and make the 5 V reference"]
    brain["brain: Decide the note once per millisecond"]
    path["path: Blend two scales and play the result"]
  end
  rack -->|"VCC VEE GND"| hands
  path -->|"TRACK GND"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND +REF"| path
  rack -->|"VCC GND"| brain
  brain -->|"3V2 GND"| path
  hands -->|"SCALEAb SCALEBb BLENDe ROOTb INb BCVb"| path
  path -->|"MOVEv OUTv"| send
  path -->|"converter pins and serial data"| brain
  brain -->|"serial data and switch lines"| path
```

Pins: GP3 DSYNCg, GP10 DSCKg, GP11 DSDIg, GP20 MOVEgo, GP40 ATRACK, GP41 ASCALEA, GP42 ASCALEB, GP43 ABLEND, GP44 AROOT, GP45 AIN, GP46 ABCV.

| Connector | Contacts 1 / 2 / 3 |
| --- | --- |
| mate0 | VCC / VEE / GND |
| mate3 | TRACK / GND / NC |
| mate9 | SCALEAb / SCALEBb / BLENDe |
| mate12 | ROOTb / INb / BCVb |
| mate15 | MOVEv / OUTv / NC |

## Controls and jacks

| ID | Printed | Function | Range | Untouched or unpatched | Load |
| --- | --- | --- | --- | --- | --- |
| kSCALEA | SCALE A | Scale at the left end of BLEND | 8 zones, dark to bright | Stays in its zone until 1.2 % past a line | 100 kΩ track on 3.0 V, followed |
| kSCALEB | SCALE B | Scale at the right end of BLEND | 8 zones, dark to bright | Stays in its zone until 1.2 % past a line | 100 kΩ track on 3.0 V, followed |
| sBLEND | BLEND | Hands the notes of A over to B, one at a time | Bottom is A, top is B, one step for each note that differs | Holds the mixture | 10 kΩ track on 3.0 V |
| kROOT | ROOT | Name of the first note of the scale | 12 zones C…B | Stays in its zone until 1.2 % past a line | 100 kΩ track on 3.0 V, followed |
| iIN | IN | Melody to be put on notes | 0…5 V at 1 V per octave, survives ±12 V | 0 V | 1 MΩ |
| iB-CV | B-CV | Adds to BLEND | −5…+5 V moves BLEND over its whole travel | 0 V | 1 MΩ |
| oOUT | OUT | Pitch for an oscillator | 0…5 V in tune, −0.29…+6.1 V at the limits | Keeps the last note | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |
| oMOVE | MOVE | One trigger for each new note, after the pitch has settled | 0 or 5 V for 2 ms | Low | 1.5 kΩ source, for inputs of 47 kΩ or more |

| Case | What happens |
| --- | --- |
| Timing | A step at IN reaches OUT in 1.1…3.1 ms and MOVE follows 2 ms later. BLEND and the scale dials are read every 10 ms. |
| Startup | OUT rests at −0.29 V until the converters answer, about 150 ms. The first note is set without a MOVE. |
| Reset | Nothing is stored. After a restart the dials and the fader give the same scale again. |
| Simultaneous | Scale, root and IN changes inside one millisecond make one decision, so at most one MOVE. |
| Clipping | IN below 0 V plays the lowest note and above 5 V the highest. BLEND plus B-CV stops at the ends. |
| Inactive | With equal scales BLEND does nothing. With IN open the module holds the lowest note of the scale. |
| Failure | A stopped processor leaves OUT on the last note and MOVE low. |
| Recovery | The watchdog restarts the program after 20 ms. OUT keeps its DAC code meanwhile. |
| Impedance | Source for IN below 1 kΩ costs under 1.2 cents of border, nothing at OUT. |
| Depth with cable | 58.3 mm allowed: 10 front, 12 between the boards, 21.3 behind, 15 for the ribbon bend. |
| Processing | 8 % of one core at 48 MHz, 12 kB RAM, estimated from the operation count. No program exists. |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| OUT range | D × (1 + 3.01/2 + 3.01/51) − 5 V × 3.01/51, D = 0…2.5 V | 6.115 V top | Bottom −0.295 V. DAC with REF-DIV 1 and BUFF-GAIN 1, full scale 2.5 V |
| One DAC step at OUT | 2.5 V × 2.564 / 65536 × 1200 cents/V | 0.1174 cents | Ideal step |
| Pitch error at 5 V | 1.87 + 0.32 + 0.03 + 0.06 + 0.06 + 0.11 + 0.23 + 0.06 + 0.12 | 2.857 ± cents | All parts at their worst limit at once, ±10 K after calibration at 0 V and 5 V. Terms in engineering.md |
| Converter noise at IN | 3.208 V / 512 / √12 × 2 × 1200 | 4.341 cents RMS | RP2350 table 1685, 9 effective bits at least. One reading, 64 readings per millisecond are averaged |
| Room for a wrong reading | 50 − 10 hysteresis | 40 cents | A chromatic neighbour. ±25 cents are allowed for the uncalibrated curve of the converter, which RP2350 leaves open |
| Steps of BLEND | Notes that differ between two scales | 10 at most | At least 2. Steps + 1 zones share the travel |
| B-CV pin at −5, 0, +5 V | (V + 5)/20 / (2/20 + 1/14.7) | 1.488 V at 0 V | 0.00 V at −5 V and 2.976 V at +5 V |
| Digital supply seen by +12 V | 4.51 V × 58 mA / (0.80 × 11.3 V) | 28.94 mA | 58 mA is a ceiling for processor, flash, converters and pull-ups. 80 % buck efficiency is an estimate |
| +12 V load | 24.1 chips + 1.36 lamps + 0.47 tracks + 28.94 digital + 1.2 reference + 7 cables | 63.07 mA | 6 mA per OPA4197 package, all faders at the top, 10 kΩ tracks 20 % low |
| −12 V load | 24.1 chips + 7 cables | 31.1 mA | Same amplifier ceiling |
| Rail margin | 96 − 63.07 | 32.93 mA | Fuse 1206L016WR taken as 120 mA at 50 °C and used to 80 %. Start-up surge not included |

## Test that could prove it wrong

**Risk.** Close scales make a dull fader: MINOR and DORIAN differ in two notes, so the whole travel holds two changes.

**Do.** Set MINOR and MAJOR. Move BLEND up and down in 1 % steps with IN stepping through 0…5 V. Record OUT.

**Pass.** Bottom equals MINOR and top equals MAJOR at all 61 semitones. Between them each step changes one of the twelve notes. No chatter at rest.

## Parts

153 parts for this version alone.

| Package | Used | Parked |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| pair | 1 OUT note; 2 zero code, pin open | none |
| handsamp1 | 1/2/3 SCALEAb from + SCALEAw and − SCALEAb unity feedback; 7/6/5 SCALEBb from + SCALEBw and − SCALEBb unity feedback; 8/9/10 BLENDa from + BLENDw and − BLENDe; 14/13/12 ROOTb from + ROOTw and − ROOTb unity feedback | none |
| handsamp2 | 1/2/3 INb from + INs and − INb unity feedback; 7/6/5 BCVb from + BCVs and − BCVb unity feedback | 8/9/10 Ground plus, feedback minus, output isolated; 14/13/12 Ground plus, feedback minus, output isolated |
| sendamp1 | 1/2/3 OUTd from + OUTv and − OUTm; 7/6/5 MOVEd from + MOVEv and − MOVEd unity feedback | 8/9/10 Ground plus, feedback minus, output isolated; 14/13/12 Ground plus, feedback minus, output isolated |
| pathamp1 | 1/2/3 TRACK from + TRACKn and − TRACK unity feedback; 7/6/5 OUTv from + DAf and − OUTn | 8/9/10 Ground plus, feedback minus, output isolated; 14/13/12 Ground plus, feedback minus, output isolated |
| pathmux1 | 3/1/2 +REF through switch high on MOVEgo to MOVEv | 14/16/15 S, SEL and D grounded; 11/9/10 S, SEL and D grounded; 6/8/7 S, SEL and D grounded |

| Part | Open question | Why it matters | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80502DRXT | drift | Offset and gain drift are typical values only | Log the error at 33 codes at 20 °C and 40 °C |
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
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |
