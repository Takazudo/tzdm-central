# P143-Core · Leaning Snap

Triangle LFO to IN, UP to a bright voice, DOWN to a dark one. LEAN at the bottom makes rising notes come early and falling notes late. At the top it is the other way round. The rhythm swings and the notes stay the same.

The line between two notes sits where LEAN puts it. The note goes up above line plus band and down below line minus band, so each place has one or two valid notes and never none. LEAN moves the line, HYST widens the band around it.

**Proposal, physical work on hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p143) · [Real quantizers](research.md) · [Grouped parts](P143-Core-bom.md) · [One row per part](P143-Core.csv)

## Controls

| ID | Print | Function | Range | Rest or direction | Load | Use | States or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sLEAN | LEAN | Move the decision line between two neighbours | 22…78 % of the way up, 50 % in the middle | Up increases | 10 kΩ track | live | Red follows the wiper, dark at the bottom |
| kHYST | HYST | Widen the band around the line | 8 cents to 16 % of the gap, each way | Clockwise increases, no click | 100 kΩ track, buffered | secondary | — |
| kROOT | ROOT | Name of the first note of the scale | 12 zones, C to B clockwise | Clockwise increases, no click | 100 kΩ track, buffered | secondary | — |
| tMINOR | MINOR | Natural minor or major | Two scales | MINOR up is the open contact, MAJOR down the grounded one | 10 kΩ pull-up to 3V2 | setup | MINOR / MAJOR |
| iIN | IN | Voltage that chooses the note | −2…+6 V in use, reads −10…+10 V | 0 V | 1 MΩ, then 4.7 kΩ | patch | — |
| oOUT | OUT | The chosen note | −2…+6 V, 1 V/oct, 0 V is C | Switch contact open | 100 kΩ or more, up to 10 nF, tip sensed | patch | — |
| oUP | UP | One pulse for a step to a higher note | 0/5 V, 2 ms | Switch contact open | 100 kΩ or more, 1.5 kΩ in series | patch | — |
| oDOWN | DOWN | One pulse for a step to a lower note | 0/5 V, 2 ms | Switch contact open | 100 kΩ or more, 1.5 kΩ in series | patch | — |

## Behaviour

| Case | What happens |
| --- | --- |
| Timing | IN is read every 125 µs and four readings are averaged. OUT moves within 0.7 ms. The trigger rises 1.5 ms later, stays high for 2 ms and low for at least 1 ms. Faster changes share the next pulse. Levers are read every 1 ms and count after two equal readings, faders and dials every 1 ms. |
| Startup | The DAC starts at zero, so OUT rests near −2.5 V for up to 60 ms. Then OUT takes the nearest note. The first note gives no pulse. The first note is chosen at the bare line, without the band. |
| Reset | RUN low restarts the processor. OUT falls to the start value within 1 ms if the DAC is reset too, otherwise it keeps the last note until the program writes again. Levers, faders and dials are read again. No pulse on the first note. |
| Simultaneous | LEAN, HYST, ROOT and the scale of one reading are combined first. A step up and a step down can never come in one reading. On an exact tie the held note stays. With nothing held the upper note wins. |
| Clipping | Notes stop at −2 V and +6 V. IN reads true to ±10 V. From ±10 V to ±12 V it stays at the end of the range, and at most 5.2 mA can flow into the converter. |
| Inactive | A resting IN gives no pulses, also at both ends of LEAN. With no cable IN reads 0 V, which is C. |
| Failure | A broken LEAN track reads as the bottom, so notes come early. Without −12 V or with a failed DAC start OUT is not valid, so mute first. |
| Recovery | Remove the wrong cable or supply. After 0.5 s with stable rails read back the DAC setting, check a known 0 V and 5 V input, then unmute. |
| Impedance | Tips, wipers and tip sensing stay on the front. The matched arrays, their sum nodes and both converters stay together on the engine board. Only buffered signals and logic cross. |
| Depth with cable | 10 mm to the front board, 12 mm between the boards, 21.3 mm for the bus plug, then 15 mm for the ribbon bend. 58.3 mm in sum, not measured. |
| Processing | 8000 decisions per second in at most 1500 of the 6000 cycles between two scans, by estimate. Less than 4 kB of RAM and 32 kB of flash. Two calibration points and the board number are kept in flash. No firmware exists. |

