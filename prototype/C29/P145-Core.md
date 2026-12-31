# P145-Core · Octave Tiles

Slow ramp or arpeggio to IN, OUT to a pure waveform. Start with DIV at 12, turn to 7 or 19, then lift STRETCH until the octaves beat.

The interval of 1.00 to 1.10 V is cut into DIV equal tiles from 0 V in both directions. The nearest tile wins and leaves 8 cents past the middle. DIV cuts the interval, STRETCH pulls it wider, FINE tunes the result.

**Proposal, physical work on hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p145) · [Real quantizers](research.md) · [Grouped parts](P145-Core-bom.md) · [One row per part](P145-Core.csv)

## Controls

| ID | Print | Function | Range | Rest or direction | Load | Use | States or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kDIV | DIV | Number of equal steps in the interval | 20 zones, 5…24 steps, more clockwise | Clockwise increases, no click | 100 kΩ track, buffered | live | — |
| sSTRETCH | STRETCH | Widen the repeating interval | 1.00…1.10 V, exactly 1.00 V in the lowest 3 % | Up increases | 10 kΩ track | live | Red follows the wiper, dark at the bottom |
| bFINE | FINE | Shift OUT after the choice | ±50 cents | Centre click is zero | 10 kΩ track, buffered | secondary | — |
| iIN | IN | Voltage that chooses the note | −2…+6 V in use, reads −10…+10 V | 0 V | 1 MΩ, then 4.7 kΩ | patch | — |
| iD-CV | D-CV | Added to DIV | ±5 V, one step per 0.25 V | 0 V | 1 MΩ, then 4.7 kΩ | patch | — |
| oOUT | OUT | The chosen note | −2…+6 V, 1 V/oct, 0 V is C | Switch contact open | 100 kΩ or more, up to 10 nF, tip sensed | patch | — |
| oMOVE | MOVE | One pulse when OUT has reached another note | 0/5 V, 2 ms | Switch contact open | 100 kΩ or more, 1.5 kΩ in series | patch | — |

## Behaviour

| Case | What happens |
| --- | --- |
| Timing | IN is read every 125 µs and four readings are averaged. OUT moves within 0.7 ms. The trigger rises 1.5 ms later, stays high for 2 ms and low for at least 1 ms. Faster changes share the next pulse. Levers are read every 1 ms and count after two equal readings, faders and dials every 1 ms. |
| Startup | The DAC starts at zero, so OUT rests near −2.5 V for up to 60 ms. Then OUT takes the nearest note. The first note gives no pulse. The first tile is the nearest one in the grid that the front shows. |
| Reset | RUN low restarts the processor. OUT falls to the start value within 1 ms if the DAC is reset too, otherwise it keeps the last note until the program writes again. Levers, faders and dials are read again. No pulse on the first note. |
| Simultaneous | DIV, D-CV, STRETCH and FINE of one reading are combined first, then one decision follows. On an exact tie the held note stays. With nothing held the upper note wins. |
| Clipping | Notes stop at −2 V and +6 V. IN reads true to ±10 V. From ±10 V to ±12 V it stays at the end of the range, and at most 5.2 mA can flow into the converter. |
| Inactive | A resting IN keeps its tile. FINE and STRETCH retune it without a pulse. With no cable IN reads 0 V, which is C. |
| Failure | A broken STRETCH track reads as zero and gives pure octaves. Without −12 V or with a failed DAC start OUT is not valid, so mute first. |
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
  mind["engine · mind<br/>Choose the nearest tile"]
  rack -->|"supply: VCC VEE GND +REF GND -REF"| hands
  hands -->|"supply: VCC VEE GND"| send
  hands -->|"amplifier to limit: driveOUT driveMOVE"| send
  rack -->|"supply: VCC VEE GND +REF"| pitch
  rack -->|"supply: VCC GND +REF"| mind
  pitch -->|"serial: RX"| mind
  mind -->|"serial: CONV SCLK SYNC DCLK TX 3V2"| pitch
  hands -->|"buffered pitch: IN"| pitch
  hands -->|"buffered setting: DIV STRETCH FINE D-CV"| mind
  pitch -->|"voltage: PITCH"| send
  mind -->|"level: gMOVE"| send
