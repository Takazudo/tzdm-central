# P147-Core · Heard Scale

No scale dial at all. The scale is whatever has just been played into it, and it forgets.

**Try it:** Keyboard pitch → HEAR, keyboard gate → MARK, slow LFO → IN. Play three keys: the LFO now walks on these three notes in all octaves.

**Physical hold. Hardware and listening tests NOT RUN.** [Design notes](engineering.md#p147) · [Other quantizers](research.md) · [Grouped parts](P147-Core-bom.md) · [Every part](P147-Core.csv)

## How the note is found

MARK moves its note to the front of the list. The first KEEP entries, in every octave, are the scale. COUNT shows how many there are.

```text
HEAR (or IN) → at MARK: nearest semitone → memory, newest first
memory → the KEEP newest notes → nearest note for IN → DAC A → OUT
memory empty → IN goes straight to OUT through the analog switch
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
    path["path: Remember marked notes and play IN on them"]
  end
  rack -->|"VCC VEE GND"| hands
  path -->|"TRACK GND"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND +REF"| path
  rack -->|"VCC GND"| brain
  brain -->|"3V2 GND"| path
  brain -->|"3V2 GND"| hands
  hands -->|"MARKq CLEARq"| brain
  hands -->|"HEARb INb KEEPe"| path
  path -->|"MOVEv OUTv COUNTv"| send
  path -->|"converter pins and serial data"| brain
  brain -->|"serial data and switch lines"| path
```

Pins: GP3 DSYNCg, GP10 DSCKg, GP11 DSDIg, GP12 MARKq, GP13 CLEARq, GP20 MOVEgo, GP21 NOTEgo, GP22 PASSgo, GP40 ATRACK, GP41 AHEAR, GP42 AIN, GP43 AKEEP.

| Connector | Contacts 1 / 2 / 3 |
| --- | --- |
| mate0 | VCC / VEE / GND |
| mate3 | TRACK / GND / NC |
| mate9 | 3V2 / GND / NC |
| mate11 | MARKq / CLEARq / NC |
| mate13 | HEARb / INb / KEEPe |
| mate16 | MOVEv / OUTv / COUNTv |

## Controls and jacks

| ID | Printed | Function | Range | Untouched or unpatched | Load |
| --- | --- | --- | --- | --- | --- |
| iHEAR | HEAR | Line that teaches the scale | 0…5 V at 1 V per octave, survives ±12 V | the signal at IN, after its follower | 1 MΩ, the switched contact brings IN |
| iMARK | MARK | Rising edge stores the note now at HEAR | 0/5 V for 1 ms or more | 0 V | 100 kΩ |
| iCLEAR | CLEAR | Rising edge empties the memory | 0/5 V for 1 ms or more | 0 V | 100 kΩ |
| iIN | IN | Melody to be put on notes | 0…5 V at 1 V per octave, survives ±12 V | 0 V | 1 MΩ |
| sKEEP | KEEP | How many of the latest different notes may sound | 12 zones 1…12 notes | Holds the number | 10 kΩ track on 3.0 V |
| oOUT | OUT | Pitch for an oscillator | 0…5 V in tune, −0.29…+6.1 V at the limits | Keeps the last note | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |
| oMOVE | MOVE | One trigger for each new note, after the pitch has settled | 0 or 5 V for 2 ms | Low | 1.5 kΩ source, for inputs of 47 kΩ or more |
| oCOUNT | COUNT | Number of notes that may sound now | 0…4.8 V, 0.4 V per note | 0 V while the memory is empty | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |

| Case | What happens |
| --- | --- |
| Timing | MARK waits 2 ms for HEAR to settle, stores, and the new scale plays from the next millisecond. IN to OUT takes 1.1…3.1 ms. |
| Startup | The memory starts empty, so OUT follows IN unquantized from about 150 ms on. COUNT is 0 V. |
| Reset | A restart loses the learned notes. They are never written to flash. |
| Simultaneous | MARK and CLEAR within 2 ms: the memory is emptied first, then the marked note is stored. The result is a scale of one note. |
| Clipping | HEAR and IN are read from 0 to 5 V. In the direct path OUT follows IN from −10 to +10 V. |
| Inactive | While the memory is empty there is no quantizing and no MOVE. This is a direct wire, not a chromatic scale. |
| Failure | A stopped processor holds the last note. If only the 3.2 V supply fails, both switches open and OUT drifts. |
| Recovery | The switches go to the note path at reset, then to the direct path when the empty memory is confirmed. |
| Impedance | Unpatched HEAR takes IN behind its follower, so a source at IN always sees 1 MΩ. |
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
| COUNT step | 0.4 V × 12 notes | 4.8 V | DAC B × 2, 51 kΩ over 51 kΩ, ±0.1 % each |
| Current with both switches closed | 11 V / (2 × 1.1 kΩ) | 5 mA | Only if the program closes both. The 1 kΩ arms keep it harmless |
| Digital supply seen by +12 V | 4.51 V × 58 mA / (0.80 × 11.3 V) | 28.94 mA | 58 mA is a ceiling for processor, flash, converters and pull-ups. 80 % buck efficiency is an estimate |
| +12 V load | 19.1 chips + 1.36 lamps + 0.47 tracks + 28.94 digital + 1.2 reference + 7 cables | 58.07 mA | 6 mA per OPA4197 package, all faders at the top, 10 kΩ tracks 20 % low |
| −12 V load | 19.1 chips + 7 cables | 26.1 mA | Same amplifier ceiling |
| Rail margin | 96 − 58.07 | 37.93 mA | Fuse 1206L016WR taken as 120 mA at 50 °C and used to 80 %. Start-up surge not included |

## Test that could prove it wrong

**Risk.** A keyboard that raises its gate before its pitch would teach the previous key.

**Do.** Delay the pitch against the gate from 0 to 3 ms with steps of one octave. Read COUNT and OUT after each key.

**Pass.** Right note for delays up to 1.5 ms. COUNT rises by 0.4 V ±20 mV per different note and stays for a repeated note.

## Parts

170 parts for this version alone.

| Package | Used | Parked |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| pair | 1 OUT note; 2 COUNT | none |
| handsamp1 | 1/2/3 HEARb from + HEARs and − HEARb unity feedback; 7/6/5 INb from + INs and − INb unity feedback; 8/9/10 KEEPa from + KEEPw and − KEEPe | 14/13/12 Ground plus, feedback minus, output isolated |
| handscmp1 | 1/2/3 MARKq open collector from + MARKp and − TRIP; 7/6/5 CLEARq open collector from + CLEARp and − TRIP | none |
| sendamp1 | 1/2/3 OUTd from + OUTv and − OUTm; 7/6/5 MOVEd from + MOVEv and − MOVEd unity feedback; 8/9/10 COUNTd from + COUNTv and − COUNTm | 14/13/12 Ground plus, feedback minus, output isolated |
| pathamp1 | 1/2/3 TRACK from + TRACKn and − TRACK unity feedback; 7/6/5 OUTr from + DAf and − OUTn; 8/9/10 COUNTv from + DBf and − COUNTn | 14/13/12 Ground plus, feedback minus, output isolated |
| pathmux1 | 3/1/2 +REF through switch high on MOVEgo to MOVEv; 14/16/15 NOTEx through switch high on NOTEgo to OUTv; 11/9/10 PASSx through switch high on PASSgo to OUTv | 6/8/7 S, SEL and D grounded |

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
