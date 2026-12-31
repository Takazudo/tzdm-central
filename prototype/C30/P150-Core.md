# P150-Core · Vibrato Keeper

A quantizer that does not iron the player flat. The hand's vibrato rides on top of the corrected note.

**Try it:** Theremin, ribbon or voice pitch → IN, OUT → oscillator, WARP → filter. SPLIT at 2 Hz, KEEP at the top: in tune and still alive.

**Physical hold. Hardware and listening tests NOT RUN.** [Design notes](engineering.md#p150) · [Other quantizers](research.md) · [Grouped parts](P150-Core-bom.md) · [Every part](P150-Core.csv)

## How the note is found

Notes are chosen from the slow part only. A jump of more than 75 cents makes the slow part follow IN at once for 3 ms, so melody steps are not smeared.

```text
IN → 16-bit converter at 10 kHz → low-pass at SPLIT → slow part → nearest note
IN − slow part = fast part → × KEEP → + note → DAC A → OUT
fast part × 12 → DAC B → WARP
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
    path["path: Separate slow melody from fast movement"]
  end
  rack -->|"VCC VEE GND"| hands
  path -->|"TRACK GND"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND +REF"| path
  rack -->|"VCC GND"| brain
  brain -->|"3V2 GND"| path
  brain -->|"3V2 GND"| hands
  hands -->|"MINORq"| brain
  hands -->|"SPLITe KEEPe ROOTb INb"| path
  path -->|"MOVEv OUTv WARPv"| send
  path -->|"converter pins and serial data"| brain
  brain -->|"serial data and switch lines"| path
```

Pins: GP0 SDOg, GP1 SCNVg, GP2 SSCKg, GP3 DSYNCg, GP10 DSCKg, GP11 DSDIg, GP12 MINORq, GP20 MOVEgo, GP40 ATRACK, GP41 ASPLIT, GP42 AKEEP, GP43 AROOT.

| Connector | Contacts 1 / 2 / 3 |
| --- | --- |
| mate0 | VCC / VEE / GND |
| mate3 | TRACK / GND / NC |
| mate9 | 3V2 / GND / NC |
| mate11 | MINORq / NC / NC |
| mate12 | SPLITe / KEEPe / ROOTb |
| mate15 | INb / NC / NC |
| mate16 | MOVEv / OUTv / WARPv |

## Controls and jacks

| ID | Printed | Function | Range | Untouched or unpatched | Load |
| --- | --- | --- | --- | --- | --- |
| sSPLIT | SPLIT | Border between the slow melody and the fast movement | 0.5…8 Hz, equal ratios | Holds the border | 10 kΩ track on 3.0 V |
| sKEEP | KEEP | How much of the fast movement comes back on the note | 0…100 % | Holds the amount | 10 kΩ track on 3.0 V |
| kROOT | ROOT | Name of the first note of the scale | 12 zones C…B | Stays in its zone until 1.2 % past a line | 100 kΩ track on 3.0 V, followed |
| tMINOR | MINOR (MINOR / MAJOR) | Picks the third, sixth and seventh of the scale | Two positions | As thrown | 10 kΩ to 3.2 V |
| iIN | IN | Melody to be put on notes | 0…5 V at 1 V per octave, survives ±12 V | 0 V | 1 MΩ |
| oOUT | OUT | Pitch for an oscillator | 0…5 V in tune, −0.29…+6.1 V at the limits | Keeps the last note | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |
| oMOVE | MOVE | One trigger for each new note, after the pitch has settled | 0 or 5 V for 2 ms | Low | 1.5 kΩ source, for inputs of 47 kΩ or more |
| oWARP | WARP | The fast movement alone | −5…+5 V, 1 V per semitone | 0 V while IN stands still | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |

| Case | What happens |
| --- | --- |
| Timing | A melody step above 75 cents sounds within 2.1 ms, MOVE comes 2 ms later. The fast part passes in 0.2 ms. A switch counts after 8 equal readings, 8 ms. |
| Startup | The slow part starts at the first reading of IN, not at 0 V. So there is no sweep at power-up. |
| Reset | Filter and note memory start again from the present voltage at IN. |
| Simultaneous | A jump at IN always wins over the filter. A new ROOT is taken at the next decision, up to 1 ms later. |
| Clipping | Vibrato over ±70 cents counts as melody. OUT ends at −0.29 V and +6.1 V, WARP at ±5 V. |
| Inactive | With IN at rest WARP is 0 V and OUT is the plain note, whatever KEEP says. |
| Failure | A stopped loop freezes OUT in the middle of a vibrato, up to 70 cents beside the note. |
| Recovery | The watchdog restarts the loop after 20 ms and the note is right again 2 ms later. |
| Impedance | 100 kΩ after the input follower, so the ±12 V limit holds without a clamp at the converter. |
| Depth with cable | 58.3 mm allowed: 10 front, 12 between the boards, 21.3 behind, 15 for the ribbon bend. |
| Processing | 31 % of one core at 48 MHz, 14 kB RAM, estimated from the operation count. No program exists. |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| OUT range | D × (1 + 3.01/2 + 3.01/51) − 5 V × 3.01/51, D = 0…2.5 V | 6.115 V top | Bottom −0.295 V. DAC with REF-DIV 1 and BUFF-GAIN 1, full scale 2.5 V |
| One DAC step at OUT | 2.5 V × 2.564 / 65536 × 1200 cents/V | 0.1174 cents | Ideal step |
| Pitch error at 5 V | 1.87 + 0.32 + 0.03 + 0.06 + 0.06 + 0.11 + 0.23 + 0.06 + 0.12 | 2.857 ± cents | All parts at their worst limit at once, ±10 K after calibration at 0 V and 5 V. Terms in engineering.md |
| One converter step at IN | 5 V / 65536 / 0.2032 | 0.4506 cents | 100 kΩ from IN, 51 kΩ to +REF, 51 kΩ to ground |
| Converter pin at IN = +12 V | (12/100 + 5/51) / (1/100 + 2/51) | 4.43 V | Below the 5 V reference. At −12 V the arm asks for −0.45 V, the 100 Ω then carries under 2 mA |
| 6 Hz left in the slow part at SPLIT 2 Hz | 1 / (1 + (6/2)²) | 0.1 of the vibrato | ±30 cents become ±3 cents, far from a border |
| Small drift to half, SPLIT 0.5 Hz | 1.678 / (2π × 0.5 Hz) | 534.2 ms | 33 ms at 8 Hz. Steps above 75 cents skip the filter |
| Step of 200 cents to OUT | Two decisions 1 ms apart | 1.9 ms | Model in notes.py, plus 0.01 ms output filter |
| Digital supply seen by +12 V | 4.51 V × 58 mA / (0.80 × 11.3 V) | 28.94 mA | 58 mA is a ceiling for processor, flash, converters and pull-ups. 80 % buck efficiency is an estimate |
| +12 V load | 18.1 chips + 2.72 lamps + 0.85 tracks + 28.94 digital + 1.2 reference + 7 cables | 58.81 mA | 6 mA per OPA4197 package, all faders at the top, 10 kΩ tracks 20 % low |
| −12 V load | 18.1 chips + 7 cables | 25.1 mA | Same amplifier ceiling |
| Rail margin | 96 − 58.81 | 37.19 mA | Fuse 1206L016WR taken as 120 mA at 50 °C and used to 80 %. Start-up surge not included |

## Test that could prove it wrong

**Risk.** A wide vibrato around a bad centre could reach the next note.

**Do.** 6 Hz sine of ±30 cents around centres from −40 to +40 cents beside a note, SPLIT at 0.5, 2 and 8 Hz, 60 s each.

**Pass.** No MOVE. At KEEP 0 OUT stays within ±0.5 cents, at KEEP 100 % it moves ±29…±36 cents.

## Parts

169 parts for this version alone.

| Package | Used | Parked |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| pair | 1 OUT note; 2 WARP | none |
| sar | 1 IN × 0.203 + 1.99 V | none |
| handsamp1 | 1/2/3 SPLITa from + SPLITw and − SPLITe; 7/6/5 KEEPa from + KEEPw and − KEEPe; 8/9/10 ROOTb from + ROOTw and − ROOTb unity feedback; 14/13/12 INb from + INs and − INb unity feedback | none |
| sendamp1 | 1/2/3 OUTd from + OUTv and − OUTm; 7/6/5 MOVEd from + MOVEv and − MOVEd unity feedback; 8/9/10 WARPd from + WARPv and − WARPm | 14/13/12 Ground plus, feedback minus, output isolated |
| pathamp1 | 1/2/3 TRACK from + TRACKn and − TRACK unity feedback; 7/6/5 OUTv from + DAf and − OUTn; 8/9/10 WARPv from + DBf and − WARPn; 14/13/12 INy from + INx and − INy unity feedback | none |
| pathmux1 | 3/1/2 +REF through switch high on MOVEgo to MOVEv | 14/16/15 S, SEL and D grounded; 11/9/10 S, SEL and D grounded; 6/8/7 S, SEL and D grounded |

| Part | Open question | Why it matters | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ADS8866IDGSR | driver settling | 100 Ω with 1 nF is not a combination from the data sheet | Compare codes after 20 µs and 80 µs of acquisition with a 5 V step |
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
