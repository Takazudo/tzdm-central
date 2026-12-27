# P095-Core · Afterimage Reverb

Play two close strikes and turn DUCK up while listening for the first late tail.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p095) · [Grouped population](P095-Core-bom.md) · [Per-instance CSV](P095-Core.csv)

## Playing states

Split mono audio before ducking. A filtered key governs only the early readout. The sidechain high-pass changes detection only. A new note keeps exciting the late field.

| Condition | Response |
| --- | --- |
| Timing | 2 ms attack and 90 ms release. Ramp mix over 64 samples and crossfade length changes over 20 ms. |
| Startup | Zero delays and detector. Start PWM before opening converter output. Check for startup transients. |
| Reset | Reinitialize volatile state, hold codec reset 50 ms and allow 100 ms after release. |
| Simultaneous | Use the same sample for key and audio. Split late injection before multiplying early level or DUCK. The sidechain high-pass changes detection only. A new note keeps exciting the late field. |
| Clipping | Normalize tap sums and limit feedback state. Saturate output conversion at ±0.90 FS. |
| Inactive | MIX at zero keeps the detector and room running. Unpatched KEY follows IN. |
| Failure | A detector inserted upstream could erase the previous room. |
| Recovery | Mute downstream, remove fault, discharge, reapply both rails and repeat startup. Reject persistent DC or unexpected retrigger. |
| Impedance | Keep all ADC reservoirs, clocks and codec bias on the engine. Buffered signal returns. See manifest for cable loads. |
| Depth with cable | 10 mm shoulder + 12 mm separation + estimated 21.3 mm board and rear plug allowance. Reserve 53…58 mm including uncertain bend. |
| Processing | 46.875 kHz stereo, 24-bit I²S on 32-bit slots, 120 MHz system, paired 16-frame DMA. See timing and capacity below. |

## Signal flow

~~~text
IN → ADC L → early taps × duck → stereo mix ← diffusion and late matrix
IN normal → KEY → KEYHP → ADC R → envelope → duck and ENV
stereo mix + dry → DAC → LEFT / RIGHT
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
  hands -->|"EARLY · signal or control"| path
  hands -->|"LATE · signal or control"| path
  hands -->|"DUCK · signal or control"| path
  hands -->|"SIZE · signal or control"| path
  hands -->|"KEYHP · signal or control"| path
  hands -->|"MIX · signal or control"| path
  hands -->|"IN · signal or control"| path
  path -->|"LEFT · analog drive"| send
  path -->|"RIGHT · analog drive"| send
  path -->|"ENV · analog drive"| send
  clock -->|"GPIO10 level · PWM"| path
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 20 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 40 |
| send | Separate cable loads | Unity before 1.5 kΩ except dedicated spring ballast | 10 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 54 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 13 |
| path | Separate attacks from the late room | Analog key high-pass, second audio ADC, envelope PWM, early tap bank, diffusion and four coupled delays | 72 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate11 | mate11.plug ↔ mate11.socket | 3V2, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | EARLY, LATE, DUCK |
| mate18 | mate18.plug ↔ mate18.socket | SIZE, KEYHP, MIX |
| mate21 | mate21.plug ↔ mate21.socket | IN, NC, NC |
| mate22 | mate22.plug ↔ mate22.socket | LEFT, RIGHT, ENV |

## Surface and normals

