# P253-Core · Slope Alphabet

Can I repeat a learned bend more slowly and still trigger an answer? Capture 1, 2, 2, 1 V at CLK with REC high. Release REC and repeat with an extra plateau. Set SCALE 0.2 V, MATCH two thirds and GAP three. Repeat with one extra flat then one omitted flat.

Prefer for forgiving motifs because a plateau costs one edit.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p253) · [Research](traces.md) · [Grouped BOM](P253-Core-bom.md) · [Instance CSV](P253-Core.csv)

## Signal and control paths

```text
DC CV, SCALE, MATCH, GAP → buffered 1:2 dividers → GP40 upward
Events and contacts RECQ, CLKQ → GP6 upward → state latch
PWM → two buffered 47µs poles → ×2 → CODE
GPIO → ×2 → HIT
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
  hands -->|"CVbuf · buffered analog"| path
  hands -->|"SCALE · buffered analog"| path
  hands -->|"MATCH · buffered analog"| path
  hands -->|"GAP · buffered analog"| path
  hands -->|"RECQ · 3V2 contact or event"| clock
  hands -->|"CLKQ · 3V2 contact or event"| clock
  path -->|"CODE · conditioned output"| send
  path -->|"HIT · conditioned output"| send
  clock -->|"GP16 CODE · 3V2 PWM"| path
  clock -->|"GP17 HIT · 3V2 GPIO"| path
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
| mate13 | mate13.plug | mate13.socket | CVbuf / SCALE / MATCH |
| mate16 | mate16.plug | mate16.socket | GAP / NC / NC |
| mate17 | mate17.plug | mate17.socket | RECQ / CLKQ / NC |
| mate19 | mate19.plug | mate19.socket | CODE / HIT / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iCV | CV | tipCV | input | Sample stroke level | 0…5 V DC | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iREC | REC | tipREC | input | Record a template | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| iCLK | CLK | tipCLK | input | Sample or end stroke | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kSCALE | SCALE | partkSCALE | continuous | Set dead band | 0.05…1 V | Clockwise increases | 100 kΩ buffered, no click | — |
| sMATCH | MATCH | partsMATCH | unipolar fader | Require similarity | 0…100% | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kGAP | GAP | partkGAP | continuous | Finish after quiet | 2…8 ticks | Clockwise increases | 100 kΩ buffered, no click | — |
| oCODE | CODE | partoCODE | output | Last direction | 0, 2.5 or 5 V DC | TN open, no match before recording, centre CODE without a direction | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
| oHIT | HIT | partoHIT | output | Accepted phrase | 6.4 V for 1 ms | TN open, no match before recording, centre CODE without a direction | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Window 16, hop 16 frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz. |
| Startup | Zero GPIO and duty. Wait 150 ms for power and completed scans. Arm on qualified low. |
| Reset | Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent. |
| Simultaneous | Reset first. RST invalidates both rows first. On REC falling commit before the first query sample. |
| Clipping | Clamp commands to 0…5 V, inhibit on invalid scans, nonfinite state or queue overflow. |
| Inactive | no match before recording, centre CODE without a direction |
| Failure | Duration changes invert the verdict. |
| Recovery | Clear queued commands and outputs on missed service. Restart after qualified low and valid scans. |
| Impedance | ≤100 Ω sources and ≥100 kΩ loads. Buffered controls. Calibrate at the intended load. |
| Depth with cable | 10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm ribbon bend. Verify 58.3 mm and strain relief. |
| Processing | RP2354B 120 MHz. Timer ticks at 46,875 Hz, 16-tick service, 1 kHz ADC and 8 kHz events. Binary32, uint32 phases. No codec or firmware. |

## Calculated screens

| Quantity | Expression | Result | Limits |
| --- | --- | --- | --- |
| DC send CODE | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP16 full-scale before cable. Scale duty for 0…5 V at calibrated load. |
| DC send HIT | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP17 full-scale before cable. Logic high. |
| Direct scan | 20 × 4 | 80 µs | GP40 upward, discard and retain at fixed address for each of CVbuf, SCALE, MATCH, GAP |
| Logic inputs | One GPIO per collector or switch | 2 pins | GP6 RECQ, GP7 CLKQ |
| Scheduling screen | 12000 + 4 × (16 × 16 + 4100) | 29424 cycles/block | Against 40960 gross. 12 × 12 edit cells × 24 plus 644 for copies and thresholds. record and quiet counters. Slice at most 4100 per block. No timing measurement. |
| Recognition and commit bound | 1000 × (16 + 2 × 16)/46875 | 1.024 ms | One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence. |
| Signal state | 4 + 4 | 8 KiB | First and second stripe reservations respectively. See memory ledger for platform overhead. |
| Reference load | 1.93 + .063 per knob | 2.056 mA | Includes threshold and divider allowance. |
| Converted input | 58 × 4.75 / (.8 × 11.3) | 30.47566 mA | Single digital feed. |
| Positive rail | 6 + 2.056 + 2.31 + 1.2 + 30.4757 + 7 | 49.04166 mA | Dual packages, REF load, lamp, reference IQ, converter and dynamic allowance. |
| Negative rail | 6 + 8 | 14 mA | Dual packages plus sinking and bias. |
| Hot margin | 0.80 × 120 − larger rail | 46.95834 mA | 50 °C allocation. Excludes faults and startup. |

## Proposed rejection test

Duration changes invert the verdict.

Compare +0− to +00− and +−.

Distances one each and both pass at two thirds.

## Physical ledger

156 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| sendlow1 | 1/2/3 CODEdrive from + CODE and − CODEdrive unity feedback · 7/6/5 HITdrive from + HIT and − HITdrive unity feedback | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 CODEpole0 from + CODEpole0pole and − CODEpole0 unity feedback · 7/6/5 CODEpole1 from + CODEpole1pole and − CODEpole1 unity feedback · 8/9/10 CODE from + CODEpole1 and − CODEneg · 14/13/12 HIT from + GP17 and − HITneg | — | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 CVbuf from + CVsense and − CVbuf unity feedback · 7/6/5 SCALE from + SCALE wiper and − SCALE unity feedback · 8/9/10 lampB from + MATCH wiper and − lampE · 14/13/12 MATCH from + MATCH wiper and − MATCH unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 GAP from + GAP wiper and − GAP unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 RECQ open collector from + RECplus and − TRIP · 7/6/5 CLKQ open collector from + CLKplus and − TRIP | — | handscmp1VCC |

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
