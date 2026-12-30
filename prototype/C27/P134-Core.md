# P134-Core · 909 Snare Snap

Strike alternating accents. Sweep SNAP upward with DEC short, then move TONE to isolate the shorter bright wire.

Two reset phase paths share BEND and independent loudness slopes. SNAP sets total wire gain, TONE weights filtered branches.

**Physical hold. Hardware and listening tests NOT RUN.** [Grouped BOM](P134-Core-bom.md) · [Expanded CSV](P134-Core.csv) · [Common engineering limits](engineering.md)

## Machine trace and departures

[Roland TR-909 Service Notes, 15 June 1984](https://www.polynominal.com/site/studio/gear/drum/roland-tr909/roland-tr909-service-manual.pdf), p. 4 (3) K–M, pp. 5–6 (4–5), Accent & Trig, Snare Drum, Snappy and noise paragraphs, p. 11 (10), VG 73133090 O–R/1–13 and NOISE near K/15. High confidence in reset and branch separation. Q39/Q40, D62 and Q44 force IC37/C69 to a known start. IC38/C71 starts with it. IC35/36 impart a short pitch contour. Separate shaped returns through Q50/Q51 meet the wires at IC40b. IC31 drives cascaded IC32/33, seeded at power-up via D48. The text identifies complementary IC39 paths with separate levels and contours. The block drawing also shows shared upstream filtering. Exact corner frequencies and logic sequence are left open.

[Roland specifications, 8 October 2025](https://support.roland.com/hc/en-us/articles/201921899-TR-909-Technical-Specifications), Snare Drum row, and [owner manual](https://cdn.roland.com/assets/media/pdf/TR-909_OM.pdf), printed pp. 7–8 (5–6), give Level, Tune, Tone and Snappy. Here Level is fixed. TUNE, TONE and SNAP target pitch, wire brightness and amount. BEND and DEC independently expose shell behaviour. The new local shift source, split, monitor, accent break and clock control have no factory-setting claim. Both wire branches start once per strike, unlike the crest response in [P077](../C16/P077-Core.md) and the repeated bursts in [P080](../C16/P080-Core.md).

## Voice path

```mermaid
flowchart LR
  n0["TRIG + ACC"]
  n1["common reset"]
  n0 --> n1
  n2["TUNE + BEND"]
  n1 --> n2
  n3["low phase"]
  n2 --> n3
  n4["upper phase"]
  n2 --> n4
  n5["DEC shell"]
  n3 --> n5
  n4 --> n5
  n6["mix"]
  n5 --> n6
  n7["shift noise"]
  n8["LP long"]
  n7 --> n8
  n9["HP short"]
  n7 --> n9
  n10["wire envelopes"]
  n1 --> n10
  n10 --> n8
  n10 --> n9
  n11["TONE × SNAP"]
  n8 --> n11
  n9 --> n11
  n11 --> n6
  n12["DAC L to OUT"]
  n6 --> n12
```

At one strike reset two rising zero-phase triangles together. Target lower frequency (130 + 110 TUNE) × 2^(9 BEND exp(−time/7 ms)/12), upper 1.47 times that. Shape each with the rounded table at drive 1.5. Mix 60/40 with DEC and 0.75 DEC exponential times and scale by 0.40h. A 16-frame complementary handover suppresses discontinuities. Noise keeps running across strikes. Use a local nonzero 23-stage shift source with XOR taps 23 and 18 shifted toward stage 23, feedback into stage 1, bipolar last bit. Seed one at reset, monitor zero and reseed on fault. Use this local generator also for P132 and P133 at one step per frame. No period or spectral-flatness claim follows from register length.

Here schedule 24 ksteps/s by default with a fractional accumulator, holding between advances. Both branches read the same bit. Low-pass at 1650 Hz under a 115 ms contour and high-pass at 4750 Hz under a 42 ms contour. Use first-order bilinear poles with prewarping, bound each result to ±1 and interpolate with TONE. Use h = 0.55 + 0.45 ACC/5 V for shell and wire unless overridden below. Multiply the result by 0.35 SNAP × wire accent and add to the shells. One common VCA would defeat this isolation. Check low-rate hold images, tonal repeats and clock coupling at SNAP zero.

## Performance controls

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iTRIG | TRIG | input | patch | Strike on qualified rise, release rearms | 0…5 V, high and low ≥1 ms | 0 V | 100 kΩ shunt, 100 kΩ series, 1 MΩ feedback | — | jackTRIG |
| iACC | ACC | input | patch | Sample dynamics on TRIG, no independent strike | 0…5 V gives 0.55…1 gain | 0 V | 1 MΩ shunt, 4.7 kΩ series, source ≤100 Ω | — | jackACC |
| kTUNE | TUNE | continuous | secondary | Set lower oscillator landing pitch | 130…240 Hz | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkTUNE |
| kBEND | BEND | continuous | live | Increase pitch kick on both modes | 0…9 semitones | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkBEND |
| sSNAP | SNAP | unipolar fader | live | Raise summed wire contribution | 0…1 | Up increases | 10 kΩ linear, wiper 2 independently buffered | Red tracks manual travel only, B positive, E negative, L free | track.panel |
| kTONE | TONE | continuous | secondary | Shift wire weight toward the short bright branch | 0…1 bright fraction | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkTONE |
| kDEC | DEC | continuous | secondary | Lengthen shell decay independently | 30…240 ms time constant | Clockwise increases | 100 kΩ linear, buffered, no detent | — | partkDEC |
| oOUT | OUT | output | patch | Complete voice after mix and ceiling | ±3.52 V peak nominal limit | Quiet after settling | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — | partoOUT |

## States and exceptions

| Condition | Action |
| --- | --- |
| Timing | Two consecutive 125 µs observations per gate level. Require 1 ms high and low. Leave ACC stable from 2 ms before through 1 ms after the edge. |
| Startup | Mute downstream. Start clocks with RESET low for 50 ms, wait 100 ms after release and require low TRIG before arming. |
| Reset | Reset both phases and contours together. Keep shifting noise. |
| Simultaneous | One event per qualified rise. Sample the last complete control scan. |
| Clipping | Limit audio words to ±0.80 FS. Record limiter activity. Reject repeated analog clipping or uncontrolled ringing. |
| Inactive | OUT silent after release. Unpatched TRIG stays low, unpatched ACC gives a playable 55% strike. |
| Failure | Near-coincident commands may reset only one oscillator or advance the noise twice. Loss of clocks or invalid calibration requires mute and reinitialization. |
| Recovery | Clear event state, park outputs and reapply both rails after fault removal. Recheck calibration, settle and rearm only after low. |
| Impedance | Use ≤100 Ω sources, ≥100 kΩ loads and ≤1 nF cables. See control rows for the switch and driver model. |
| Depth with cable | Reserve 10 mm front shoulder + 12 mm posts + 22 mm rear hardware + 14 mm ribbon bend = 58 mm. Fit unverified. |
| Processing | RP2354B, 120 MHz, 16-frame DMA at 46875 frames/s. 24-bit I²S, 32-bit slots. SWD service with reset held. Two reset phase paths share BEND and independent loudness slopes. SNAP sets total wire gain, TONE weights filtered branches. |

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
  n1 -->|"TUNE · buffered analog · mate16"| n3
  n1 -->|"GND · buffered analog · mate16"| n3
  n1 -->|"BEND · buffered analog · mate19"| n3
  n1 -->|"SNAP · buffered analog · mate19"| n3
  n1 -->|"GND · buffered analog · mate19"| n3
  n1 -->|"TONE · buffered analog · mate22"| n3
  n1 -->|"DEC · buffered analog · mate22"| n3
  n1 -->|"GND · buffered analog · mate22"| n3
  n3 -->|"OUT · line drive · mate25"| n2
  n3 -->|"GND · line drive · mate25"| n2
```

| Block | Board | Domain | Function | Topology | Instances |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect rack entry and establish reference | Shrouded bus, PTCs, series Schottkys, bulk storage and REF5050 with inverse | 20 |
| hands | front | mixed | Sense patch and travel | Switched jack normals, Schmitt comparators, followers and lamp current servo | 38 |
| send | front | analog | Isolate patch leads | Unity follower before 1.5 kΩ | 6 |
| clock | engine | logic | Capture strikes and service the voice | RP2354B, crystal, integrated flash, local regulators, RUN, BOOT and SWD | 55 |
| local | engine | power | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | engine | mixed | Convert controls and sound | PCM3060 in single-ended hardware mode, local bias and inverting returns | 51 |

| Link | Mates | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | 3V2, GND, NC |
| mate14 | mate14.plug ↔ mate14.socket | TRIGQ, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | ACC, TUNE, GND |
| mate19 | mate19.plug ↔ mate19.socket | BEND, SNAP, GND |
| mate22 | mate22.plug ↔ mate22.socket | TONE, DEC, GND |
| mate25 | mate25.plug ↔ mate25.socket | OUT, GND, NC |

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
| Upper reset frequency | 240 × 1.47 × 2^(9/12) | 593.33651 Hz | Both phases reset together. Both pitches bend. |
| Trip up | 5/3 × 1.1 | 1.83333 V | Nominal zero collector low. |
| Trip down | 5/3 × 1.1 − .1 × 3.208 | 1.51253 V | Unloaded pull-up approximation. |
| ADC settling | 1.01 × 1.05 × 5000 × 10 nF × ln(8192) | 477.80368 µs | Worst passive full-scale step to ½ LSB, neglect aperture and cable. |
| ADC spare | 8 − 6 | 2 inputs | GPIO40 onward in order ACC, TUNE, BEND, SNAP, TONE, DEC. |
| Pitch quantization | 3.208 / 4096 / 2.5 | 0.00031 travel/code | Ideal calibrated full stroke, excludes noise. |
| Output ceiling | .8 × 2 × 22/10 × 100/101.5 | 3.46798 V peak | Nominal 100 kΩ load, 1.5 kΩ series. AC passband only. |
| Ballast fault | 24² / (1500 × .99) | 0.38788 W | Opposed rails. Verify thermal and driver SOA before any forced fault. |
| Block deadline | 120e6 × 16/46875 | 40960 cycles | One core. Reserve 10240 for IO, arbitration and schedule jitter. |
| Compute slack | 30720 − 16 × 1780 | 2240 cycles/block | Target allocation including variant, no benchmark. See engineering notes. |
| Conversion and buffers | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | Full duplex estimate. Excludes edge qualification, analog filters and PWM scheduling. |
| Converted load | (5.30 × 38 + 4.75 × 58)/(.8 × 11.3) | 52.75442 mA | Conditional ceilings, 80% efficiency on each buck. Recheck light load and heat. |
| Reference | .63 + .063 × 4 + 1.3 | 2.182 mA | Track minima plus threshold, bias legs and inverter reserve. |
| Positive rail | 17.0 + 52.75442 + 2.1820 + 2.31 + 1.2 + 7 | 82.44642 mA | ICs, converters, reference load, light, reference IQ and drive. |
| Negative rail | 17.0 + 7 + 1 | 25.0 mA | IC allocation, drive and bias reserve, magnitude. |
| PTC margin | 96 − 82.44642 | 13.55358 mA | Provisional continuous screen at 50 °C. Check startup separately. |

## Proposed experiment

Near-coincident commands may reset only one oscillator or advance the noise twice.

Use two edges within one qualification window, then two with a full 1 ms low. Compare oscillator start indices and the noise counter. Sweep DEC at both SNAP stops.

Exactly one then two starts, zero frame skew, uninterrupted noise sequence. Wire decay varies <2% with DEC, no residual wire above −50 dBFS at SNAP zero.

## Package allocation

184 fitted proposals in 142 groups. All assembly routes remain unresolved. The CSV gives terminals, exact ordering fields, ratings, sources and open tests per physical instance.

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
| handsslow1 | 1/2/3 ACC from + ACCsense and − ACC unity feedback · 7/6/5 TUNE from + TUNETap and − TUNE unity feedback · 8/9/10 BEND from + BENDTap and − BEND unity feedback · 14/13/12 SNAP from + track.panel wiper 2 and − SNAP unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 TONE from + TONETap and − TONE unity feedback · 7/6/5 DEC from + DECTap and − DEC unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 4 |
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
