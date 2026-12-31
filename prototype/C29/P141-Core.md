# P141-Core · Twelve Doors

Slow triangle LFO, 0…4 V, to IN. OUT to an oscillator, MOVE to an envelope. Start with C, G and A open. Open D# on a downbeat and hear the line change colour while the LFO keeps its path.

Twelve levers set a twelve bit mask in one register read. The nearest allowed note wins and leaves only 8 cents past the middle. One lever per note is the whole instrument.

**Proposal, physical work on hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p141) · [Real quantizers](research.md) · [Grouped parts](P141-Core-bom.md) · [One row per part](P141-Core.csv)

## Controls

| ID | Print | Function | Range | Rest or direction | Load | Use | States or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tC | C | Door for C in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tCS | C# | Door for C# in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tD | D | Door for D in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tDS | D# | Door for D# in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tE | E | Door for E in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tF | F | Door for F in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tFS | F# | Door for F# in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tG | G | Door for G in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tGS | G# | Door for G# in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tA | A | Door for A in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tAS | A# | Door for A# in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| tB | B | Door for B in every octave | ON or OFF | ON up is the open contact, OFF down the grounded one | 10 kΩ pull-up to 3V2 | live | ON / OFF |
| iIN | IN | Voltage that chooses the note | −2…+6 V in use, reads −10…+10 V | 0 V | 1 MΩ, then 4.7 kΩ | patch | — |
| oOUT | OUT | The chosen note | −2…+6 V, 1 V/oct, 0 V is C | Switch contact open | 100 kΩ or more, up to 10 nF, tip sensed | patch | — |
| oMOVE | MOVE | One pulse when OUT has reached another note | 0/5 V, 2 ms | Switch contact open | 100 kΩ or more, 1.5 kΩ in series | patch | — |

## Behaviour

| Case | What happens |
| --- | --- |
| Timing | IN is read every 125 µs and four readings are averaged. OUT moves within 0.7 ms. The trigger rises 1.5 ms later, stays high for 2 ms and low for at least 1 ms. Faster changes share the next pulse. Levers are read every 1 ms and count after two equal readings, faders and dials every 1 ms. |
| Startup | The DAC starts at zero, so OUT rests near −2.5 V for up to 60 ms. Then OUT takes the nearest note. The first note gives no pulse. If all doors are closed at the start, OUT stays at −2.5 V until the first door opens. |
| Reset | RUN low restarts the processor. OUT falls to the start value within 1 ms if the DAC is reset too, otherwise it keeps the last note until the program writes again. Levers, faders and dials are read again. No pulse on the first note. |
| Simultaneous | Doors that change in one reading act together and give at most one move. HOLD wins over every door. On an exact tie the held note stays. With nothing held the upper note wins. |
| Clipping | Notes stop at −2 V and +6 V. IN reads true to ±10 V. From ±10 V to ±12 V it stays at the end of the range, and at most 5.2 mA can flow into the converter. |
| Inactive | With all doors closed OUT keeps the last note and MOVE stays low. With no cable IN reads 0 V, which is C. |
| Failure | A lever with bad contact counts as ON, so its note joins the scale until the lever is cleaned or replaced. Without −12 V or with a failed DAC start OUT is not valid, so mute first. |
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
  mind["engine · mind<br/>Choose the nearest open door"]
  rack -->|"supply: VCC VEE GND +REF GND"| hands
  hands -->|"supply: VCC VEE GND"| send
  hands -->|"amplifier to limit: driveOUT driveMOVE"| send
  rack -->|"supply: VCC VEE GND +REF"| pitch
  rack -->|"supply: VCC GND +REF"| mind
  pitch -->|"serial: RX"| mind
  mind -->|"serial: CONV SCLK SYNC DCLK TX 3V2"| pitch
  hands -->|"buffered pitch: IN"| pitch
  mind -->|"contact supply: 3V2 GND"| hands
  hands -->|"contact: C CS D DS E F FS G GS A AS B"| mind
  pitch -->|"voltage: PITCH"| send
  mind -->|"level: gMOVE"| send
