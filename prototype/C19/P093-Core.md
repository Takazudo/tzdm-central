# P093-Core · Hiss Freeze

Catch a rising texture in FIX and sweep HEAD with a click still passing through dry MIX.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p093) · [Grouped population](P093-Core-bom.md) · [Per-instance CSV](P093-Core.csv)

## Playing states

Write the last 32768 mono samples until held. Keep reading while held. Blend follows an exponential dry curve. LOOP remains an independent monitor.

| Condition | Response |
| --- | --- |
| Timing | Hold on a qualified gate or after eight 1 ms contact scans. Predict every 16 frames. Relocate at 640 frames of separation with a 64-frame fade. |
| Startup | Zero history, qualify inputs, then release the audio fade. A held start recalls silence. |
| Reset | Reinitialize volatile state, hold codec reset 50 ms and allow 100 ms after release. |
| Simultaneous | GRAB OR FIX locks the next write boundary before applying HEAD and POS. Resume only when both release. Blend follows an exponential dry curve. LOOP remains an independent monitor. |
| Clipping | Saturate DAC words at ±0.90 FS. BLEND controls dry attenuation and its digital wet complement. |
| Inactive | LOOP remains active at dry MIX. With no hold play a trailing window ending before the writer. |
| Failure | An address jump can click or a read can collide with an advancing write. |
| Recovery | Mute downstream, remove fault, discharge, reapply both rails and repeat startup. Reject persistent DC or unexpected retrigger. |
| Impedance | Keep all ADC reservoirs, clocks and codec bias on the engine. Buffered signal returns. See manifest for cable loads. |
| Depth with cable | 10 mm shoulder + 12 mm separation + estimated 21.3 mm board and rear plug allowance. Reserve 53…58 mm including uncertain bend. |
| Processing | 46.875 kHz stereo, 24-bit I²S on 32-bit slots, 120 MHz system, paired 16-frame DMA. See timing and capacity below. |

## Signal flow

~~~text
IN → ADC → circular memory ⇄ overlap → DAC L → LOOP
IN → direct VCA → MIX ← DAC R (wet complement)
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
  hands -->|"SPAN · signal or control"| path
  hands -->|"HEAD · signal or control"| path
  hands -->|"BLEND · signal or control"| path
  hands -->|"FADE · signal or control"| path
  hands -->|"SPEED · signal or control"| path
  hands -->|"IN · signal or control"| path
  hands -->|"POS · signal or control"| path
  hands -->|"HOLD · 3V2 logic"| clock
  hands -->|"GRABQ · 3V2 logic"| clock
  path -->|"MIX · analog drive"| send
  path -->|"LOOP · analog drive"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 49 |
| send | Separate cable loads | Unity before 1.5 kΩ except dedicated spring ballast | 8 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Scrub a fixed interval behind live sound | Stereo conversion, two overlapping read heads and a direct exponential VCA into a common current sum | 75 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate11 | mate11.plug ↔ mate11.socket | 3V2, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | SPAN, HEAD, BLEND |
| mate18 | mate18.plug ↔ mate18.socket | FADE, SPEED, IN |
| mate21 | mate21.plug ↔ mate21.socket | POS, NC, NC |
| mate22 | mate22.plug ↔ mate22.socket | HOLD, GRABQ, NC |
| mate24 | mate24.plug ↔ mate24.socket | MIX, LOOP, NC |

## Surface and normals

