# P131-Core · 808 Kick Bloom

Drive TRIG from a gate sequencer. Alternate low and high ACC while raising TAIL and keeping BASE at 55 Hz.

BASE selects the settled pole. A limited switch returns inverted output at the T junction. PUNCH changes shunt duty for 4 ms. TONE filters a parallel edge.

**Physical hold. Hardware and listening tests NOT RUN.** [Grouped BOM](P131-Core-bom.md) · [Expanded CSV](P131-Core.csv) · [Common engineering limits](engineering.md)

## Machine trace and departures

[Roland TR-808 Service Notes, first edition, 15 June 1981](https://el34world.com/charts/Schematics/files/Roland/Roland_tr_808_service_manual.pdf), pp. 5–7 (4–6), Fig. 11, Bass Drum and main-board BD block, then p. 9 (8) F–K/28–37. High confidence. Q39/Q40 excite the IC12 pins 1–3 bridge around C41/C42 and R167. VR6 in the other feedback arm changes damping. The accented Q41–43 action bypasses R165 briefly, with R156/C38 setting about 4 ms. At release C39/R161 provides another excitation. The notes describe roughly double frequency for the opening half-cycle. That interval is distinct from the many later cycles of decay.

[Roland 808 controls, updated 8 October 2025](https://support.roland.com/hc/en-us/articles/201963539-TR-808-Technical-Specifications), Instruments and Controls, BD row, lists Level, Tone and Decay. VR5 colours the return before VR4 level. Here fixed output scaling replaces Level, TONE colours a parallel strike only and TAIL changes feedback. BASE exposes the resting pole. PUNCH scales the brief frequency change and omits the internal second injection so an external double strike stays identifiable. Patch ACC replaces shared accent. All additional jacks and SPAN are new. [P076 Heel & Toe](../C16/P076-Core.md) schedules a release answer from held time. This kick only strikes on rises.

## Voice path

```mermaid
flowchart LR
  n0["TRIG + ACC"]
  n1["pulse and 4 ms timer"]
  n0 --> n1
  n2["BASE + PUNCH"]
  n3["shunt duty"]
  n2 --> n3
  n1 --> n3
  n4["Bass T"]
  n3 --> n4
  n1 --> n4
  n5["inverter × TAIL"]
  n4 --> n5
  n5 --> n4
  n6["ADC L"]
  n4 --> n6
  n7["mix"]
  n6 --> n7
  n8["TONE low-pass"]
  n1 --> n8
  n8 --> n7
  n9["DAC L to OUT"]
  n7 --> n9
```

Use 40 + 25 BASE Hz at rest, with controls normalized 0…1. At ACC fraction a use gain h = 0.55 + 0.45a. Pulse GPIO8 high for 720h µs. For the first 4 ms multiply frequency by 1 + 0.45a PUNCH. Return to the same calibrated baseline with no second pulse. Set t from 0.90 TAIL. Nominal amplitude time spans 30…121 ms, roughly 0.21…0.84 s to −60 dB. The 4 ms change is independent of that tail. Combine 0.60 × captured Y/3 V with 0.12h times a 0.5 ms unit pulse filtered by a 300…4500 Hz one-pole. Align the attack with capture. A generic swept sine would lose the second-hit phase interaction.

## Performance controls

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iTRIG | TRIG | input | patch | Strike on qualified rise, release rearms | 0…5 V, high and low ≥1 ms | 0 V | 100 kΩ shunt, 100 kΩ series, 1 MΩ feedback | — | jackTRIG |
| iACC | ACC | input | patch | Sample dynamics on TRIG, no independent strike | 0…5 V gives 0.55…1 gain | 0 V | 1 MΩ shunt, 4.7 kΩ series, source ≤100 Ω | — | jackACC |
| kBASE | BASE | continuous | secondary | Resting tank frequency | 40…65 Hz | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkBASE |
| sTAIL | TAIL | unipolar fader | live | Increase regenerative feedback after and during onset | 0…0.90 return duty | Up increases | 10 kΩ linear, wiper 2 independently buffered | Red tracks manual travel only, B positive, E negative, L free | track.panel |
| kTONE | TONE | continuous | secondary | Brighten the parallel strike | 300…4500 Hz low-pass | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkTONE |
| kPUNCH | PUNCH | continuous | live | Shorten the initial tank time constant | 1…1.45× frequency for 4 ms at full ACC | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkPUNCH |
| oOUT | OUT | output | patch | Complete voice after mix and ceiling | ±3.52 V peak nominal limit | Quiet after settling | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — | partoOUT |

## States and exceptions

| Condition | Action |
| --- | --- |
| Timing | Two consecutive 125 µs observations per gate level. Require 1 ms high and low. Leave ACC stable from 2 ms before through 1 ms after the edge. |
| Startup | Mute downstream. Start clocks with RESET low for 50 ms, wait 100 ms after release and require low TRIG before arming. |
| Reset | Add new pulse to remaining energy and restart onset. |
| Simultaneous | One event per qualified rise. Sample the last complete control scan. |
| Clipping | Limit audio words to ±0.80 FS. Record limiter activity. Reject repeated analog clipping or uncontrolled ringing. |
| Inactive | OUT silent after release. Unpatched TRIG stays low, unpatched ACC gives a playable 55% strike. |
| Failure | A long return may sustain itself or a second pulse may cancel the first peak. Loss of clocks or invalid calibration requires mute and reinitialization. |
| Recovery | Clear event state, park outputs and reapply both rails after fault removal. Recheck calibration, settle and rearm only after low. |
| Impedance | Use ≤100 Ω sources, ≥100 kΩ loads and ≤1 nF cables. See control rows for the switch and driver model. |
| Depth with cable | Reserve 10 mm front shoulder + 12 mm posts + 22 mm rear hardware + 14 mm ribbon bend = 58 mm. Fit unverified. |
| Processing | RP2354B, 120 MHz, 16-frame DMA at 46875 frames/s. 24-bit I²S, 32-bit slots. SWD service with reset held. BASE selects the settled pole. A limited switch returns inverted output at the T junction. PUNCH changes shunt duty for 4 ms. TONE filters a parallel edge. |

## Hardware paths

```mermaid
flowchart LR
  n0["rack"]
  n1["hands"]
  n0 -->|"VCC · supply · mate0"| n1
  n0 -->|"VEE · supply · mate0"| n1
  n0 -->|"GND · supply · mate0"| n1
  n0 -->|"+REF · supply · mate3"| n1
  n0 -->|"GND · supply · mate3"| n1
  n2["send"]
  n1 -->|"VCC VEE GND · power"| n2
  n3["path"]
  n0 -->|"VCC VEE GND +REF · power"| n3
  n4["clock"]
  n0 -->|"VCC GND · power"| n4
  n4 -->|"3V2 RESET MCLK BCLK LRCK DAC · power and digital interface"| n3
  n3 -->|"ADC and scan bank · I²S and 0…3 V"| n4
  n4 -->|"3V2 · collector supply · mate10"| n1
  n4 -->|"GND · collector supply · mate10"| n1
  n5["local"]
  n0 -->|"VCC GND · supply"| n5
  n5 -->|"VA GND · 5 V analog power"| n3
  n1 -->|"TRIGQ · 3V2 logic · mate14"| n4
  n1 -->|"GND · 3V2 logic · mate14"| n4
  n1 -->|"ACC · buffered analog · mate16"| n3
  n1 -->|"BASE · buffered analog · mate16"| n3
  n1 -->|"GND · buffered analog · mate16"| n3
  n1 -->|"TAIL · buffered analog · mate19"| n3
  n1 -->|"TONE · buffered analog · mate19"| n3
  n1 -->|"GND · buffered analog · mate19"| n3
  n1 -->|"PUNCH · buffered analog · mate22"| n3
  n1 -->|"GND · buffered analog · mate22"| n3
  n3 -->|"OUT · line drive · mate24"| n2
  n3 -->|"GND · line drive · mate24"| n2
  n6["tank"]
  n0 -->|"VCC VEE GND · power"| n6
  n4 -->|"GPIO8 · Pulse 3V2"| n6
  n4 -->|"GPIO10 · Tune 3V2"| n6
  n4 -->|"GPIO12 · Tail 3V2"| n6
  n6 -->|"BassTap · filtered analog"| n3
```

| Block | Board | Domain | Function | Topology | Instances |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect rack entry and establish reference | Shrouded bus, PTCs, series Schottkys, bulk storage and REF5050 with inverse | 20 |
| hands | front | mixed | Sense patch and travel | Switched jack normals, Schmitt comparators, followers and lamp current servo | 37 |
| send | front | analog | Isolate patch leads | Unity follower before 1.5 kΩ | 6 |
| clock | engine | logic | Capture strikes and service the voice | RP2354B, crystal, integrated flash, local regulators, RUN, BOOT and SWD | 55 |
| local | engine | power | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | engine | mixed | Convert controls and sound | PCM3060 in single-ended hardware mode, local bias and inverting returns | 51 |
| tank | engine | analog | Ring the physical bridges | Capacitive T with 1 MΩ bridge, returned inverted voltage and switched conductance | 26 |

| Link | Mates | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | 3V2, GND, NC |
| mate14 | mate14.plug ↔ mate14.socket | TRIGQ, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | ACC, BASE, GND |
| mate19 | mate19.plug ↔ mate19.socket | TAIL, TONE, GND |
| mate22 | mate22.plug ↔ mate22.socket | PUNCH, GND, NC |
| mate24 | mate24.plug ↔ mate24.socket | OUT, GND, NC |

## Calculated limits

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
| Required shunt minimum | Gmin × .99 Rs − .005 | 0.05495 duty | Gmin uses minimum Rb and C, maximum feed and feedback conductance, zero damping credit. |
| Required shunt maximum | Gmax × (1.01 Rs + 250) + .005 | 0.78735 duty | Gmax uses maximum Rb and C, upper bound on unregenerated damping and no feedback load credit. |
| Shunt at 40 Hz, return 0 | (Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120) | 0.08405 duty | Nominal 120 Ω switch. Raw corner grid 36.34…44.16 Hz. Calibrate per bridge. |
| Shunt at 65 Hz, return 0 | (Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120) | 0.28903 duty | Nominal 120 Ω switch. Raw corner grid 59.39…71.34 Hz. Calibrate per bridge. |
| Shunt at 94.25 Hz, return 0 | (Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120) | 0.65277 duty | Nominal 120 Ω switch. Raw corner grid 86.26…103.24 Hz. Calibrate per bridge. |
| Decay at return 0 | 1000 Rb C / (1 − 51t/61) | 30.0 ms | Amplitude 1/e. Separate from the short frequency change. |
| Shunt at 40 Hz, return 0.9 | (Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120) | 0.07803 duty | Nominal 120 Ω switch. Raw corner grid 36.39…44.10 Hz. Calibrate per bridge. |
| Shunt at 65 Hz, return 0.9 | (Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120) | 0.28301 duty | Nominal 120 Ω switch. Raw corner grid 59.42…71.30 Hz. Calibrate per bridge. |
| Shunt at 94.25 Hz, return 0.9 | (Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120) | 0.64675 duty | Nominal 120 Ω switch. Raw corner grid 86.29…103.22 Hz. Calibrate per bridge. |
| Decay at return 0.9 | 1000 Rb C / (1 − 51t/61) | 121.19205 ms | Amplitude 1/e. Separate from the short frequency change. |
| PWM pole error | max &#124;switched frequency / target − 1&#124; × 100 | 0.04188 % | Ideal same-edge PWM, 3840 ticks, endpoint grid. No analog delay or charge injection. |
| PWM decay | max √det(period transition) | 0.99974 ratio/period | Require complex pair strictly inside unit circle. Check switching artefacts on bench. |
| Slowest corner | 1000 / min(α) | 158.46399 ms | Sampled component extremes under the stated averaged model. Check switching residue independently. |
| Single pulse scale | 3.208 × 0.00072 / (51000 × 3e-08) | 1.50965 V | Initial slope times duration at full accent from rest. Accumulated energy can exceed this. |
| Tank capture | 5 × (10 ∥ 10) / (20 + (10 ∥ 10)) | 1 V peak | Reject above 5 V tank peak. Nominal 1.5 V peak ADC leaves 0.5 V. Check impedance and bias. |
| PUNCH window | 125 × 3840 / 120000 | 4 ms | 125 whole 31.25 kHz periods |
| Trip up | 5/3 × 1.1 | 1.83333 V | Nominal zero collector low. |
| Trip down | 5/3 × 1.1 − .1 × 3.208 | 1.51253 V | Unloaded pull-up approximation. |
| ADC settling | 1.01 × 1.05 × 5000 × 10 nF × ln(8192) | 477.80368 µs | Worst passive full-scale step to ½ LSB, neglect aperture and cable. |
| ADC spare | 8 − 5 | 3 inputs | GPIO40 onward in order ACC, BASE, TAIL, TONE, PUNCH. |
| Pitch quantization | 3.208 / 4096 / 2.5 | 0.00031 travel/code | Ideal calibrated full stroke, excludes noise. |
| Output ceiling | .8 × 2 × 22/10 × 100/101.5 | 3.46798 V peak | Nominal 100 kΩ load, 1.5 kΩ series. AC passband only. |
| Ballast fault | 24² / (1500 × .99) | 0.38788 W | Opposed rails. Verify thermal and driver SOA before any forced fault. |
| Block deadline | 120e6 × 16/46875 | 40960 cycles | One core. Reserve 10240 for IO, arbitration and schedule jitter. |
| Compute slack | 30720 − 16 × 1320 | 9600 cycles/block | Target allocation including variant, no benchmark. See engineering notes. |
| Conversion and buffers | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | Full duplex estimate. Excludes edge qualification, analog filters and PWM scheduling. |
| Converted load | (5.30 × 38 + 4.75 × 58)/(.8 × 11.3) | 52.75442 mA | Conditional ceilings, 80% efficiency on each buck. Recheck light load and heat. |
| Reference | .63 + .063 × 3 + 1.3 | 2.119 mA | Track minima plus threshold, bias legs and inverter reserve. |
| Positive rail | 23.1 + 52.75442 + 2.1190 + 2.31 + 1.2 + 7 | 88.48342 mA | ICs, converters, reference load, light, reference IQ and drive. |
| Negative rail | 23.1 + 7 + 1 | 31.1 mA | IC allocation, drive and bias reserve, magnitude. |
| PTC margin | 96 − 88.48342 | 7.51658 mA | Provisional continuous screen at 50 °C. Check startup separately. |

## Proposed experiment

A long return may sustain itself or a second pulse may cancel the first peak.

Sweep TAIL at both BASE limits, compare 0 and 5 V ACC, then inject a second hit 2 ms (near the initial peak) and separately 4.5 ms after the first at 55 Hz with PUNCH zero. Inspect tank and OUT independently.

At full TAIL require 80…170 ms fitted time constant, no growth after the pair, full accent first peak ≥1.4× low, both injection pulses present and |Y| below 5 V.

## Package allocation

209 fitted proposals in 167 groups. All assembly routes remain unresolved. The CSV gives terminals, exact ordering fields, ratings, sources and open tests per physical instance.

| IC | Used | Parked | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/track plus wiper, minus E, drive B | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| codec | 20 Left VOUTL+ to OUT · 25 VINL captures BassLP | 26 VINR AC grounded, ignore samples · 18 Right channel zero words, leave VOUTR+ open | codecdec0, codecdec1 |
| sendlow1 | 1/2/3 OUTDrive from + OUT and − OUTDrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 BassLP from + BassTap and − BassLP unity feedback · 7/6/5 OUT from + GND and − OUT virtual ground | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 ACC from + ACCsense and − ACC unity feedback · 7/6/5 BASE from + BASETap and − BASE unity feedback · 8/9/10 TAIL from + track.panel wiper 2 and − TAIL unity feedback · 14/13/12 TONE from + TONETap and − TONE unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 PUNCH from + PUNCHTap and − PUNCH unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 TRIGQ to GPIO6, + TRIGsense, − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |
| tankamp1 | 1/2/3 BassY from + GND and − BassN · 7/6/5 BassAnti from + GND and − BassNeg | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | tankamp1VCC, tankamp1VEE |
| tankmux1 | 3/1/2 BassFoot through switch high on GPIO10 to GND · 14/16/15 BassAnti through switch high on GPIO12 to BassReturn | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | tankmux1VCC, tankmux1VEE |

## Evidence gaps beyond assembly

| MPN | Field | Consequence | Resolution |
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
| PCM3060PWR | supplier refresh | DigiKey returned an HTTP 403 challenge on 2026-12-29. Only earlier order evidence is available. | Confirm TI PCM3060PWR PW reel and DigiKey 296-38201-2-ND together before route review. |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Separate obligations

| Class | Item | Count |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 3 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 1 |
| finish | Silver 6 × 9 × 0.5 mm washers | 3 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External grounded 3U host enclosure, fit and rail access open | 1 |
| lead | External TS leads for full patch test | 3 |
