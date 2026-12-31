# P149-Core · Wide Notes

Five faders say how greedy each note is. The melody at IN stays the same, and the mix of notes changes like a balance of voices.

**Try it:** Triangle LFO → IN, all faders at half: an even arpeggio. Raise FIVE and ONE: the figure rests on the open fifth and the rest become passing notes.

**Physical hold. Hardware and listening tests NOT RUN.** [Design notes](engineering.md#p149) · [Other quantizers](research.md) · [Grouped parts](P149-Core-bom.md) · [Every part](P149-Core.csv)

## How the note is found

Between two neighbouring notes the border divides the gap in the ratio of their two faders. The gaps make up the octave, so the zones always add up to 12 semitones.

```text
IN → 16-bit converter → octave position → catch zone → DAC A → OUT
ONE TWO THREE FIVE SEVEN → borders: each gap is divided in the ratio of its two faders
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
    path["path: Divide the octave by five weights"]
  end
  rack -->|"VCC VEE GND"| hands
  path -->|"TRACK GND"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND +REF"| path
  rack -->|"VCC GND"| brain
  brain -->|"3V2 GND"| path
  brain -->|"3V2 GND"| hands
  hands -->|"MINORq"| brain
  hands -->|"ONEe TWOe THREEe FIVEe SEVENe ROOTb INb"| path
  path -->|"MOVEv OUTv"| send
  path -->|"converter pins and serial data"| brain
  brain -->|"serial data and switch lines"| path
```

Pins: GP0 SDOg, GP1 SCNVg, GP2 SSCKg, GP3 DSYNCg, GP10 DSCKg, GP11 DSDIg, GP12 MINORq, GP20 MOVEgo, GP40 ATRACK, GP41 AONE, GP42 ATWO, GP43 ATHREE, GP44 AFIVE, GP45 ASEVEN, GP46 AROOT.

| Connector | Contacts 1 / 2 / 3 |
| --- | --- |
| mate0 | VCC / VEE / GND |
| mate3 | TRACK / GND / NC |
| mate9 | 3V2 / GND / NC |
| mate11 | MINORq / NC / NC |
| mate12 | ONEe / TWOe / THREEe |
| mate15 | FIVEe / SEVENe / ROOTb |
| mate18 | INb / NC / NC |
| mate19 | MOVEv / OUTv / NC |

## Controls and jacks

| ID | Printed | Function | Range | Untouched or unpatched | Load |
| --- | --- | --- | --- | --- | --- |
| sONE | ONE | Width of the catch zone of the root | 0…100 % weight, off below 2 % | Holds the width | 10 kΩ track on 3.0 V |
| sTWO | TWO | Width of the catch zone of the second | 0…100 % weight, off below 2 % | Holds the width | 10 kΩ track on 3.0 V |
| sTHREE | THREE | Width of the catch zone of the third | 0…100 % weight, off below 2 % | Holds the width | 10 kΩ track on 3.0 V |
| sFIVE | FIVE | Width of the catch zone of the fifth | 0…100 % weight, off below 2 % | Holds the width | 10 kΩ track on 3.0 V |
| sSEVEN | SEVEN | Width of the catch zone of the seventh | 0…100 % weight, off below 2 % | Holds the width | 10 kΩ track on 3.0 V |
| kROOT | ROOT | Name of the first note of the scale | 12 zones C…B | Stays in its zone until 1.2 % past a line | 100 kΩ track on 3.0 V, followed |
| tMINOR | MINOR (MINOR / MAJOR) | Picks the third, sixth and seventh of the scale | Two positions | As thrown | 10 kΩ to 3.2 V |
| iIN | IN | Melody to be put on notes | 0…5 V at 1 V per octave, survives ±12 V | 0 V | 1 MΩ |
| oOUT | OUT | Pitch for an oscillator | 0…5 V in tune, −0.29…+6.1 V at the limits | Keeps the last note | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |
| oMOVE | MOVE | One trigger for each new note, after the pitch has settled | 0 or 5 V for 2 ms | Low | 1.5 kΩ source, for inputs of 47 kΩ or more |

| Case | What happens |
| --- | --- |
| Timing | A step at IN reaches OUT in 1.1…3.1 ms. A moved fader shifts the borders within 5 ms and can itself cause a new note. A switch counts after 8 equal readings, 8 ms. |
| Startup | With all faders down OUT starts on ROOT in the lowest octave. MOVE stays low for the first note. |
| Reset | Zones come from the faders, so a restart changes nothing. |
| Simultaneous | All fader values of one 1 ms scan are used together. A note is never judged with half-old borders. |
| Clipping | IN is read from 0 to 5 V. Above the last note and below the first one the end notes own the rest. |
| Inactive | All five faders at 0 keep the last note, and IN has no effect. One raised fader plays octaves only. |
| Failure | A fader wiper that opens reads near 0 and takes its note away. The neighbours close the gap. |
| Recovery | A converter that does not answer three times in a row freezes the note until it answers again. |
| Impedance | The faders are read at the lamp foot, which the lamp amplifier drives, so the converter pin does not load the track. |
| Depth with cable | 58.3 mm allowed: 10 front, 12 between the boards, 21.3 behind, 15 for the ribbon bend. |
| Processing | 11 % of one core at 48 MHz, 12 kB RAM, estimated from the operation count. No program exists. |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| OUT range | D × (1 + 3.01/2 + 3.01/51) − 5 V × 3.01/51, D = 0…2.5 V | 6.115 V top | Bottom −0.295 V. DAC with REF-DIV 1 and BUFF-GAIN 1, full scale 2.5 V |
| One DAC step at OUT | 2.5 V × 2.564 / 65536 × 1200 cents/V | 0.1174 cents | Ideal step |
| Pitch error at 5 V | 1.87 + 0.32 + 0.03 + 0.06 + 0.06 + 0.11 + 0.23 + 0.06 + 0.12 | 2.857 ± cents | All parts at their worst limit at once, ±10 K after calibration at 0 V and 5 V. Terms in engineering.md |
| One converter step at IN | 5 V / 65536 / 0.2032 | 0.4506 cents | 100 kΩ from IN, 51 kΩ to +REF, 51 kΩ to ground |
| Converter pin at IN = +12 V | (12/100 + 5/51) / (1/100 + 2/51) | 4.43 V | Below the 5 V reference. At −12 V the arm asks for −0.45 V, the 100 Ω then carries under 2 mA |
| Narrowest zone | 1200 × 0.03 / 1.03 | 34.95 cents | One note at full, one just on |
| Digital supply seen by +12 V | 4.51 V × 58 mA / (0.80 × 11.3 V) | 28.94 mA | 58 mA is a ceiling for processor, flash, converters and pull-ups. 80 % buck efficiency is an estimate |
| +12 V load | 24.1 chips + 6.80 lamps + 1.98 tracks + 28.94 digital + 1.2 reference + 7 cables | 70.01 mA | 6 mA per OPA4197 package, all faders at the top, 10 kΩ tracks 20 % low |
| −12 V load | 24.1 chips + 7 cables | 31.1 mA | Same amplifier ceiling |
| Rail margin | 96 − 70.01 | 25.99 mA | Fuse 1206L016WR taken as 120 mA at 50 °C and used to 80 %. Start-up surge not included |

## Test that could prove it wrong

**Risk.** A very narrow zone could be too thin to hit or could chatter at both of its borders.

**Do.** ONE at the top, TWO at 3 %, others down. Sweep IN by 0.1 mV steps through one octave in both directions.

**Pass.** TWO sounds in a zone of 35 cents ±3 cents and leaves once per direction. Zones add up to 1200 cents ±1 cent.

## Parts

179 parts for this version alone.

| Package | Used | Parked |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| pair | 1 OUT note; 2 zero code, pin open | none |
| sar | 1 IN × 0.203 + 1.99 V | none |
| handsamp1 | 1/2/3 ONEa from + ONEw and − ONEe; 7/6/5 TWOa from + TWOw and − TWOe; 8/9/10 THREEa from + THREEw and − THREEe; 14/13/12 FIVEa from + FIVEw and − FIVEe | none |
| handsamp2 | 1/2/3 SEVENa from + SEVENw and − SEVENe; 7/6/5 ROOTb from + ROOTw and − ROOTb unity feedback; 8/9/10 INb from + INs and − INb unity feedback | 14/13/12 Ground plus, feedback minus, output isolated |
| sendamp1 | 1/2/3 OUTd from + OUTv and − OUTm; 7/6/5 MOVEd from + MOVEv and − MOVEd unity feedback | 8/9/10 Ground plus, feedback minus, output isolated; 14/13/12 Ground plus, feedback minus, output isolated |
| pathamp1 | 1/2/3 TRACK from + TRACKn and − TRACK unity feedback; 7/6/5 OUTv from + DAf and − OUTn; 8/9/10 INy from + INx and − INy unity feedback | 14/13/12 Ground plus, feedback minus, output isolated |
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