```

| Block | Board | Built from | Parts |
| --- | --- | --- | --- |
| rack | engine | Shrouded header, SS14, 1206L016, REF5050 | 14 |
| hands | front | Quad followers, lamp servo for each fader, local amplifiers of the output drivers | 51 |
| send | front | 1.5 kΩ limit, 100 kΩ and 1 nF split feedback, or gain 1.53 before the limit | 11 |
| pitch | engine | ADS8866 with IN and +REF in one array, DAC80501 with its own reference in the second array | 21 |
| mind | engine | RP2354B, 48 MHz, serial ports at 6 MHz. GP0 RX · GP1 CONV · GP2 SCLK · GP3 SYNC · GP10 DCLK · GP11 TX · GP12 gMOVE · GP16 C · GP17 CS · GP18 D · GP19 DS · GP20 E · GP21 F · GP22 FS · GP23 G · GP24 GS · GP25 A · GP26 AS · GP27 B | 70 |

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / NC |
| mate11 | mate11.plug | mate11.socket | IN / NC / NC |
| mate12 | mate12.plug | mate12.socket | 3V2 / GND / NC |
| mate14 | mate14.plug | mate14.socket | C / CS / D |
| mate17 | mate17.plug | mate17.socket | DS / E / F |
| mate20 | mate20.plug | mate20.socket | FS / G / GS |
| mate23 | mate23.plug | mate23.socket | A / AS / B |
| mate26 | mate26.plug | mate26.socket | PITCH / NC / NC |
| mate27 | mate27.plug | mate27.socket | gMOVE / NC / NC |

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
| Band past the line | 8 − decision error | 4.07795 cents | Reserve of the 8 cent band against the worst case reading error at 5 V |
| Lever current | 12 × 3.208 / 10 | 3.8496 mA | All twelve OFF, 10 kΩ each |
| Lever to note | 2 × 1 + 0.5 + 0.125 | 2.625 ms | Two equal readings, then the ordinary decision |
| Amplifier packages | 2 × 5.2 | 10.4 mA | 1.3 mA maximum per channel, both rails |
| Logic on 3V2 | 24 + 2 + 2 + 0.35 per lever or gate | 32.2 mA | Processor allowance, DAC maximum 2 mA, ADC and pull-ups |
| Positive rail | 10.4 + 0 + 1.30 + 17.03 + 3 + 0 | 31.7288 mA | Amplifiers, lamps, +REF, logic through the buck, outputs, comparators |
| Negative rail | 10.4 + 3 | 13.4 mA | Amplifiers, outputs and −REF loads |
| Hot margin | 0.80 × 120 − larger rail | 64.2712 mA | Fuse holds 120 mA at 50 °C. Continuous estimate without inrush |

## Test that would reject it

**Risk.** A lever that bounces for longer than two readings makes a wrong note.

**Do.** Rest IN at 0.50 V with F and G open. Close the sounding door 200 times. Then close all doors and sweep IN.

**Pass.** One move for every closing, no other note between, and no pulse with all doors closed.

## Parts

167 fitted parts on 92 lines, for one instrument with either front. No assembly route is agreed yet.

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1: buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1: ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1: processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 6: +REF | — | standardVCC |
| adc | 3: IN through adcIn | — | adcrefAdc0, adcrefAdc1, adc3V22, adc3V23 |
| dac | 2: PITCH through dacOut | — | dac3V20, dac3V21, dacvrefio2 |
| handsamp1 | 1/2/3: IN from + senseIN and − IN unity feedback<br/>7/6/5: driveOUT from + PITCH and − minusOUT<br/>8/9/10: driveMOVE from + gMOVE and − gainMOVE | 14/13/12: Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pitchamp1 | 1/2/3: adcDrive from + mean and − adcDrive unity feedback<br/>7/6/5: refDrive from + +REF and − refDrive unity feedback<br/>8/9/10: ref25 from + vrefio and − ref25 unity feedback<br/>14/13/12: PITCH from + dacOut and − sum | — | pitchamp1VCC, pitchamp1VEE |

| Part | Open point | Effect | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ACASA1003U1003P1AT | ageing | 0.05 % relative change is allowed after 1000 h at full rated load | Repeat the two point calibration after 1000 h of use and record the change |
| ADS8866IDGSR | reference transient | Codes can move while the reference pin takes its charge | Read a steady 0 V and 5 V input for 10 minutes and compare the spread with 2 codes |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| DAC80501ZDGSR | reference drift | 5 ppm/°C is characterised on the DQF package only | Log OUT at 17, 32 and 47 °C and compare with the budget line |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Not counted as fitted

| Kind | Item | Quantity |
| --- | --- | --- |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 3 |
| finish | Toggle nut sets | 12 |
| finish | Toggle washers | 12 |
| finish | 1.4 mm toggle spacers | 12 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