```

| Block | Board | Built from | Parts |
| --- | --- | --- | --- |
| rack | engine | Shrouded header, SS14, 1206L016, REF5050, inverter for −REF | 17 |
| hands | front | Quad followers, lamp servo for each fader, local amplifiers of the output drivers | 24 |
| send | front | 1.5 kΩ limit, 100 kΩ and 1 nF split feedback, or gain 1.53 before the limit | 11 |
| pitch | engine | ADS8866 with IN and +REF in one array, DAC80501 with its own reference in the second array | 24 |
| mind | engine | RP2354B, 48 MHz, serial ports at 6 MHz. GP0 RX · GP1 CONV · GP2 SCLK · GP3 SYNC · GP10 DCLK · GP11 TX · GP12 gMOVE · GP40 DIV · GP41 STRETCH · GP42 FINE · GP43 D-CV | 87 |

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / -REF |
| mate12 | mate12.plug | mate12.socket | IN / NC / NC |
| mate13 | mate13.plug | mate13.socket | DIV / STRETCH / FINE |
| mate16 | mate16.plug | mate16.socket | D-CV / NC / NC |
| mate17 | mate17.plug | mate17.socket | PITCH / NC / NC |
| mate18 | mate18.plug | mate18.socket | gMOVE / NC / NC |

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
| Setting recovery | 5 kΩ × 10.5 nF × ln(4096) | 436.683 µs | Internal converter, DIV on GP40, STRETCH on GP41, FINE on GP42, D-CV on GP43 |
| Band past the line | 8 − decision error | 4.07795 cents | Reserve of the 8 cent band against the worst case reading error at 5 V |
| Smallest tile | 1200 / 24 | 50 cents | Half a tile is 25 cents, the band uses 8 |
| DIV zone | 280° / 20 | 14 degrees | Nominal travel. A zone is left after 2.1° more |
| Rounding of a tile | 0.5 / 100 | 0.005 cents | Positions are kept in hundredths of a cent |
| Amplifier packages | 4 × 5.2 | 20.8 mA | 1.3 mA maximum per channel, both rails |
| Logic on 3V2 | 24 + 2 + 2 + 0.35 per lever or gate | 28 mA | Processor allowance, DAC maximum 2 mA, ADC and pull-ups |
| Positive rail | 20.8 + 2.31 + 4.11 + 14.94 + 3 + 0 | 45.1581 mA | Amplifiers, lamps, +REF, logic through the buck, outputs, comparators |
| Negative rail | 20.8 + 4.2 | 25 mA | Amplifiers, outputs and −REF loads |
| Hot margin | 0.80 × 120 − larger rail | 50.8419 mA | Fuse holds 120 mA at 50 °C. Continuous estimate without inrush |

## Test that would reject it

**Risk.** Moving DIV gives every step a new meaning. Remembering the old step number would jump by octaves.

**Do.** Rest IN at 4.00 V and turn DIV through all twenty zones both ways. Then lift STRETCH slowly.

**Pass.** Each zone gives the tile nearest to 4.00 V. STRETCH slides the tile without a pulse until another is nearer.

## Parts

163 fitted parts on 127 lines, for one instrument with either front. No assembly route is agreed yet.

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1: buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1: ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1: processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 6: +REF | — | standardVCC |
| adc | 3: IN through adcIn | — | adcrefAdc0, adcrefAdc1, adc3V22, adc3V23 |
| dac | 2: PITCH through dacOut | — | dac3V20, dac3V21, dacvrefio2 |
| handsamp1 | 1/2/3: DIV from + wiperDIV and − DIV unity feedback<br/>7/6/5: lampSTRETCH from + wiperSTRETCH and − STRETCH<br/>8/9/10: FINE from + wiperFINE and − FINE unity feedback<br/>14/13/12: IN from + senseIN and − IN unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3: D-CV from + senseD-CV and − D-CV unity feedback<br/>7/6/5: driveOUT from + PITCH and − minusOUT<br/>8/9/10: driveMOVE from + gMOVE and − gainMOVE | 14/13/12: Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pitchamp1 | 1/2/3: -REF from + GND and − zero<br/>7/6/5: adcDrive from + mean and − adcDrive unity feedback<br/>8/9/10: refDrive from + +REF and − refDrive unity feedback<br/>14/13/12: ref25 from + vrefio and − ref25 unity feedback | — | pitchamp1VCC, pitchamp1VEE |
| pitchamp2 | 1/2/3: PITCH from + dacOut and − sum | 7/6/5: Ground plus, feedback minus, output isolated<br/>8/9/10: Ground plus, feedback minus, output isolated<br/>14/13/12: Ground plus, feedback minus, output isolated | pitchamp2VCC, pitchamp2VEE |

| Part | Open point | Effect | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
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
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
