# P135-Core · 808 Cowbell

Pulse TRIG slowly. Raise BASE with RATIO halfway. Hear the first drop before moving EDGE across the pair.

Two free phases share transposition. Each square has its own two-slope gate. EDGE acts after summing.

**Physical hold. Hardware and listening tests NOT RUN.** [Grouped BOM](P135-Core-bom.md) · [Expanded CSV](P135-Core.csv) · [Common engineering limits](engineering.md)

## Machine trace and departures

[Roland TR-808 Service Notes, 15 June 1981](https://el34world.com/charts/Schematics/files/Roland/Roland_tr_808_service_manual.pdf), pp. 6–7 (5–6), CB, CY and voicing block O–Q, p. 13 (12), VG 3116-140 left COWBELL, TP6/TP7. High confidence. Two HD14584 sections with TM1/TM2 also contribute to the six-source metal bank. Sheet annotations of 1.85 and 1.25 ms suggest approximately 541 and 800 Hz, ratio 1.48. Lot annotations limit confidence in a universal interval. Q15 and Q14 gate the two sources separately. R82/C34 across C9 sharpens the first drop. R26/C30 and R27/C31 feed the IC2 frequency-selective sum before VR5.

[Roland specifications, 8 October 2025](https://support.roland.com/hc/en-us/articles/201963539-TR-808-Technical-Specifications), Cow Bell row, lists only Level. Fixed scaling replaces it. Two local free phases replace the shared bank. BASE and RATIO expose pitch relationships, EDGE moves the filter, DEC shapes the later slope. CV, raw pair, choke and first-drop control are new. There is no cymbal or hat dependency. [P080 Clap Room](../C16/P080-Core.md) articulates repeated noise and a room tail. Here two pitched gates open together.

## Voice path

```mermaid
flowchart LR
  n0["BASE"]
  n1["lower square"]
  n0 --> n1
  n2["RATIO product"]
  n0 --> n2
  n3["upper square"]
  n2 --> n3
  n4["TRIG + ACC"]
  n5["two DEC contours"]
  n4 --> n5
  n6["gate 1"]
  n5 --> n6
  n7["gate 2"]
  n5 --> n7
  n1 --> n6
  n3 --> n7
  n8["mix"]
  n6 --> n8
  n7 --> n8
  n9["EDGE band-pass"]
  n8 --> n9
  n10["DAC L to OUT"]
  n9 --> n10
```

Use two local 32-bit free phases with band-limited square tables retaining odd harmonics through 15, normalized to ±1. Round the frequency word to the nearest integer, giving ≤46875/2^33 Hz error per source before clock error. Lower = 410 + 230 BASE Hz, upper = lower × (1.25 + 0.40 RATIO). Use a common clock, calibrate the control inputs and verify residual ratio error ≤0.002 for the five-cent target. The original shared bank would require other voices to be present.

For each gate after a 0.5 ms rise use 0.65 exp(−time/fast) + 0.35 exp(−time/slow), with fast 8 and 12 ms and slow DEC and 0.82 DEC. DEC spans 50…380 ms. Restart from the current gain on each hit, targeting h = 0.55 + 0.45 ACC/5 V. Mix at 0.32 per gated carrier. Use unity-centre band-pass with Q 1.2, analogue prototype (sω/Q)/(s²+sω/Q+ω²) bilinear transformed with centre prewarped to 550…1800 Hz by EDGE. Bound the output separately and measure overshoot.

## Performance controls

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iTRIG | TRIG | input | patch | Strike on qualified rise, release rearms | 0…5 V, high and low ≥1 ms | 0 V | 100 kΩ shunt, 100 kΩ series, 1 MΩ feedback | — | jackTRIG |
| iACC | ACC | input | patch | Sample dynamics on TRIG, no independent strike | 0…5 V gives 0.55…1 gain | 0 V | 1 MΩ shunt, 4.7 kΩ series, source ≤100 Ω | — | jackACC |
| kBASE | BASE | continuous | secondary | Transpose the free-running pair together | 410…640 Hz lower | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkBASE |
| sRATIO | RATIO | unipolar fader | live | Detune upper square against lower | 1.25…1.65× | Up increases | 10 kΩ linear, wiper 2 independently buffered | Red tracks manual travel only, B positive, E negative, L free | track.panel |
| kEDGE | EDGE | continuous | live | Move the mixed band-pass upward | 550…1800 Hz centre | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkEDGE |
| kDEC | DEC | continuous | secondary | Lengthen the slower fall | 50…380 ms time constant | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkDEC |
| oOUT | OUT | output | patch | Complete voice after mix and ceiling | ±3.52 V peak nominal limit | Quiet after settling | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — | partoOUT |

## States and exceptions

| Condition | Action |
| --- | --- |
| Timing | Two consecutive 125 µs observations per gate level. Require 1 ms high and low. Leave ACC stable from 2 ms before through 1 ms after the edge. |
| Startup | Mute downstream. Start clocks with RESET low for 50 ms, wait 100 ms after release and require low TRIG before arming. |
| Reset | Restart attacks from current gains. Keep both phases running. |
| Simultaneous | One event per qualified rise. Sample the last complete control scan. |
| Clipping | Limit audio words to ±0.80 FS. Record limiter activity. Reject repeated analog clipping or uncontrolled ringing. |
| Inactive | OUT silent after release. Unpatched TRIG stays low, unpatched ACC gives a playable 55% strike. |
| Failure | One phase may drift independently or a running carrier may leak through closed gates. Loss of clocks or invalid calibration requires mute and reinitialization. |
| Recovery | Clear event state, park outputs and reapply both rails after fault removal. Recheck calibration, settle and rearm only after low. |
| Impedance | Use ≤100 Ω sources, ≥100 kΩ loads and ≤1 nF cables. See control rows for the switch and driver model. |
| Depth with cable | Reserve 10 mm front shoulder + 12 mm posts + 22 mm rear hardware + 14 mm ribbon bend = 58 mm. Fit unverified. |
| Processing | RP2354B, 120 MHz, 16-frame DMA at 46875 frames/s. 24-bit I²S, 32-bit slots. SWD service with reset held. Two free phases share transposition. Each square has its own two-slope gate. EDGE acts after summing. |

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
  n1 -->|"RATIO · buffered analog · mate19"| n3
  n1 -->|"EDGE · buffered analog · mate19"| n3
  n1 -->|"GND · buffered analog · mate19"| n3
  n1 -->|"DEC · buffered analog · mate22"| n3
  n1 -->|"GND · buffered analog · mate22"| n3
  n3 -->|"OUT · line drive · mate24"| n2
  n3 -->|"GND · line drive · mate24"| n2
```

| Block | Board | Domain | Function | Topology | Instances |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect rack entry and establish reference | Shrouded bus, PTCs, series Schottkys, bulk storage and REF5050 with inverse | 20 |
| hands | front | mixed | Sense patch and travel | Switched jack normals, Schmitt comparators, followers and lamp current servo | 37 |
| send | front | analog | Isolate patch leads | Unity follower before 1.5 kΩ | 6 |
| clock | engine | logic | Capture strikes and service the voice | RP2354B, crystal, integrated flash, local regulators, RUN, BOOT and SWD | 55 |
| local | engine | power | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | engine | mixed | Convert controls and sound | PCM3060 in single-ended hardware mode, local bias and inverting returns | 47 |

| Link | Mates | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | 3V2, GND, NC |
| mate14 | mate14.plug ↔ mate14.socket | TRIGQ, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | ACC, BASE, GND |
| mate19 | mate19.plug ↔ mate19.socket | RATIO, EDGE, GND |
| mate22 | mate22.plug ↔ mate22.socket | DEC, GND, NC |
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
| Upper square | 640 × 1.65 | 1056.0 Hz | Maximum including allowed modulation. |
| Highest retained partial | 15 × 640 × 1.65 | 15840.0 Hz | Before modulation. Verify spectral images. |
| Trip up | 5/3 × 1.1 | 1.83333 V | Nominal zero collector low. |
| Trip down | 5/3 × 1.1 − .1 × 3.208 | 1.51253 V | Unloaded pull-up approximation. |
| ADC settling | 1.01 × 1.05 × 5000 × 10 nF × ln(8192) | 477.80368 µs | Worst passive full-scale step to ½ LSB, neglect aperture and cable. |
| ADC spare | 8 − 5 | 3 inputs | GPIO40 onward in order ACC, BASE, RATIO, EDGE, DEC. |
| Pitch quantization | 3.208 / 4096 / 2.5 | 0.00031 travel/code | Ideal calibrated full stroke, excludes noise. |
| Output ceiling | .8 × 2 × 22/10 × 100/101.5 | 3.46798 V peak | Nominal 100 kΩ load, 1.5 kΩ series. AC passband only. |
| Ballast fault | 24² / (1500 × .99) | 0.38788 W | Opposed rails. Verify thermal and driver SOA before any forced fault. |
| Block deadline | 120e6 × 16/46875 | 40960 cycles | One core. Reserve 10240 for IO, arbitration and schedule jitter. |
| Compute slack | 30720 − 16 × 1820 | 1600 cycles/block | Target allocation including variant, no benchmark. See engineering notes. |
| Conversion and buffers | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | Full duplex estimate. Excludes edge qualification, analog filters and PWM scheduling. |
| Converted load | (5.30 × 38 + 4.75 × 58)/(.8 × 11.3) | 52.75442 mA | Conditional ceilings, 80% efficiency on each buck. Recheck light load and heat. |
| Reference | .63 + .063 × 3 + 1.3 | 2.119 mA | Track minima plus threshold, bias legs and inverter reserve. |
| Positive rail | 17.0 + 52.75442 + 2.1190 + 2.31 + 1.2 + 7 | 82.38342 mA | ICs, converters, reference load, light, reference IQ and drive. |
| Negative rail | 17.0 + 7 + 1 | 25.0 mA | IC allocation, drive and bias reserve, magnitude. |
| PTC margin | 96 − 82.38342 | 13.61658 mA | Provisional continuous screen at 50 °C. Check startup separately. |

## Proposed experiment

One phase may drift independently or a running carrier may leak through closed gates.

Measure both periods in service observation at three BASE positions and both ratio stops. Verify individual envelopes and capture idle OUT after ten slow time constants.

Interval error <5 cents after calibration, early drops 8 and 12 ms within 5%, idle below 5 mV RMS into 100 kΩ.

## Package allocation

179 fitted proposals in 137 groups. All assembly routes remain unresolved. The CSV gives terminals, exact ordering fields, ratings, sources and open tests per physical instance.

| IC | Used | Parked | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/track plus wiper, minus E, drive B | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| codec | 20 Left VOUTL+ to OUT | 25 VINL AC grounded, ignore samples · 26 VINR AC grounded, ignore samples · 18 Right channel zero words, leave VOUTR+ open | codecdec0, codecdec1 |
| sendlow1 | 1/2/3 OUTDrive from + OUT and − OUTDrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 OUT from + GND and − OUT virtual ground | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 ACC from + ACCsense and − ACC unity feedback · 7/6/5 BASE from + BASETap and − BASE unity feedback · 8/9/10 RATIO from + track.panel wiper 2 and − RATIO unity feedback · 14/13/12 EDGE from + EDGETap and − EDGE unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 DEC from + DECTap and − DEC unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 TRIGQ to GPIO6, + TRIGsense, − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |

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
