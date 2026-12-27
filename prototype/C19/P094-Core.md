# P094-Core · Moving Null

Stop modulation and sweep LAG against a half mix, then flip INVERT.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p094) · [Grouped population](P094-Core-bom.md) · [Per-instance CSV](P094-Core.csv)

## Playing states

Read both taps on one captured timebase. Never mix in raw analog input. Compare additive dips with subtractive peaks using the same aligned conversion.

| Condition | Response |
| --- | --- |
| Timing | 16-frame updates, per-sample coefficient ramps. Slew polarity over 64 samples through zero. |
| Startup | Fill both taps with zeros, reset modulation phase and latch stable polarity before ramping up. |
| Reset | Reinitialize volatile state, hold codec reset 50 ms and allow 100 ms after release. |
| Simultaneous | Apply delay offsets together before limiting. INVERT signs SHIFT and the moving contribution to SUM. Compare additive dips with subtractive peaks using the same aligned conversion. |
| Clipping | Limit moving time before interpolation. Keep internal magnitude ≤1 and saturate converter words at ±0.90 FS. |
| Inactive | Zero DEPTH stops the excursion. Zero MIX leaves the reference while SHIFT keeps moving. |
| Failure | A latency mismatch can shift or fill the expected null. |
| Recovery | Mute downstream, remove fault, discharge, reapply both rails and repeat startup. Reject persistent DC or unexpected retrigger. |
| Impedance | Keep all ADC reservoirs, clocks and codec bias on the engine. Buffered signal returns. See manifest for cable loads. |
| Depth with cable | 10 mm shoulder + 12 mm separation + estimated 21.3 mm board and rear plug allowance. Reserve 53…58 mm including uncertain bend. |
| Processing | 46.875 kHz stereo, 24-bit I²S on 32-bit slots, 120 MHz system, paired 16-frame DMA. See timing and capacity below. |

## Signal flow