Legends retain their source text. All tracks have continuous travel. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSPAN | SPAN | unipolar fader | live | Lengthen the active slice | 1024…16384 samples | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsSPAN.panel |
| sHEAD | HEAD | unipolar fader | live | Scrub its starting address | 0…one capture | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsHEAD.panel |
| sBLEND | BLEND | unipolar fader | live | Crossfade dry toward the loop | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsBLEND.panel |
| kFADE | FADE | continuous | secondary | Widen overlap at the seam | 16…256 samples | Live, clockwise increases | Buffered wiper, no detent | — | partkFADE |
| kSPEED | SPEED | continuous | secondary | Increase read rate | 0.5…2× | Live, clockwise increases | Buffered wiper, no detent | — | partkSPEED |
| tHOLD | HOLD | two-state toggle | live | REC writes continuously. FIX stops writes | Two positions | Maintained, open then grounded | 10 kΩ pull-up | REC → FIX | ftHOLD.panel |
| iIN | IN | input | patch | Record and feed dry VCA | ±3 V audio | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiIN.panel |
| iGRAB | GRAB | input | patch | High holds the tape even in REC | 0…5 V, ≥1 ms | 0 V | 100 kΩ load plus 100 kΩ sense | — | portGRAB |
| iPOS | POS | input | patch | Offset the starting address | ±5 V for ±½ capture | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | posJack |
| oMIX | MIX | output | patch | Analog dry and loop blend | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoMIX |
| oLOOP | LOOP | output | patch | Loop alone before blend | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoLOOP |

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
| Scan bank | 5 kΩ × 10 nF × ln(8192) | 450.55 µs | Worst nominal ½ LSB step for 12 bits. GPIO40 onward in order SPAN, HEAD, BLEND, FADE, SPEED, POS. 1 kHz repeat. Verify aperture, injection and ADC reference. |
| GPIO capacity | 8 − 6 | 2 free ADC | Single ended. Wipers /2, signed (CV + 5)/4, both nominal 0…2.5 V. |
| Converter path | 3 × .2 / 1.5 × 1.7 × 2 × 2.2 | 2.992 V peak | Nominal midband at unity patch gain. 10 kΩ ADC loads 20/10 kΩ. Negate digital DAC words before inverting output. |
| Codec and buffering | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | Filter estimate plus two 16-frame DMA windows. Excludes deliberate delay, analog filters and clock startup. |
| Scheduling | 120e6 × 16 / 46875 | 40960 cycles/block | One core, 30720 cycle processing ceiling. Reserve 10240 for interrupts, scanning and contention. Measure worst paths. |
| History | 32768 / 46875 | 0.69905 s | Float mono. Double-read old and new addresses during scrubs. |
| Read safety horizon | 3 × (16 + 32 + 64 + 64) + 2 | 530 frames | Worst closing speed, prediction cadence, scheduling, prior and new fades, interpolation neighbors. Guard both ends of every active window. |
| Relocation reserve | 640 − 530 | 110 frames | Trigger on projected entry into the 640-frame exclusion zone. Admit new windows with ≥1024 frames on both sides. |
| Dry at half | 3 × 10^(−1.25/.66) | 0.0383 V peak | Exponential dry taper, digital wet complement. Check gain law at protected rails. |
| SRAM use | 32768 × 4 + 196608 | 327680 bytes | 520 KiB target. Reserve 128 KiB hot code and tables, 32 KiB stacks, 16 KiB DMA, 16 KiB control and scratch. |
| Reference load | .63 × 3 + .063 × 2 + 1.3 | 3.316 mA | Include even signal tracks as a reserve and allow 1.3 for inverter, thresholds, ADC bias and loss subtractors. |
| Integral lights | 2.31 × 3 | 6.93 mA | At 5.01 V and 2178 Ω minimum, include time meters at full travel. |
| Converted rail input | (5.30 × 38 + 4.75 × 58)/(.80 × 11.3) | 52.75442 mA | Upper rail ceilings, 80% efficiency assumption. Include control losses in reserve. Check low-load switching and hot protected input. |
| Positive rail | 25 + 6.93 + 3.316 + 1.2 + 52.7544 + 0 + 5 | 94.20042 mA | Dual rail packages, lamps, reference load and IQ, both bucks, logic and signal reserve. Check rail minimum and heating. |
| Negative rail | 25 + 5 + 1 | 31 mA | Dual rail ICs, drive allowance and bias sink. |
| Hot PTC margin | 96 − larger rail | 1.79958 mA | 50 °C still-air screening assumption. Excludes faults. |

## Rejection experiment

An address jump can click or a read can collide with an advancing write.

Record a band-limited ramp and a timing click. Sweep both stops under GRAB and FIX then release separately. Sweep VA startup and load at rail and temperature extremes, including hot restart.

Proposed pass condition. Continuous two-head weights sum to one within 0.001, no out-of-window read and dry timing shifts less than one frame. Require 20…68 µF effective, settled VA 4.5…5.30 V, no hiccup or growing oscillation and coil ≤2.10 A peak, ≤1.20 A RMS.

## Package audit

222 proposed fitted instances across 174 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/fsSPAN plus wiper, minus E, drive B · 7/6/5 hands/fsHEAD plus wiper, minus E, drive B · 8/9/10 hands/fsBLEND plus wiper, minus E, drive B · 14/13/12 hands/fiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| stereo | 25 Left IN capture · 20 Left LOOP · 18 Right wetTrim | 26 AC grounded right input | stereodec0, stereodec1 |
| sendlow1 | 1/2/3 MIXdrive from + MIX and − MIXdrive unity feedback · 7/6/5 LOOPdrive from + LOOP and − LOOPdrive unity feedback | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 LOOP from + GND and − LOOP virtual ground · 7/6/5 wetTrim from + GND and − wetTrim virtual ground · 8/9/10 dryVC from + dryVCtap and − dryVC unity feedback · 14/13/12 MIX from + GND and − MIXsum | — | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 SPAN from + SPAN wiper independent of lamp and − SPAN unity feedback · 7/6/5 HEAD from + HEAD wiper independent of lamp and − HEAD unity feedback · 8/9/10 BLEND from + BLEND wiper independent of lamp and − BLEND unity feedback · 14/13/12 FADE from + FADEwiper and − FADE unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 SPEED from + SPEEDwiper and − SPEED unity feedback · 7/6/5 POS from + posSense and − POS unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 GRABQ to GPIO, + GRABsense − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |
| cell1 | 2/3/4 directI, control dryVC, current into MIXsum | 7/6/5 Ground I, VC and O · 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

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
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
