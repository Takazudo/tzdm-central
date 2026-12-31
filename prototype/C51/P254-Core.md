# P254-Core · Pendulum Vote

How quickly will two clocks agree after one takes a quarter-cycle knock? Patch A and B to separate clocks and CV to a meter. Start RATE 2 Hz, SPREAD zero, DRAG zero and LINK six. Pulse TAP once. Kick once and raise LINK.

Prefer for observable convergence because coherence has a defined target.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p254) · [Research](traces.md) · [Grouped BOM](P254-Core-bom.md) · [Instance CSV](P254-Core.csv)

## Signal and control paths

```text
DC RATE, LINK, DRAG, SPREAD → buffered 1:2 dividers → GP40 upward
Events and contacts TAPQ, RSTQ → GP6 upward → state latch
PWM → two buffered 47µs poles → ×2 → CV
GPIO → ×2 → A, B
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
  hands -->|"RATE · buffered analog"| path
  hands -->|"LINK · buffered analog"| path
  hands -->|"DRAG · buffered analog"| path
  hands -->|"SPREAD · buffered analog"| path
  hands -->|"TAPQ · 3V2 contact or event"| clock
  hands -->|"RSTQ · 3V2 contact or event"| clock
  path -->|"A · conditioned output"| send
  path -->|"B · conditioned output"| send
  path -->|"CV · conditioned output"| send
  clock -->|"GP16 A · 3V2 GPIO"| path
  clock -->|"GP17 B · 3V2 GPIO"| path
  clock -->|"GP18 CV · 3V2 PWM"| path
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 35 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 10 |
| clock | Timestamp and commit control events | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| path | Condition controls and convert active signals | Dedicated DC dividers, protected ADC pins and separate buffered sends | 41 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate13 | mate13.plug | mate13.socket | RATE / LINK / DRAG |
| mate16 | mate16.plug | mate16.socket | SPREAD / NC / NC |
| mate17 | mate17.plug | mate17.socket | TAPQ / RSTQ / NC |
| mate19 | mate19.plug | mate19.socket | A / B / CV |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iTAP | TAP | tipTAP | input | Advance node zero by a quarter | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| iRST | RST | tipRST | input | Align all phases | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kRATE | RATE | partkRATE | continuous | Set natural frequency | 0.2…8 Hz | Clockwise increases | 100 kΩ buffered, no click | — |
| sLINK | LINK | partsLINK | unipolar fader | Couple neighbours | 0…12 per second | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kDRAG | DRAG | partkDRAG | continuous | Set coupling smoothing | 0…200 ms | Clockwise increases | 100 kΩ buffered, no click | — |
| kSPREAD | SPREAD | partkSPREAD | continuous | Detune nodes | 0…0.1 Hz | Clockwise increases | 100 kΩ buffered, no click | — |
| oA | A | partoA | output | Node zero wrap | 6.4 V for 2 ms | TN open, start coherent and running from phase zero | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
| oB | B | partoB | output | Node two wrap | 6.4 V for 2 ms | TN open, start coherent and running from phase zero | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
| oCV | CV | partoCV | output | Coherence | 0…5 V DC | TN open, start coherent and running from phase zero | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Window 16, hop 16 frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz. |
| Startup | Zero GPIO and duty. Wait 150 ms for power and completed scans. Arm on qualified low. |
| Reset | Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent. |
| Simultaneous | Reset first. RST clears wrap latches and suppresses TAP. Otherwise TAP precedes integration. |
| Clipping | Clamp commands to 0…5 V, inhibit on invalid scans, nonfinite state or queue overflow. |
| Inactive | start coherent and running from phase zero |
| Failure | Phase updates use newly written neighbours. |
| Recovery | Clear queued commands and outputs on missed service. Restart after qualified low and valid scans. |
| Impedance | ≤100 Ω sources and ≥100 kΩ loads. Buffered controls. Calibrate at the intended load. |
| Depth with cable | 10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm ribbon bend. Verify 58.3 mm and strain relief. |
| Processing | RP2354B 120 MHz. Timer ticks at 46,875 Hz, 16-tick service, 1 kHz ADC and 8 kHz events. Binary32, uint32 phases. No codec or firmware. |

## Calculated screens

| Quantity | Expression | Result | Limits |
| --- | --- | --- | --- |
| DC send A | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP16 full-scale before cable. Logic high. |
| DC send B | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP17 full-scale before cable. Logic high. |
| DC send CV | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP18 full-scale before cable. Scale duty for 0…5 V at calibrated load. |
| Direct scan | 20 × 4 | 80 µs | GP40 upward, discard and retain at fixed address for each of RATE, LINK, DRAG, SPREAD |
| Logic inputs | One GPIO per collector or switch | 2 pins | GP6 TAPQ, GP7 RSTQ |
| Scheduling screen | 12000 + 4 × (16 × 12 + 1300) | 17968 cycles/block | Against 40960 gross. four forward and conjugate products × 220 plus 420 for poles and wrap arbitration. event timestamp and GPIO holds. Slice at most 1300 per block. No timing measurement. |
| Recognition and commit bound | 1000 × (16 + 2 × 16)/46875 | 1.024 ms | One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence. |
| Signal state | 8 + 4 | 12 KiB | First and second stripe reservations respectively. See memory ledger for platform overhead. |
| Reference load | 1.93 + .063 per knob | 2.119 mA | Includes threshold and divider allowance. |
| Converted input | 58 × 4.75 / (.8 × 11.3) | 30.47566 mA | Single digital feed. |
| Positive rail | 7 + 2.119 + 2.31 + 1.2 + 30.4757 + 7 | 50.10466 mA | Dual packages, REF load, lamp, reference IQ, converter and dynamic allowance. |
| Negative rail | 7 + 8 | 15 mA | Dual packages plus sinking and bias. |
| Hot margin | 0.80 × 120 − larger rail | 45.89534 mA | 50 °C allocation. Excludes faults and startup. |

## Proposed rejection test

Phase updates use newly written neighbours.

Compare zero and six per second coupling after two seconds.

Linked coherence >0.999 and uncoupled unchanged within 1e−9.

## Physical ledger

162 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| sendlow1 | 1/2/3 Adrive from + A and − Adrive unity feedback · 7/6/5 Bdrive from + B and − Bdrive unity feedback · 8/9/10 CVdrive from + CV and − CVdrive unity feedback | 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 A from + GP16 and − Aneg · 7/6/5 B from + GP17 and − Bneg · 8/9/10 CVpole0 from + CVpole0pole and − CVpole0 unity feedback · 14/13/12 CVpole1 from + CVpole1pole and − CVpole1 unity feedback | — | pathlow1VCC, pathlow1VEE |
| pathlow2 | 1/2/3 CV from + CVpole1 and − CVneg | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow2VCC, pathlow2VEE |
| handsslow1 | 1/2/3 RATE from + RATE wiper and − RATE unity feedback · 7/6/5 lampB from + LINK wiper and − lampE · 8/9/10 LINK from + LINK wiper and − LINK unity feedback · 14/13/12 DRAG from + DRAG wiper and − DRAG unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 SPREAD from + SPREAD wiper and − SPREAD unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 TAPQ open collector from + TAPplus and − TRIP · 7/6/5 RSTQ open collector from + RSTplus and − TRIP | — | handscmp1VCC |

| MPN | Open field | Consequence | Resolution |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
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
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 5 |
| mechanical | Front and engine substrates, fit on hold | 2 |