~~~text
IN → ADC → guarded history → common reference → SUM ← signed damped moving tap → SHIFT
~~~

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  clock["engine · clock · logic"]
  local["engine · local · power"]
  path["engine · path · mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · power"| send
  rack -->|"VCC VEE GND ±REF · power"| path
  rack -->|"VCC GND · power"| clock
  clock -->|"3V2 RESET MCLK BCLK LRCK DAC · power and 3V2 I²S"| path
  path -->|"ADC and scan bank · I²S and 0…3 V"| clock
  clock -->|"3V2 · digital supply"| hands
  clock -->|"GND · digital supply"| hands
  rack -->|"VCC GND · supply"| local
  local -->|"VA GND · 5 V analog power"| path
  hands -->|"LAG · signal or control"| path
  hands -->|"DEPTH · signal or control"| path
  hands -->|"MIX · signal or control"| path
  hands -->|"RATE · signal or control"| path
  hands -->|"DAMP · signal or control"| path
  hands -->|"IN · signal or control"| path
  hands -->|"CV · signal or control"| path
  hands -->|"INVERT · 3V2 logic"| clock
  path -->|"SUM · analog drive"| send
  path -->|"SHIFT · analog drive"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 20 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 41 |
| send | Separate cable loads | Unity before 1.5 kΩ except dedicated spring ballast | 8 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Move nulls around a common reference | Two interpolators on a shared ring, moving-branch low-pass, signed output and reference mixer | 63 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate11 | mate11.plug ↔ mate11.socket | 3V2, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | LAG, DEPTH, MIX |
| mate18 | mate18.plug ↔ mate18.socket | RATE, DAMP, IN |
| mate21 | mate21.plug ↔ mate21.socket | CV, NC, NC |
| mate22 | mate22.plug ↔ mate22.socket | INVERT, NC, NC |
| mate23 | mate23.plug ↔ mate23.socket | SUM, SHIFT, NC |

## Surface and normals

Legends retain their source text. All tracks have continuous travel. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sLAG | LAG | unipolar fader | live | Increase delay relative to the fixed reference | 0.2…8 ms | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsLAG.panel |
| sDEPTH | DEPTH | unipolar fader | live | Increase sinusoidal excursion | 0…3 ms | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsDEPTH.panel |
| sMIX | MIX | unipolar fader | live | Fade from reference to signed moving tap | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsMIX.panel |
| kRATE | RATE | continuous | secondary | Speed up modulation | 0.05…5 Hz | Live, clockwise increases | Buffered wiper, no detent | — | partkRATE |
| kDAMP | DAMP | continuous | secondary | Darken moving tap | 0…1 | Live, clockwise increases | Buffered wiper, no detent | — | partkDAMP |
| tINVERT | INVERT | two-state toggle | live | POS adds. NEG subtracts the moving branch | Two positions | Maintained, open then grounded | 10 kΩ pull-up | POS → NEG | ftINVERT.panel |
| iIN | IN | input | patch | Source for both digital branches | ±3 V audio | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiIN.panel |
| iCV | CV | input | patch | Offset moving delay | ±5 V for ±3 ms | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiCV.panel |
| oSUM | SUM | output | patch | Comb mix | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoSUM |
| oSHIFT | SHIFT | output | patch | Signed delayed sound in isolation | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoSHIFT |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Audio rail | .768 × (1 + 55.7/10) | 5.04576 V | TPS562208 SLVSD91D §§5.5, 7.2.2. Calculated 4.866…5.229 V corners. Require ≤5.30 V including ripple. |
| VA nominal | 5 × 10 + 1 × .1 | 50.1 µF | Entire direct rail including pin bypass. Verify 20…68 µF effective under bias and temperature. |
| VA lower screen | 50 × .90 × .85 × .60 | 22.95 µF | Exclude bypass credit. Require ≥60% combined retention after initial tolerance and temperature. |
| VA upper screen | (50 + .1 × 1) × 1.10 × 1.15 | 63.3765 µF | No loss assumed. Recheck effective LC, load steps and start-up before accepting the reduced reservoirs. |
| VA charging current | 63.37650 µF × 6 V/ms | 0.38026 A | Conditional ramp ceiling. Allow another 0.65 A for all indirect loads including bias charging. |
| Buck ripple | (12/4)/(3.3 × .45) | 2.0202 A pp | Upper envelope over the ramp. Require effective L ≥3.3 µH and switching ≥450 kHz in this model. |
| Start peak | charging + .65 + ripple/2 | 2.04036 A | Screen at 2.10 A peak against 2.32 A derated. Check actual waveform and hot saturation. |
| Start RMS | sqrt((charging + .65)² + ripple²/12) | 1.18386 A | Triangular envelope. Screen at 1.20 A RMS against 1.60 A derated. Inrush excluded from continuous rail budget. |
| Scan bank | 5 kΩ × 10 nF × ln(8192) | 450.55 µs | Worst nominal ½ LSB step for 12 bits. GPIO40 onward in order LAG, DEPTH, MIX, RATE, DAMP, CV. 1 kHz repeat. Verify aperture, injection and ADC reference. |
| GPIO capacity | 8 − 6 | 2 free ADC | Single ended. Wipers /2, signed (CV + 5)/4, both nominal 0…2.5 V. |
| Converter path | 3 × .2 / 1.5 × 1.7 × 2 × 2.2 | 2.992 V peak | Nominal midband at unity patch gain. 10 kΩ ADC loads 20/10 kΩ. Negate digital DAC words before inverting output. |
| Codec and buffering | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | Filter estimate plus two 16-frame DMA windows. Excludes deliberate delay, analog filters and clock startup. |
| Scheduling | 120e6 × 16 / 46875 | 40960 cycles/block | One core, 30720 cycle processing ceiling. Reserve 10240 for interrupts, scanning and contention. Measure worst paths. |
| Null interval | 46875 / 96 | 488.28125 Hz | LFO off, unity pole, mix half. First positive-sum minimum at half interval. |
| SRAM use | 2048 × 4 + 196608 | 204800 bytes | 520 KiB target. Reserve 128 KiB hot code and tables, 32 KiB stacks, 16 KiB DMA, 16 KiB control and scratch. |
| Reference load | .63 × 3 + .063 × 2 + 1.3 | 3.316 mA | Include even signal tracks as a reserve and allow 1.3 for inverter, thresholds, ADC bias and loss subtractors. |
| Integral lights | 2.31 × 3 | 6.93 mA | At 5.01 V and 2178 Ω minimum, include time meters at full travel. |
| Converted rail input | (5.30 × 38 + 4.75 × 58)/(.80 × 11.3) | 52.75442 mA | Upper rail ceilings, 80% efficiency assumption. Include control losses in reserve. Check low-load switching and hot protected input. |
| Positive rail | 22 + 6.93 + 3.316 + 1.2 + 52.7544 + 0 + 5 | 91.20042 mA | Dual rail packages, lamps, reference load and IQ, both bucks, logic and signal reserve. Check rail minimum and heating. |
| Negative rail | 22 + 5 + 1 | 28 mA | Dual rail ICs, drive allowance and bias sink. |
| Hot PTC margin | 96 − larger rail | 4.79958 mA | 50 °C still-air screening assumption. Excludes faults. |

## Rejection experiment

A latency mismatch can shift or fill the expected null.

Sweep a low-level sine at 96 and 192 samples difference with damping bypassed. Hold halfway and toggle polarity. Sweep VA startup and load at rail and temperature extremes, including hot restart.

Proposed pass condition. Spacing 488.28 and 244.14 Hz within 2%. At least 30 dB first dip at matched levels and unchanged reference. Require 20…68 µF effective, settled VA 4.5…5.30 V, no hiccup or growing oscillation and coil ≤2.10 A peak, ≤1.20 A RMS.

## Package audit

201 proposed fitted instances across 146 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/fsLAG plus wiper, minus E, drive B · 7/6/5 hands/fsDEPTH plus wiper, minus E, drive B · 8/9/10 hands/fsMIX plus wiper, minus E, drive B · 14/13/12 hands/fiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/fiCV sense follower, local feedback | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| stereo | 25 Left IN capture · 20 Left SUM · 18 Right SHIFT | 26 AC grounded right input | stereodec0, stereodec1 |
| sendlow1 | 1/2/3 SUMdrive from + SUM and − SUMdrive unity feedback · 7/6/5 SHIFTdrive from + SHIFT and − SHIFTdrive unity feedback | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 SUM from + GND and − SUM virtual ground · 7/6/5 SHIFT from + GND and − SHIFT virtual ground | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 LAG from + LAG wiper independent of lamp and − LAG unity feedback · 7/6/5 DEPTH from + DEPTH wiper independent of lamp and − DEPTH unity feedback · 8/9/10 MIX from + MIX wiper independent of lamp and − MIX unity feedback · 14/13/12 RATE from + RATEwiper and − RATE unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 DAMP from + DAMPwiper and − DAMP unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PCM3060PWR | application | Transfer at design extremes uncertain | Measure filter rejection, converter loading and rail current at 256 fs and 46.875 kHz. |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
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
