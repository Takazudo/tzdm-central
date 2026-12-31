# P256-Core · Twin Convolver

Can I play the difference between two recorded impacts without losing the last tap? Pulse TAKE on two short sounds at IR. Excite IN with sparse impulses, LEN 513, TAPER zero and MORPH initially zero. Sweep MORPH across two captured impulses.

Prefer for shape recall because endpoints can be compared tap by tap.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p256) · [Research](traces.md) · [Grouped BOM](P256-Core-bom.md) · [Instance CSV](P256-Core.csv)

## Signal and control paths

```text
AC IN, IR → 20k/10k and RF shunt → 10µ coupling → VIN → GP3
DC LEN, MORPH, TAPER → buffered 1:2 dividers → GP40 upward
Events and contacts TAKEQ → GP6 upward → state latch
GP4 → VOUT+ → 10µ → −22k/10k → OUT
PWM → two buffered 47µs poles → ×2 → unused
GPIO → ×2 → parked
Active outputs → individual unity drivers → 1.5k → tips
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
  hands -->|"IRbuf · buffered analog"| path
  hands -->|"LEN · buffered analog"| path
  hands -->|"MORPH · buffered analog"| path
  hands -->|"TAPER · buffered analog"| path
  hands -->|"TAKEQ · 3V2 contact or event"| clock
  path -->|"OUT · conditioned output"| send
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 36 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 6 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Condition controls and convert active signals | PCM3060PWR plus direct ADC and dedicated output stages | 46 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | INbuf / IRbuf / LEN |
| mate18 | mate18.plug | mate18.socket | MORPH / TAPER / NC |
| mate20 | mate20.plug | mate20.socket | TAKEQ / NC / NC |
| mate21 | mate21.plug | mate21.socket | OUT / NC / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | tipIN | input | Analysis audio | AC ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iIR | IR | tipIR | input | Record impulse shape | AC ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iTAKE | TAKE | tipTAKE | input | Start one kernel | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kLEN | LEN | partkLEN | continuous | Set kernel length | 32…1024 samples | Clockwise increases | 100 kΩ buffered, no click | — |
| sMORPH | MORPH | partsMORPH | unipolar fader | Blend A toward B | 0…100% | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kTAPER | TAPER | partkTAPER | continuous | Cosine fade on tail | 0…50% | Clockwise increases | 100 kΩ buffered, no click | — |
| oOUT | OUT | partoOUT | output | Resynthesized voice | AC ±3 V peak | TN open, missing kernel contributes zero, READY low until both committed | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Window 256, hop 256 frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz. |
| Startup | Zero outputs. Hold codec reset for 50 ms with clocks. Wait 100 ms after release. Arm after qualified low. |
| Reset | Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent. |
| Simultaneous | Reset first. NEXT before TAKE while idle. Ignore both during construction. READY drops on accepted replacement. |
| Clipping | Limit AC words to ±1, DC commands to 0…5 V. Inhibit on nonfinite data or repeated full-scale blocks. |
| Inactive | missing kernel contributes zero, READY low until both committed |
| Failure | Final partial block drops the tail. |
| Recovery | Mute on missed DMA or lock loss, discard queued work, reset and require fresh edges. |
| Impedance | ≤100 Ω sources and ≥100 kΩ loads. Buffered controls. Calibrate at the intended load. |
| Depth with cable | 10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm ribbon bend. Verify 58.3 mm and strain relief. |
| Processing | RP2354B 120 MHz, 46,875 frames/s, stereo 24-bit I²S, 16-frame DMA, binary32 math and uint32 phases. SWD at target level. No firmware. |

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
| Converter traversal | 1000 × (ADC + DAC + 32)/46875 | 1.48053 ms | Active AC legs only, plus two scheduling windows. Add analysis, event and DC settling times. |
| Direct scan | 20 × 3 | 60 µs | GP40 upward, discard and retain at fixed address for each of LEN, MORPH, TAPER |
| Logic inputs | One GPIO per collector or switch | 1 pins | GP6 TAKEQ |
| Scheduling screen | 12000 + 4 × (16 × 32 + 6375) | 39548 cycles/block | Against 40960 gross. four packed real transforms × 18000 plus 2056 complex MAC × 8 and 13552 taper, overlap and staging. two ramps, two overlap queues and gain. Slice at most 6375 per block. No timing measurement. |
| Recognition and commit bound | 1000 × (256 + 2 × 256)/46875 | 16.384 ms | One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence. |
| Signal state | 48 + 64 | 112 KiB | First and second stripe reservations respectively. See memory ledger for platform overhead. |
| Reference load | 1.30 + .63 + .063 per knob | 2.056 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 6 + 2.056 + 2.31 + 1.2 + 52.7544 + 7 | 71.32042 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 6 + 8 | 14.0 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 24.67958 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

Final partial block drops the tail.

Compare an impulse and a longer probe with direct FIR at three mix positions.

Complete aligned length N+L−1, maximum error below 1e−10 in float64.

## Physical ledger

178 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 INbuf · 26 IRbuf · 20 OUT | 18 Zero word, open | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 OUTdrive from + OUT and − OUTdrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 OUT from + GND and − OUT virtual ground | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbuf from + INsense and − INbuf unity feedback · 7/6/5 IRbuf from + IRsense and − IRbuf unity feedback · 8/9/10 LEN from + LEN wiper and − LEN unity feedback · 14/13/12 lampB from + MORPH wiper and − lampE | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 MORPH from + MORPH wiper and − MORPH unity feedback · 7/6/5 TAPER from + TAPER wiper and − TAPER unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 TAKEQ open collector from + TAKEplus and − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |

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
| PCM3060PWR | current supplier evidence | DigiKey returned HTTP 403 in C28. Reel identity is historical. | Check 296-38201-2-ND packing and suffix before reliance. |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Excluded from fitted quantities

| Kind | Obligation | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 1 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 4 |
| mechanical | Front and engine substrates, fit on hold | 2 |
