# P148-Core · Bent Degrees

Five clicks are a normal pentatonic scale. Turn one knob and only that note of the melody goes sour or sweet, in every octave.

**Try it:** Sequence → IN, drone on the root beside it. Bend 3RD down by hand until the beats stop, about 14 cents. Fade the whole tuning in with AMOUNT.

**Physical hold. Hardware and listening tests NOT RUN.** [Design notes](engineering.md#p148) · [Other quantizers](research.md) · [Grouped parts](P148-Core-bom.md) · [Every part](P148-Core.csv)

## How the note is found

The note is chosen on the equal-tempered scale. The bend is added afterwards, so a bend never moves a border and never makes a MOVE.

```text
IN → processor converter → nearest equal-tempered note → + bend of that note × AMOUNT → DAC A → OUT
bend dials → switch bank → one shared converter pin → ±50 cents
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
    path["path: Choose on straight notes, play bent ones"]
  end
  rack -->|"VCC VEE GND"| hands
  path -->|"TRACK GND"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND +REF"| path
  rack -->|"VCC GND"| brain
  brain -->|"3V2 GND"| path
  hands -->|"DEG1w DEG2w DEG3w DEG4w DEG5w ROOTb AMOUNTe INb"| path
  path -->|"MOVEv OUTv"| send
  path -->|"converter pins and serial data"| brain
  brain -->|"serial data and switch lines"| path
```

Pins: GP3 DSYNCg, GP10 DSCKg, GP11 DSDIg, GP20 DEG1go, GP21 DEG2go, GP22 DEG3go, GP23 DEG4go, GP24 DEG5go, GP25 MOVEgo, GP40 ATRACK, GP41 AROOT, GP42 AAMOUNT, GP43 AIN, GP44 ABEND1, GP45 ABEND2.

| Connector | Contacts 1 / 2 / 3 |
| --- | --- |
| mate0 | VCC / VEE / GND |
| mate3 | TRACK / GND / NC |
| mate9 | DEG1w / DEG2w / DEG3w |
| mate12 | DEG4w / DEG5w / ROOTb |
| mate15 | AMOUNTe / INb / NC |
| mate17 | MOVEv / OUTv / NC |

## Controls and jacks

| ID | Printed | Function | Range | Untouched or unpatched | Load |
| --- | --- | --- | --- | --- | --- |
| bDEG1 | 1ST | Bends every first of the scale down or up | −50…+50 cents, zero in the click | In the click the note is in equal temperament | 10 kΩ track on 3.0 V, centre click |
| bDEG2 | 2ND | Bends every second of the scale down or up | −50…+50 cents, zero in the click | In the click the note is in equal temperament | 10 kΩ track on 3.0 V, centre click |
| bDEG3 | 3RD | Bends every third of the scale down or up | −50…+50 cents, zero in the click | In the click the note is in equal temperament | 10 kΩ track on 3.0 V, centre click |
| bDEG4 | 5TH | Bends every fifth of the scale down or up | −50…+50 cents, zero in the click | In the click the note is in equal temperament | 10 kΩ track on 3.0 V, centre click |
| bDEG5 | 6TH | Bends every sixth of the scale down or up | −50…+50 cents, zero in the click | In the click the note is in equal temperament | 10 kΩ track on 3.0 V, centre click |
| kROOT | ROOT | Name of the first note of the scale | 12 zones C…B | Stays in its zone until 1.2 % past a line | 100 kΩ track on 3.0 V, followed |
| sAMOUNT | AMOUNT | How much of all bends is heard | 0…100 %, exactly 0 in the lowest 3 % | Holds the depth | 10 kΩ track on 3.0 V |
| iIN | IN | Melody to be put on notes | 0…5 V at 1 V per octave, survives ±12 V | 0 V | 1 MΩ |
| oOUT | OUT | Pitch for an oscillator | 0…5 V in tune, −0.29…+6.1 V at the limits | Keeps the last note | Sensed at the tip, for 47 kΩ or more and up to 10 nF of cable |
| oMOVE | MOVE | One trigger for each new note, after the pitch has settled | 0 or 5 V for 2 ms | Low | 1.5 kΩ source, for inputs of 47 kΩ or more |

| Case | What happens |
| --- | --- |
| Timing | A step at IN reaches OUT in 1.1…3.1 ms. A turned bend dial arrives within 5 ms and moves at most 1 cent per ms. |
| Startup | All bend dials are read twice before the first note. The first note is set without a MOVE. |
| Reset | The dials are the memory. After a restart the tuning is the same. |
| Simultaneous | A new note and a new bend in the same millisecond are written as one DAC code. |
| Clipping | The lowest note can go 50 cents under 0 V because OUT reaches −0.29 V. AMOUNT plus A-CV stops at 0 and 100 %. |
| Inactive | With AMOUNT in its lowest 3 % the scale is exact equal temperament wherever the bend dials stand. |
| Failure | A bank switch that sticks closed mixes two dials. The scan notices this because an idle pin must hold its last value. |
| Recovery | A failed scan keeps the last good bends. A restart reads all dials again. |
| Impedance | Up to 2.5 kΩ from a bend dial plus 0.4 kΩ in the switch feed a follower, so the click stays in the middle. |
| Depth with cable | 58.3 mm allowed: 10 front, 12 between the boards, 21.3 behind, 15 for the ribbon bend. |
| Processing | 9 % of one core at 48 MHz, 12 kB RAM, estimated from the operation count. No program exists. |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| OUT range | D × (1 + 3.01/2 + 3.01/51) − 5 V × 3.01/51, D = 0…2.5 V | 6.115 V top | Bottom −0.295 V. DAC with REF-DIV 1 and BUFF-GAIN 1, full scale 2.5 V |
| One DAC step at OUT | 2.5 V × 2.564 / 65536 × 1200 cents/V | 0.1174 cents | Ideal step |
| Pitch error at 5 V | 1.87 + 0.32 + 0.03 + 0.06 + 0.06 + 0.11 + 0.23 + 0.06 + 0.12 | 2.857 ± cents | All parts at their worst limit at once, ±10 K after calibration at 0 V and 5 V. Terms in engineering.md |
| Converter noise at IN | 3.208 V / 512 / √12 × 2 × 1200 | 4.341 cents RMS | RP2350 table 1685, 9 effective bits at least. One reading, 64 readings per millisecond are averaged |
| Room for a wrong reading | 50 − 10 hysteresis | 40 cents | A chromatic neighbour. ±25 cents are allowed for the uncalibrated curve of the converter, which RP2350 leaves open |
| Dead zone of a click | ±5 % of the track | 5 % | 2 % follower and pin loading plus 3 % for the click position, the maker gives no figure |
| Digital supply seen by +12 V | 4.51 V × 58 mA / (0.80 × 11.3 V) | 28.94 mA | 58 mA is a ceiling for processor, flash, converters and pull-ups. 80 % buck efficiency is an estimate |
| +12 V load | 18.2 chips + 1.36 lamps + 2.35 tracks + 28.94 digital + 1.2 reference + 7 cables | 59.05 mA | 6 mA per OPA4197 package, all faders at the top, 10 kΩ tracks 20 % low |
| −12 V load | 18.2 chips + 7 cables | 25.2 mA | Same amplifier ceiling |
| Rail margin | 96 − 59.05 | 36.95 mA | Fuse 1206L016WR taken as 120 mA at 50 °C and used to 80 %. Start-up surge not included |

## Test that could prove it wrong

**Risk.** The click may not be the electrical middle of the track, which would detune a note that looks straight.

**Do.** Put all five knobs in the click, AMOUNT at the top. Measure every note in five octaves against the same note with AMOUNT at 0.

**Pass.** Less than 0.2 cents difference in the click. Full turns give −50 and +50 cents ±2 cents.

## Parts

153 parts for this version alone.

| Package | Used | Parked |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| pair | 1 OUT note; 2 zero code, pin open | none |
| handsamp1 | 1/2/3 ROOTb from + ROOTw and − ROOTb unity feedback; 7/6/5 AMOUNTa from + AMOUNTw and − AMOUNTe; 8/9/10 INb from + INs and − INb unity feedback | 14/13/12 Ground plus, feedback minus, output isolated |
| sendamp1 | 1/2/3 OUTd from + OUTv and − OUTm; 7/6/5 MOVEd from + MOVEv and − MOVEd unity feedback | 8/9/10 Ground plus, feedback minus, output isolated; 14/13/12 Ground plus, feedback minus, output isolated |
| pathamp1 | 1/2/3 TRACK from + TRACKn and − TRACK unity feedback; 7/6/5 OUTv from + DAf and − OUTn; 8/9/10 BEND1 from + BEND1w and − BEND1 unity feedback; 14/13/12 BEND2 from + BEND2w and − BEND2 unity feedback | none |
| pathmux1 | 3/1/2 DEG1w through switch high on DEG1go to BEND1w; 14/16/15 DEG2w through switch high on DEG2go to BEND1w; 11/9/10 DEG3w through switch high on DEG3go to BEND1w; 6/8/7 DEG4w through switch high on DEG4go to BEND1w | none |
| pathmux2 | 3/1/2 DEG5w through switch high on DEG5go to BEND2w; 14/16/15 +REF through switch high on MOVEgo to MOVEv | 11/9/10 S, SEL and D grounded; 6/8/7 S, SEL and D grounded |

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