## Blocks and boards

```mermaid
flowchart LR
  rack["engine · rack<br/>Protect the bus and make +5 V"]
  hands["front · hands<br/>Turn jacks, faders, dials and levers into clean signals"]
  send["front · send<br/>Drive one cable per output"]
  pitch["engine · pitch<br/>Measure IN and make PITCH"]
  mind["engine · mind<br/>Decide early or late between two neighbours"]
  rack -->|"supply: VCC VEE GND +REF GND"| hands
  hands -->|"supply: VCC VEE GND"| send
  hands -->|"amplifier to limit: driveOUT driveUP driveDOWN"| send
  rack -->|"supply: VCC VEE GND +REF"| pitch
  rack -->|"supply: VCC GND +REF"| mind
  pitch -->|"serial: RX"| mind
  mind -->|"serial: CONV SCLK SYNC DCLK TX 3V2"| pitch
  hands -->|"buffered pitch: IN"| pitch
  hands -->|"buffered setting: LEAN HYST ROOT"| mind
  mind -->|"contact supply: 3V2 GND"| hands
  hands -->|"contact: MINOR"| mind
  pitch -->|"voltage: PITCH"| send
  mind -->|"level: gUP gDOWN"| send
```

| Block | Board | Built from | Parts |
| --- | --- | --- | --- |
| rack | engine | Shrouded header, SS14, 1206L016, REF5050 | 14 |
| hands | front | Quad followers, lamp servo for each fader, local amplifiers of the output drivers | 24 |
| send | front | 1.5 kΩ limit, 100 kΩ and 1 nF split feedback, or gain 1.53 before the limit | 16 |
| pitch | engine | ADS8866 with IN and +REF in one array, DAC80501 with its own reference in the second array | 21 |
| mind | engine | RP2354B, 48 MHz, serial ports at 6 MHz. GP0 RX · GP1 CONV · GP2 SCLK · GP3 SYNC · GP10 DCLK · GP11 TX · GP12 gUP · GP13 gDOWN · GP16 MINOR · GP40 LEAN · GP41 HYST · GP42 ROOT | 80 |

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / NC |
| mate11 | mate11.plug | mate11.socket | IN / NC / NC |
| mate12 | mate12.plug | mate12.socket | LEAN / HYST / ROOT |
| mate15 | mate15.plug | mate15.socket | 3V2 / GND / NC |
| mate17 | mate17.plug | mate17.socket | MINOR / NC / NC |
| mate18 | mate18.plug | mate18.socket | PITCH / NC / NC |
| mate19 | mate19.plug | mate19.socket | gUP / gDOWN / NC |

## Numbers

