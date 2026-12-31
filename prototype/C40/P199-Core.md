# P199-Core · Paper Rattle

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Compare .4 and .8 normalized crests using calibrated 220 Hz displacement traces at the contact input.

Add excitation to the membrane at f. At each half frame measure compression d=max(0,x−gap) before exchange. Until separation d=0, remember the greatest compression m seen so far, initially zero. Rotate the two complex axes by .4 max(0,d−m) radians, then update m=max(m,d). This transfers motion to the sheet at PAPER×f as the membrane pushes deeper. Recession and an unchanged crest transfer nothing. For a calibrated displacement trace the sum of the rotation angles is .4 times peak compression. A free membrane can peak lower after coupling. Dampen sheet four times faster than membrane and average both displacements. Only the higher crest excites the paper.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p199) · [Research](traces.md) · [Grouped BOM](P199-Core-bom.md) · [Instance CSV](P199-Core.csv)

## Signal and control paths

```text
FRONT → numbered contacts → ENGINE → numbered contacts → FRONT
IN → 4k7 guard → follower → 20k/10k + 1 nF → 10 µF → VINL → ADC
TRIP edges or pull-ups → HITQ GP6
Buffered scans → rail clamps → BASE GP40, GAP GP41, PAPER GP42, TAIL GP43
RP2354B ← ADC GP3 / GP40+ → Add excitation to the membrane at f. At each half frame measure compression d=max(0,x−gap) before exchange. Until separation d=0, remember the greatest compression m seen so far, initially zero. Rotate the two complex axes by .4 max(0,d−m) radians, then update m=max(m,d). This transfers motion to the sheet at PAPER×f as the membrane pushes deeper. Recession and an unchanged crest transfer nothing. For a calibrated displacement trace the sum of the rotation angles is .4 times peak compression. A free membrane can peak lower after coupling. Dampen sheet four times faster than membrane and average both displacements.
Only the higher crest excites the paper.
GP4 → VOUTL+ → 10 µF → −22k/10k → OUT follower → 1k5 → OUT
```