Legends retain their source text. All tracks have continuous travel. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sEARLY | EARLY | unipolar fader | live | Raise the ducked taps | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsEARLY.panel |
| sLATE | LATE | unipolar fader | live | Raise the diffuse tail | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsLATE.panel |
| sDUCK | DUCK | unipolar fader | live | Deepen attack attenuation on early field | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsDUCK.panel |
| kSIZE | SIZE | continuous | secondary | Stretch late delay lengths | 0.5…1× | Live, clockwise increases | Buffered wiper, no detent | — | partkSIZE |
| kKEYHP | KEYHP | continuous | secondary | Reject lows from the detector | 145 Hz…1.59 kHz | Live, clockwise increases | 10…110 kΩ high-pass leg | — | partkKEYHP |
| kMIX | MIX | continuous | secondary | Fade dry to combined room | 0…1 | Live, clockwise increases | Buffered wiper, no detent | — | partkMIX |
| iIN | IN | input | patch | Excite both fields and normal the key | ±3 V audio | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiIN.panel |
| iKEY | KEY | input | patch | Replace detector input only | ±3 V audio | buffered IN | 1 MΩ, 4.7 kΩ sense limit | — | fiKEY.panel |
| oLEFT | LEFT | output | patch | Left room mix | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoLEFT |
| oRIGHT | RIGHT | output | patch | Right room mix | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoRIGHT |
| oENV | ENV | output | patch | Filtered detector level before DUCK | 0…4.8 V | Idle low | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoENV |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Audio rail | .765 × (1 + 55.7/10) | 5.02605 V | Feedback assumption. Confirm ripple, startup and effective ceramic C. |
| Buck ripple | 5.026 × (1 − 5.026/12) / (3.76 × .58) | 1.33939 A pp | 580 kHz estimate at −20% L. At 65 mA allow 0.42 A RMS and 1 A peak, verify hot saturation. |
| Scan bank | 5 kΩ × 10 nF × ln(8192) | 450.55 µs | Worst nominal ½ LSB step for 12 bits. GPIO40 onward in order EARLY, LATE, DUCK, SIZE, MIX. 1 kHz repeat. Verify aperture, injection and ADC reference. |
| GPIO capacity | 8 − 5 | 3 free ADC | Single ended. Wipers /2, signed (CV + 5)/4, both nominal 0…2.5 V. |
| Converter path | 3 × .2 / 1.5 × 1.7 × 2 × 2.2 | 2.992 V peak | Nominal midband at unity patch gain. 10 kΩ ADC loads 20/10 kΩ. Negate digital DAC words before inverting output. |
| Codec and buffering | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | Filter estimate plus two 16-frame DMA windows. Excludes deliberate delay, analog filters and clock startup. |
| Scheduling | 120e6 × 16 / 46875 | 40960 cycles/block | One core, 30720 cycle processing ceiling. Reserve 10240 for interrupts, scanning and contention. Measure worst paths. |
| Second attack | 1 − .9 × 1 × .8 | 0.28 early multiplier | DUCK full, envelope .8. No late gain change. |
| SRAM use | 37888 × 4 + 196608 | 348160 bytes | 520 KiB target. Reserve 128 KiB hot code and tables, 32 KiB stacks, 16 KiB DMA, 16 KiB control and scratch. |
| Reference load | .63 × 3 + .063 × 3 + 1.3 | 3.379 mA | Include even signal tracks as a reserve and allow 1.3 for inverter, thresholds, ADC bias and loss subtractors. |
| Integral lights | 2.31 × 3 | 6.93 mA | At 5.01 V and 2178 Ω minimum, include time meters at full travel. |
| Converted rail input | (5.03 × 38 + 4.5 × 58)/(.80 × 11.3) | 50.01549 mA | 80% efficiency assumption. Include control losses in reserve. Check low-load switching and hot protected input. |
| Positive rail | 23 + 6.93 + 3.379 + 1.2 + 50.0155 + 0 + 5 | 89.52449 mA | Dual rail packages, lamps, reference load and IQ, both bucks, logic and signal reserve. Check rail minimum and heating. |
| Negative rail | 23 + 5 + 1 | 29 mA | Dual rail ICs, drive allowance and bias sink. |
| Hot PTC margin | 96 − larger rail | 6.47551 mA | 50 °C still-air screening assumption. Excludes faults. |

## Rejection experiment

A detector inserted upstream could erase the previous room.

Compare matched double strikes 80 ms apart at zero and full DUCK. Record early-only and late-only passes with identical delay state.

Proposed pass condition. At detector 0.8, early ratio 0.28 ±0.03 while isolated late level changes under 0.2 dB.

## Package audit

209 proposed fitted instances across 156 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/fsEARLY plus wiper, minus E, drive B · 7/6/5 hands/fsLATE plus wiper, minus E, drive B · 8/9/10 hands/fsDUCK plus wiper, minus E, drive B · 14/13/12 hands/fiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/fiKEY sense follower, local feedback | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| stereo | 25 Left IN capture · 26 Right filtered key · 20 Left LEFT · 18 Right RIGHT | — | stereodec0, stereodec1 |
| sendlow1 | 1/2/3 LEFTdrive from + LEFT and − LEFTdrive unity feedback · 7/6/5 RIGHTdrive from + RIGHT and − RIGHTdrive unity feedback · 8/9/10 ENVdrive from + ENV and − ENVdrive unity feedback | 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 LEFT from + GND and − LEFT virtual ground · 7/6/5 RIGHT from + GND and − RIGHT virtual ground · 8/9/10 env1 from + env1pole and − env1 unity feedback · 14/13/12 env2 from + env2pole and − env2 unity feedback | — | pathlow1VCC, pathlow1VEE |
| pathlow2 | 1/2/3 ENV from + env2 and − envSense | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow2VCC, pathlow2VEE |
| handsslow1 | 1/2/3 EARLY from + EARLY wiper independent of lamp and − EARLY unity feedback · 7/6/5 LATE from + LATE wiper independent of lamp and − LATE unity feedback · 8/9/10 DUCK from + DUCK wiper independent of lamp and − DUCK unity feedback · 14/13/12 SIZE from + SIZEwiper and − SIZE unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 KEYHP from + KEYHPnode and − KEYHP unity feedback · 7/6/5 MIX from + MIXwiper and − MIX unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 3 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