| Quantity | Formula | Result | Condition |
| --- | --- | --- | --- |
| Input step | 20 V / 65536 | 0.30518 mV | IN −10…+10 V over the full converter, 0.37 cent |
| Output step | 4 × 2.5 V / 65536 | 0.15259 mV | 0.18 cent. Settings REF-DIV 1 and BUFF-GAIN 1 keep the DAC at 0…2.5 V from 3V2 |
| OUT error at 0 V | Sum of ten lines, see engineering notes | 1.76726 cents | Worst case sum, not a statistical one. Calibrated at −2 V and +6 V, ±15 °C, target 3 cents |
| OUT error at 5 V | Sum of ten lines, see engineering notes | 2.73476 cents | Worst case sum, not a statistical one. Calibrated at −2 V and +6 V, ±15 °C, target 3 cents |
| OUT error at 6 V | Sum of ten lines, see engineering notes | 2.95076 cents | Worst case sum, not a statistical one. Calibrated at −2 V and +6 V, ±15 °C, target 3 cents |
| Decision error at 5 V | Sum of seven lines, see engineering notes | 3.92205 cents | Moves the place where the note changes, never the note itself |
| OUT settled | 1.5 ms after a step of 8 V into 10 nF and 100 kΩ | 0.05338 millicents | Ideal amplifier with 1.5 kΩ, 100 kΩ and 1 nF |
| IN to trigger | 0.5 + 0.125 + 1.5 | 2.125 ms | Mean of four readings, one scan, settling wait |
| Trigger level | 3.208 × (1 + 20 / 37.4) × 100 / 101.5 | 4.85075 V | Into 100 kΩ, nominal 3V2 |
| Converter input after a fault | (11.3 − 0) / 2.2 | 5.13636 mA | Driver stuck at VCC with the converter unpowered. The part allows 10 mA |
| Converter input recovery | 2.2 kΩ × 1.06 nF × ln(65536) | 25.8627 µs | The scan leaves 110 µs between two conversions |
| Setting recovery | 5 kΩ × 10.5 nF × ln(4096) | 436.683 µs | Internal converter, LEAN on GP40, HYST on GP41, ROOT on GP42 |
| ROOT zone | 280° / 12 | 23.3333 degrees | Nominal travel. A zone is left after 3.5° more |
| Closest band to a note | 100 × (0.22 − 0.16) | 6 cents | Semitone, LEAN at an end, HYST at maximum |
| Reserve at that end | 6 − decision error | 2.07795 cents | IN on the exact note at 5 V, worst case |
| Amplifier packages | 3 × 5.2 | 15.6 mA | 1.3 mA maximum per channel, both rails |
| Logic on 3V2 | 24 + 2 + 2 + 0.35 per lever or gate | 28.35 mA | Processor allowance, DAC maximum 2 mA, ADC and pull-ups |
| Positive rail | 15.6 + 2.31 + 2.72 + 15.11 + 4 + 0 | 39.7423 mA | Amplifiers, lamps, +REF, logic through the buck, outputs, comparators |
| Negative rail | 15.6 + 4 | 19.6 mA | Amplifiers, outputs and −REF loads |
| Hot margin | 0.80 × 120 − larger rail | 56.2577 mA | Fuse holds 120 mA at 50 °C. Continuous estimate without inrush |

## Test that would reject it

**Risk.** At one end of LEAN with full HYST the band could reach the note itself, and the note would never come back.

**Do.** LEAN at both ends, HYST at maximum. Rest IN exactly on every note, coming from above and from below.

**Pass.** The resting note always sounds. The smallest distance from band to note is 6 cents, the input error 4.

## Parts

155 fitted parts on 117 lines, for one instrument with either front. No assembly route is agreed yet.

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1: buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1: ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1: processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 6: +REF | — | standardVCC |
| adc | 3: IN through adcIn | — | adcrefAdc0, adcrefAdc1, adc3V22, adc3V23 |
| dac | 2: PITCH through dacOut | — | dac3V20, dac3V21, dacvrefio2 |
| handsamp1 | 1/2/3: lampLEAN from + wiperLEAN and − LEAN<br/>7/6/5: HYST from + wiperHYST and − HYST unity feedback<br/>8/9/10: ROOT from + wiperROOT and − ROOT unity feedback<br/>14/13/12: IN from + senseIN and − IN unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3: driveOUT from + PITCH and − minusOUT<br/>7/6/5: driveUP from + gUP and − gainUP<br/>8/9/10: driveDOWN from + gDOWN and − gainDOWN | 14/13/12: Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pitchamp1 | 1/2/3: adcDrive from + mean and − adcDrive unity feedback<br/>7/6/5: refDrive from + +REF and − refDrive unity feedback<br/>8/9/10: ref25 from + vrefio and − ref25 unity feedback<br/>14/13/12: PITCH from + dacOut and − sum | — | pitchamp1VCC, pitchamp1VEE |

| Part | Open point | Effect | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ACASA1003U1003P1AT | ageing | 0.05 % relative change is allowed after 1000 h at full rated load | Repeat the two point calibration after 1000 h of use and record the change |
| ADS8866IDGSR | reference transient | Codes can move while the reference pin takes its charge | Read a steady 0 V and 5 V input for 10 minutes and compare the spread with 2 codes |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80501ZDGSR | reference drift | 5 ppm/°C is characterised on the DQF package only | Log OUT at 17, 32 and 47 °C and compare with the budget line |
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

## Not counted as fitted

| Kind | Item | Quantity |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