```mermaid
flowchart LR
  rack["engine · rack"]
  hands["front · hands"]
  send["front · send"]
  clock["engine · clock"]
  local["engine · local"]
  path["engine · path"]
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
  hands -->|"INbuf · buffered analog"| path
  hands -->|"BASE · buffered analog"| path
  hands -->|"GAP · buffered analog"| path
  hands -->|"PAPER · buffered analog"| path
  hands -->|"TAIL · buffered analog"| path
  hands -->|"HITQ · 3V2 contact or event"| clock
  path -->|"OUT · audio or envelope"| send
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 33 |
| send | Separate cable loads | Independent followers and 1.5 kΩ per tip | 6 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Convert and condition audio and controls | PCM3060PWR slave with AC coupling and dedicated scan dividers | 46 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | INbuf / BASE / GAP |
| mate18 | mate18.plug | mate18.socket | PAPER / TAIL / NC |
| mate20 | mate20.plug | mate20.socket | HITQ / NC / NC |
| mate21 | mate21.plug | mate21.socket | OUT / NC / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iHIT | HIT | tipHIT | input | Excite the body on a rising edge | 0…5 V, ≥3 V high, ≤0.5 V low, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| iIN | IN | tipIN | input | Inject external audio before resonance | AC ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| kBASE | BASE | partkBASE | continuous | Tune unloaded fundamental 110…550 Hz | 0…5 V track, Tune unloaded fundamental 110…550 Hz | Clockwise increases | 100 kΩ buffered, no click | — |
| sGAP | GAP | partsGAP | unipolar fader | Increase sheet clearance 0…1 | 0…5 V track, Increase sheet clearance 0…1 | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kPAPER | PAPER | partkPAPER | continuous | Tune sheet ratio 1.5…4 | 0…5 V track, Tune sheet ratio 1.5…4 | Clockwise increases | 100 kΩ buffered, no click | — |
| kTAIL | TAIL | partkTAIL | continuous | Lengthen amplitude T60 from 0.1 to 3 s | 0…5 V track, Lengthen amplitude T60 from 0.1 to 3 s | Clockwise increases | 100 kΩ buffered, no click | — |
| oOUT | OUT | partoOUT | output | Main body mix | AC ±3 V peak | Zero idle, TN isolated | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Sample events at 8 kHz. Two highs accept, two lows rearm. Supply ≥1 ms each at the jack. Shorter intervals can still qualify. Debounce maintained switches for 8 ms. |
| Startup | Zero states and DAC words. Hold codec reset 50 ms with clocks and wait 100 ms after release. Arm each edge on low. |
| Reset | Drop queued drives, clear memory and delay lines, restart with current settings. No latent strike. |
| Simultaneous | Fault and reset win. Sample controls, apply vetoes and releases, then add permitted excitation once. Only the higher crest excites the paper. |
| Clipping | Limit normalized input and pickup to ±1. Bound internal energy after injection. Mute on nonfinite state. |
| Inactive | No motion from zero without excitation. Remove drive for decay. Release retained states or reset for silence. |
| Failure | Require .12 rad total by the .8 crest and none at .4, within .0001 rad at 96 kHz. Reject growth in joint energy or further transfer on recession. |
| Recovery | Zero DAC on missed DMA or clock loss. Reset, clear, rearm. Mute downstream during supply changes. |
| Impedance | Source ≤100 Ω. Loads ≥100 kΩ and ≤1 nF each. Scan after buffering. |
| Depth with cable | 10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm bend = 58.3 mm trial. Check enclosure. |
| Processing | 120 MHz RP2354B, 46875 frames/s, stereo 24-bit I²S, 16-frame DMA. Up to 2 simultaneous branches. No firmware. |

## Calculated screens

| Quantity | Expression | Result | Limits |
| --- | --- | --- | --- |
| Audio rail | .768 × (1 + 55.7/10) | 5.04576 V | TPS562208 SLVSD91D §§5.5, 7.2.2. Calculated 4.866…5.229 V corners. Require ≤5.30 V including ripple. |
| VA nominal | 5 × 10 + 1 × .1 | 50.1 µF | Entire direct rail including pin bypass. Verify 20…68 µF effective under bias and temperature. |
| VA lower screen | 50 × .90 × .85 × .60 | 22.95 µF | Exclude bypass credit. Require ≥60% combined retention after initial tolerance and temperature. |
| VA upper screen | (50 + .1 × 1) × 1.10 × 1.15 | 63.3765 µF | No loss assumed. Recheck effective LC, load steps and start-up before accepting the reduced reservoirs. |
| VA charging current | 63.37650 µF × 6 V/ms | 0.38026 A | Conditional ramp ceiling. Allow another 0.65 A for all indirect loads including bias charging. |
| Buck ripple | (12/4)/(3.3 × .45) | 2.0202 A pp | Upper envelope over the ramp. Require effective L ≥3.3 µH and switching ≥450 kHz in this model. |
| Start peak | charging + .65 + ripple/2 | 2.04036 A | Screen at 2.10 A peak against 2.32 A derated. Check actual waveform and hot saturation. |
| Start RMS | sqrt((charging + .65)² + ripple²/12) | 1.18386 A | Triangular envelope. Screen at 1.20 A RMS against 1.60 A derated. Inrush excluded from continuous rail budget. |
| Converter traversal | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | ADC + DAC + two DMA windows, omit ADC for voices and add event arbitration. Excludes analog phase. |
| DAC nominal | 2 × 2.2 × 15/22 | 3 V peak | Negative signed code for positive output. Use 15/22 of FS per normalized unit, before cable. |
| External ADC reserve | 8 − 4 | 4 pins | GPIO40 onward in order BASE, GAP, PAPER, TAIL. Signed CV biased by +REF. Others halved. |
| Direct settle | 5.05 kΩ × 10.5 nF × ln(8192) | 477.80368 µs | 12-bit half-code RC estimate, ignore input leakage and ADC kick. Continuous dedicated pools. |
| Digital inputs | Event and switch count | 1 pins | GP6 HITQ after GP0…5 codec. |
| Nominal radius | 10^(−3/46875) | 0.99985 ratio | T60 = 1 s. Keep unrounded coefficients. |
| Per-frame ceiling | 720 + 2 × 140 | 1000 cycles | Design allocation including both pickups and coincident events. Reject above 1920. |
| State reserve | 2 × 2 × 4096 × 4 + 32768 | 98304 bytes | Two float32 histories per mode plus shared work space. See engineering limits. |
| Reference load | 1.30 + .63 + .063 per knob | 2.119 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 6 + 2.119 + 2.31 + 1.2 + 52.7544 + 7 | 71.38342 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 6 + 8 | 14.0 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 24.61658 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

Check the predicted response under changing excitation. Only the higher crest excites the paper. Keep for velocity-dependent paper noise.

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Compare .4 and .8 normalized crests using calibrated 220 Hz displacement traces at the contact input. Compare against Core at the same root and level.

Require .12 rad total by the .8 crest and none at .4, within .0001 rad at 96 kHz. Reject growth in joint energy or further transfer on recession.

## Physical ledger

175 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 INbuf · 20 OUT | 26 AC ground · 18 Zero word, open | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 OUTdrive from + OUT and − OUTdrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 OUT from + GND and − OUT virtual ground | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbuf from + INsense and − INbuf unity feedback · 7/6/5 BASE from + BASE wiper and − BASE unity feedback · 8/9/10 lampB from + GAP wiper and − lampE · 14/13/12 GAP from + GAP wiper and − GAP unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 PAPER from + PAPER wiper and − PAPER unity feedback · 7/6/5 TAIL from + TAIL wiper and − TAIL unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 HITQ open collector from + HITplus and − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |

| MPN | Open field | Consequence | Resolution |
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
| PCM3060PWR | current supplier evidence | DigiKey refresh returned HTTP 403. Earlier mapping is historical only. | Recheck exact model and packing against 296-38201-2-ND before relying on it |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Excluded from fitted quantities

| Kind | Obligation | Qty |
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
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 3 |
| mechanical | Front and engine substrates, fit on hold | 2 |

## Neighbours

P046 changes the initial spectrum. P182 changes a stopped frequency. This membrane keeps its frequency and hands motion to another object.
