# P002-Core · Split Sentence

Alternate two trigger hands over a single bass line and land both on one beat.

**Physical hold · hardware tests NOT RUN.** Calculated proposal for either panel option. [Engineering limits and sources](engineering.md) · [Expanded list](P002-Core.csv) · [Population table](P002-Core-bom.md)

## Playing states

Point each requesting bank to its cursor then advance it modulo three. Keep that address between requests. Break the owner path before changing selects and reconnect only the winner after 5 µs. HIT once. Winner follows live fader movements through GLIDE. Silent lanes retain their address.

| Condition | Response |
| --- | --- |
| Timing | 100 µs inclusive arbitration window. Separate windows by ≥10 ms, gate high and low ≥1 ms. 2 ms pulses. Allow 100 ms for slow glide. |
| Startup | Both cursors point to one. STOP high, banks off, WHO low and output discharged. |
| Reset | RESET aborts timers and drains memories. Keep STOP high ≥5 ms before accepting another request. |
| Simultaneous | Group from first eligible edge, A wins a pair, each admitted lane steps once. WHO stays high for A until B wins or reset. |
| Clipping | Output approaches the bounded 0…5 V winner. Slew limits speed. Closely spaced changes may reverse an unfinished ramp. |
| Inactive | Empty inputs ground through TN. Inactive pulses stay low. Without triggers the selected target remains live. |
| Failure | Discard output during missing rails, reset, invalid timing or short. Watch for this failure. Edge skew creates a sixth hit or loses B’s place. |
| Recovery | Remove fault, power down until reservoirs discharge, reapply both rails and wait ≥0.5 s before the stated reset and test. |
| Impedance | Keep raw wipers on front and storage, timing and virtual grounds on engine. Cross only the listed signals. Use short paired returns. Verify the rheostat and filtered switch crossings where fitted. |
| Depth with cable | Two boards, nominal 10 mm panel offset and 12 mm stack. Allow about 53 mm including cable, reserve another 5 mm pending engagement and bend trials. |
| Processing | RP2354B, 12 MHz crystal, proposed 48 MHz system. Limit image to 256 KiB of 2 MB flash and state to 16 KiB of 520 kB SRAM including a 64 × 16 byte event queue. Timestamp to 1 µs and budget 480 cycles per 10 µs service interval. Reject overflow or latency over 10 µs by muting and restarting. Scan switches at 1 kHz, require eight equal reads. ADC when used takes 12 nominal bits, 3.2 V full scale. Use 20 ksamples/s aggregate, discarding first conversion after channel changes. DAC unnecessary, analog switching preserves continuous levels. Rack only. Hold outputs idle through stable power and 200 ms reference soak. RUN button resets, hold BOOT on reset for ROM recovery. Qualify target-voltage SWD readback before operation. No image supplied. GP4 TRIGA, GP5 TRIGB, GP6 RESET. GP8…13 SEL A1…B3, GP14/15 WIN A/B, GP16 STOP, GP17 HIT, GP18 WHO. Unused GPIO isolated with pulls. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  time["engine · time · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V · supply"| path
  rack -->|"VCC, GND, 5V · supply"| time
  rack -->|"VCC, VEE, GND, 5V, CREF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"TRIGA, TRIGB, RESET · gate 5 V"| time
  hands -->|"GLIDE, A1, A2, A3, B1, B2, B3 · control or CV"| path
  path -->|"CV · analog CV"| send
  time -->|"HIT, WHO · logic"| send
  time -->|"SELA1…B3, WINA/B, STOP · 3V2"| path
```

| Block | Purpose | Topology | Physical obligations |
| --- | --- | --- | --- |
| rack | Protect rack and establish thresholds | Shrouded bus, series diodes and PTCs, linear regulator and filter | 16 |
| hands | Read GLIDE, A1, A2, A3, B1, B2, B3, TRIGA, TRIGB, RESET | Switched jacks, lamp feedback, divider tracks and the listed local exceptions | 61 |
| time | Timestamp, arbitrate and advance independent cursors | Rack controller, buck, LDO, local clock and SWD | 67 |
| path | Resolve two onset streams, then slew the winning target | Two three-way banks, two bus followers, exclusive owner pair and an OTA current servo | 29 |
| send | Drive CV, HIT, WHO | OPA4197 split feedback at each tip | 17 |

| Link | Mate ends | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate8 | mate8.plug ↔ mate8.socket | TRIGA, TRIGB, RESET |
| mate11 | mate11.plug ↔ mate11.socket | GLIDE, A1, A2 |
| mate14 | mate14.plug ↔ mate14.socket | A3, B1, B2 |
| mate17 | mate17.plug ↔ mate17.socket | B3, NC, NC |
| mate18 | mate18.plug ↔ mate18.socket | CV, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | HIT, WHO, NC |

## Playing surface

Keep every printed legend identical to its editable source label. Toggle meanings below run from open sense to grounded sense. Verify lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kGLIDE | GLIDE | continuous | live | Lengthen the shared rise and fall | Approx. 10…61 ms for 5 V | As set, clockwise increases magnitude or signed value | 20 kΩ minimum to OTA bias | — | partkGLIDE |
| sA1 | A1 | unipolar fader | live | Set phrase A position 1 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sA1.panel |
| sA2 | A2 | unipolar fader | live | Set phrase A position 2 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sA2.panel |
| sA3 | A3 | unipolar fader | live | Set phrase A position 3 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sA3.panel |
| sB1 | B1 | unipolar fader | live | Set phrase B position 1 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sB1.panel |
| sB2 | B2 | unipolar fader | live | Set phrase B position 2 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sB2.panel |
| sB3 | B3 | unipolar fader | live | Set phrase B position 3 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sB3.panel |
| iTRIGA | TRIGA | input | patch | Request next A voltage | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iTRIGA.panel |
| iTRIGB | TRIGB | input | patch | Request next B voltage | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iTRIGB.panel |
| iRESET | RESET | input | patch | Clear sequence and inhibit clocks while high | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iRESET.panel |
| oCV | CV | output | patch | Winner through shared slew | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oCV.panel |
| oHIT | HIT | output | patch | One pulse per winning window | 0/3.2 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oHIT.panel |
| oWHO | WHO | output | patch | High while A owns shared output | 0/3.2 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oWHO.panel |

## Calculated limits

The winner servo senses MOVE before 2.2 kΩ, with 1 µF after it. At ±10 V steer, the 100 kΩ / 1 kΩ divider applies ±99 mV to the OTA. Use Iabc ≈ (11.3−1.4)/(20k + GLIDE) = 495…82.5 µA. The ideal current ceiling gives CΔV/I ≈ 10.1…60.6 ms for a full swing, plus a 2.2 ms linear tail. A ±20% track expands the slow estimate to 70.7 ms. Bias dependence, X5R derating and saturation recovery make these estimates only. Check stability at both ends. Even the minimum gives a short glide. The low current end of the pot is strapped to avoid an open wiper. WHO reports the winner even while the contour is moving.

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Arbitration reserve | 100 − 40 | 60 µs | Post-comparator timestamps |
| Lamp ceiling | 6 × 2.31 | 13.86 mA | 5.01 V across 2.178 kΩ per LED, rounded up |
| Reference load | 6 × 0.625 + 1 × 0.063 + 0.1 + 0 + 1 | 4.913 mA | Worst tracks plus inverter and 1 mA network reserve. Include continuous knobs even if driven elsewhere |
| Regulator feed | 7 + 3 × 1.13 + 0.0 + 2 | 12.39 mA | Regulator overhead, gate and local pulls, 2 mA for CREF and switching |
| Positive rail | 24.15 + 13.86 + 4.913 + 1.2 + 12.39 + 18 + 5 + 2 + 6 | 87.513 mA | Amplifiers and switches, lamps, reference load and IQ, logic, CPU input, OTA, comparators, other loads. Continuous design allowances |
| Negative rail | 24.15 + 5 + 8 | 37.15 mA | Amplifiers and switches, OTA and return allowance |

## First experiment

Edge skew creates a sixth hit or loses B’s place.

Minimise glide. Play A, B, B, A, both within 40 µs, then B. Space windows by 100 ms.

Proposed pass condition. A1 B1 B2 A2 A3 with five HITs, then B1. WHO high at the tie.

## Package audit

190 fitted instances across 106 groups. Assembly confirmation remains open on every group. Exact primary documentation remains open for 1206L016WR, BAV99,215, FNR4030S100MT, FNR4030S4R7MT, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TS-1187A-B-A-B. See the CSV for each consequence and test.

| Package | Used sections | Parked sections | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sA1 plus wiper, minus E, drive B · 8/9/10 hands/sA2 plus wiper, minus E, drive B · 14/13/12 hands/sA3 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sB1 plus wiper, minus E, drive B · 7/6/5 hands/sB2 plus wiper, minus E, drive B · 8/9/10 hands/sB3 plus wiper, minus E, drive B · 14/13/12 send/oCV plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oHIT plus CV, split feedback at tip and driver · 7/6/5 send/oWHO plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iTRIGA plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iTRIGB plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.cmp.2 | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.2.VCC |
| pathmux1 | 3/1/2 A1 through switch high on SELA1 to Abus · 14/16/15 A2 through switch high on SELA2 to Abus · 11/9/10 A3 through switch high on SELA3 to Abus · 6/8/7 Alive through switch high on WINA to target | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 B1 through switch high on SELB1 to Bbus · 14/16/15 B2 through switch high on SELB2 to Bbus · 11/9/10 B3 through switch high on SELB3 to Bbus · 6/8/7 Blive through switch high on WINB to target | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 reset source through switch high on STOP to ramp | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathamp1 | 1/2/3 Alive from + Abus and − Alive unity feedback · 7/6/5 Blive from + Bbus and − Blive unity feedback · 8/9/10 steer from + target and − MOVE · 14/13/12 CV from + ramp and − CV unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathota1 | 1/2/3/4/5/7/8 Iabc from GLIDE via bias, diode open, OTA+ and OTA− to current output MOVE, buffers open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
