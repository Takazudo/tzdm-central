# P255-Core · Elastic Plot

Can a drawn envelope keep its flat top as I pull its timing forward? Set LEN four, CURVE full and WARP one. Clock at 2 Hz and mark 0, 3, 3 and 1 V on successive ticks. Move WARP to three over the plateau.

Prefer for drawn envelopes because the interpolant cannot overshoot flat neighbours.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p255) · [Research](traces.md) · [Grouped BOM](P255-Core-bom.md) · [Instance CSV](P255-Core.csv)

## Signal and control paths

```text
DC IN, LEN, WARP, CURVE → buffered 1:2 dividers → GP40 upward
Events and contacts MARKQ, CLKQ → GP6 upward → state latch
PWM → two buffered 47µs poles → ×2 → CV
GPIO → ×2 → END
Active outputs → individual unity drivers → 1.5k → tips
```

```mermaid
flowchart LR
  rack["engine · rack"]
  hands["front · hands"]
  send["front · send"]
  clock["engine · clock"]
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
  clock -->|"3V2 · power"| path
  path -->|"GP40 upward · 0…2.5 V DC"| clock
  clock -->|"3V2 · digital supply"| hands
  clock -->|"GND · digital supply"| hands
  hands -->|"INbuf · buffered analog"| path
  hands -->|"LEN · buffered analog"| path
  hands -->|"WARP · buffered analog"| path
  hands -->|"CURVE · buffered analog"| path
  hands -->|"MARKQ · 3V2 contact or event"| clock
  hands -->|"CLKQ · 3V2 contact or event"| clock
  path -->|"CV · conditioned output"| send
  path -->|"END · conditioned output"| send
  clock -->|"GP16 CV · 3V2 PWM"| path
  clock -->|"GP17 END · 3V2 GPIO"| path
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 38 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 8 |
| clock | Timestamp and commit control events | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| path | Condition controls and convert active signals | Dedicated DC dividers, protected ADC pins and separate buffered sends | 34 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate13 | mate13.plug | mate13.socket | INbuf / LEN / WARP |
| mate16 | mate16.plug | mate16.socket | CURVE / NC / NC |
| mate17 | mate17.plug | mate17.socket | MARKQ / CLKQ / NC |
| mate19 | mate19.plug | mate19.socket | CV / END / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | tipIN | input | Read landmark voltage | 0…5 V DC | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iMARK | MARK | tipMARK | input | Commit current value | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| iCLK | CLK | tipCLK | input | Advance unit interval | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kLEN | LEN | partkLEN | continuous | Set loop length | 2…16 ticks | Clockwise increases | 100 kΩ buffered, no click | — |
| sWARP | WARP | partsWARP | unipolar fader | Redistribute time | 1…3 exponent | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kCURVE | CURVE | partkCURVE | continuous | Blend toward cubic | 0…100% | Clockwise increases | 100 kΩ buffered, no click | — |
| oCV | CV | partoCV | output | Interpolated trajectory | 0…5 V DC | TN open, zero before first mark, constant for a single mark | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
| oEND | END | partoEND | output | End of pass | 6.4 V for 1 ms | TN open, zero before first mark, constant for a single mark | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Window 16, hop 16 frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz. |
| Startup | Zero GPIO and duty. Wait 150 ms for power and completed scans. Arm on qualified low. |
| Reset | Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent. |
| Simultaneous | Reset first. RST homes without erasing marks. Else CLK advances before MARK. Length changes clear. |
| Clipping | Clamp commands to 0…5 V, inhibit on invalid scans, nonfinite state or queue overflow. |
| Inactive | zero before first mark, constant for a single mark |
| Failure | A duplicate time creates division by zero. |
| Recovery | Clear queued commands and outputs on missed service. Restart after qualified low and valid scans. |
| Impedance | ≤100 Ω sources and ≥100 kΩ loads. Buffered controls. Calibrate at the intended load. |
| Depth with cable | 10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm ribbon bend. Verify 58.3 mm and strain relief. |
| Processing | RP2354B 120 MHz. Timer ticks at 46,875 Hz, 16-tick service, 1 kHz ADC and 8 kHz events. Binary32, uint32 phases. No codec or firmware. |

## Calculated screens

| Quantity | Expression | Result | Limits |
| --- | --- | --- | --- |
| DC send CV | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP16 full-scale before cable. Scale duty for 0…5 V at calibrated load. |
| DC send END | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP17 full-scale before cable. Logic high. |
| Direct scan | 20 × 4 | 80 µs | GP40 upward, discard and retain at fixed address for each of INbuf, LEN, WARP, CURVE |
| Logic inputs | One GPIO per collector or switch | 2 pins | GP6 MARKQ, GP7 CLKQ |
| Scheduling screen | 12000 + 4 × (16 × 18 + 2400) | 22752 cycles/block | Against 40960 gross. 16 slope updates × 92 plus 928 search, warp and evaluation operations. clock estimator and gate timers. Slice at most 2400 per block. No timing measurement. |
| Recognition and commit bound | 1000 × (16 + 2 × 16)/46875 | 1.024 ms | One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence. |
| Signal state | 8 + 4 | 12 KiB | First and second stripe reservations respectively. See memory ledger for platform overhead. |
| Reference load | 1.93 + .063 per knob | 2.056 mA | Includes threshold and divider allowance. |
| Converted input | 58 × 4.75 / (.8 × 11.3) | 30.47566 mA | Single digital feed. |
| Positive rail | 6 + 2.056 + 2.31 + 1.2 + 30.4757 + 7 | 49.04166 mA | Dual packages, REF load, lamp, reference IQ, converter and dynamic allowance. |
| Negative rail | 6 + 8 | 14 mA | Dual packages plus sinking and bias. |
| Hot margin | 0.80 × 120 − larger rail | 46.95834 mA | 50 °C allocation. Excludes faults and startup. |

## Proposed rejection test

A duplicate time creates division by zero.

Replace one landmark twice and sample every span.

Finite enclosed values and 3 V plateau within 1e−9.

## Physical ledger

156 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| sendlow1 | 1/2/3 CVdrive from + CV and − CVdrive unity feedback · 7/6/5 ENDdrive from + END and − ENDdrive unity feedback | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 CVpole0 from + CVpole0pole and − CVpole0 unity feedback · 7/6/5 CVpole1 from + CVpole1pole and − CVpole1 unity feedback · 8/9/10 CV from + CVpole1 and − CVneg · 14/13/12 END from + GP17 and − ENDneg | — | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbuf from + INsense and − INbuf unity feedback · 7/6/5 LEN from + LEN wiper and − LEN unity feedback · 8/9/10 lampB from + WARP wiper and − lampE · 14/13/12 WARP from + WARP wiper and − WARP unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 CURVE from + CURVE wiper and − CURVE unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 MARKQ open collector from + MARKplus and − TRIP · 7/6/5 CLKQ open collector from + CLKplus and − TRIP | — | handscmp1VCC |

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
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Excluded from fitted quantities

| Kind | Obligation | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 5 |
| mechanical | Front and engine substrates, fit on hold | 2 |
