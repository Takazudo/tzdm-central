# P069-Core · Interval Magnet

With half PULL, switch a bend from twelve steps to six per octave.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p069) · [Grouped population](P069-Core-bom.md) · [Per-instance CSV](P069-Core.csv)

## Playing states

Round NOTE relative to ROOT plus TRIM. A rising tie chooses the upper note. Once selected retain through half a grid plus STICK, then round anew. ERROR equals TUNED minus NOTE. Apply the same fraction on either side. GRID open selects 12, grounded selects 6. STICK is a pitch distance.

| Condition | Response |
| --- | --- |
| Timing | 10 kHz frames. Average controls at 1 kHz with eight stable GRID scans. Allow 2 ms settling for a fixed control and 10 ms after GRID. |
| Startup | Keep GP6 low. Verify rails, calibration and clocks. Set DAC divider and gain to 1. Exercise both monitors, restore and verify both midcodes, then arm at a frame boundary. |
| Simultaneous | Commit stable controls before evaluating the pitch sample. Continuous versions reround on committed grid and origin changes. SNAP waits for the next accepted edge. |
| Clipping | Clamp NOTE numerically to 0…4 V. Reserve ±4.2 V reconstructed range. Request GP6 low on detected conversion, scheduling or calibration fault. A stalled processor can leave the last output active. |
| Inactive | Zero attraction passes calibrated NOTE and emits zero ERROR. Target updates still obey the version’s sampling rule. |
| Reset | BOOT alone does not mute or clear the target. Mute downstream, assert RUN low to reset and verify ARM low. Hold BOOT through RUN release to request BOOTSEL. For playback release BOOT, reset again and discard targets. Require fresh checks before ARM and a low before any SNAP edge. |
| Failure | Reference or pedal noise can create extra steps. On rail loss disregard outputs and mute downstream. |
| Recovery | Remove the fault. Restart from discharged reservoirs. Verify references and a known patch after at least 0.5 s. |
| Impedance | Keep raw tracks and cable feedback on front, threshold nodes, stores and virtual earths on engine. Only driven signals and defined logic cross. |
| Depth with cable | 10 mm shoulder and 12 mm stack. Plan 43.3 mm through plugged header and 53–58 mm with cable. Engagement and bend unverified. |
| Processing | RP2354B, internal flash and RAM. 48 MHz system, 36 MHz peripheral, 10 kHz frames. SPI0 RX GP0 and SCK GP2 at 18 MHz, CONV GP1. SPI1 TX GP11 and SCK GP10 at 4.5 MHz, SYNC GP3. ARM GP6. See P069 engineering schedule and service tests. |

## Signal flow

NOTE → conditioned SAR → interval selector ← GRID and filtered manual settings → signed fraction → synchronized DAC pair → reconstructed and gated TUNED and ERROR

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  path["engine · path · mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND ±REF · supply"| path
  path -->|"3V2 · logic supply"| hands
  path -->|"GND · logic supply"| hands
  hands -->|"ROOT · buffered CV"| path
  hands -->|"PULL · buffered CV"| path
  hands -->|"STICK · buffered CV"| path
  hands -->|"TRIM · buffered CV"| path
  hands -->|"NOTE · buffered CV"| path
  hands -->|"GRID · 3V2 contact"| path
  path -->|"TUNED · buffered output"| send
  path -->|"ERROR · buffered output"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and bias | Keyed bus, dual PTC and rectifier, filtered ±5 V reference | 20 |
| hands | Sense the patch and hand movements | Switched jacks, continuous tracks, independent lamp current returns | 30 |
| send | Drive one cable per output | 1.5 kΩ isolation, 100 kΩ and 1 nF split loop | 9 |
| path | Interpolate between free pitch and a remembered grid point | NOTE → conditioned SAR → interval selector ← GRID and filtered manual settings → signed fraction → synchronized DAC pair → reconstructed and gated TUNED and ERROR | 142 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 3V2, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | ROOT, PULL, STICK |
| mate13 | mate13.plug ↔ mate13.socket | TRIM, NOTE, NC |
| mate15 | mate15.plug ↔ mate15.socket | GRID, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | TUNED, ERROR, NC |

## Surface and normals

IDs preserve original labels. Short print aliases appear alongside them. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sROOT | ROOT | unipolar fader | live | Grid origin | 0…1 V | Up increases, continuous | Buffered track | Red shows setting | frontsROOT.panel |
| sPULL | PULL | unipolar fader | live | Fraction corrected | 0…100% | Up increases, continuous | Buffered track | Red shows setting | frontsPULL.panel |
| kSTICK | STICK | continuous | secondary | Boundary memory each way | 0…10 mV | Live position, clockwise increases | Buffered track | — | frontkSTICK.panel |
| bTRIM | TRIM | centre click | secondary | Fine origin adjustment | ±41.67 mV | Centre detent zero. Check actual offset | Buffered track | — | frontbTRIM.panel |
| tGRID | GRID | two-state toggle | setup | Intervals per octave | 12 or 6 | Maintained, open then grounded | 10 kΩ pull-up | 12 → 6 | fronttGRID.panel |
| iNOTE | NOTE | input | patch | Pitch before attraction | 0…4 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiNOTE.panel |
| oTUNED | TUNED | output | patch | Pitch plus applied correction | −0.12…4.12 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoTUNED.panel |
| oERROR | ERROR | output | patch | Applied correction including pull | ±4.12 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoERROR.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Input quantum | 8 × 4 / 65536 | 488.28125 µV at jack | ADC sees (NOTE + 15)/8 V, 4 V external reference |
| Output quantum | 4 × 2.5 / 65536 | 152.58789 µV | Internal DAC reference, gain 1 and external 4D − 5 V |
| Settled ideal rounding | 1200 × (0.00048828125 + 0.00015258789)/2 | 0.38452 cent | Unity pass. Reference, INL, gain, grid and source errors excluded |
| SPI0 receive margin | 0.45 × 1000/18 − 13.4 − 10 | 1.6 ns | Minimum clock low at 18 MHz less ADS8866 data delay and assumed total host and interconnect delay. Needs timing proof |
| Conversion schedule | 100 − (11 + 20 + 3 × 8 + 10 + 28) | 7 µs | 10 kframes/s, SPI0 conversion and read, processing, SPI1 writes including selects, DAC settling and local ADC scans |
| ARM during BOOT-only press | 3.208 × 4700 / (4700 + 33) | 3.18563 V | Ideal GP6 high. BOOT loads QSPI_SS only. Both output switches can remain on |
| ARM reset leakage screen | 120 µA × 4700 Ω × 1.01 | 0.56964 V | Illustrative A2 leakage from RP2350-E9, not a bound. Verify ARM ≤0.8 V when GP6 releases |
| Played note | 1.03 + 0.5 × (1 − 1.03) | 1.015 V | Semitone grid, zero origin, target 1 V. A samples target before bend, B uses DOWN |
| Dual supply packages | Sum of package count × rail allowance | 31.05 mA | See engineering notes for unloaded allocations |
| All lamps | 2 × 2.31 | 4.62 mA | Full 5 V track allowance even for weighted lamps |
| Reference | 0.625 per fader + 1.25 per signed + 0.063 per plain + 1.5 | 4.063 mA | Includes inverter, ladders, lifted comparisons and buffered targets. Screen below 10 mA |
| Logic | No 5 V regulator | 0 mA | Includes 7 mA overhead and 2 mA logic reserve if installed |
| Control processor feed | 4.5 × 45 / (11.3 × 0.8) + 3 | 25.40044 mA | 45 mA total converter load ceiling with 3 mA rack reserve. Measure under maximum activity |
| Positive rail | 31.05 + 4.62 + 4.063 + 1.2 + 0 + 25.400 + 0 + 8 | 74.33344 mA | Packages, lamps, reference and IQ, logic, processor, comparators, general drive |
| Negative rail | 31.05 + 10 | 41.05 mA | Sink and reference return reserve |
| Hot margin | 96 − larger rail | 21.66656 mA | Continuous estimate. Inrush, sustained faults and rail imbalance unqualified |

## Rejection experiment

Reference or pedal noise can create extra steps.

Ramp one octave at 0.1 V/s in both directions. Use zero then full PULL, both grids, and then 5 mV STICK. Separately check a running BOOT-only press, RUN reset with BOOT held and a normal restart. Scope ARM, both tips, CONV, SYNC and both serial clocks across frame boundaries.

Proposed pass condition. After calibration require unity within 3 cents, 12 or 6 changes and 10 mV ±4 mV separation. Settle within 2 ms at fixed controls. BOOT alone gives no mute guarantee. Require ARM ≤0.8 V through reset and BOOTSEL, both tips within 10 mV of zero after 2 ms on stable rails, and no rearm before verification. Reject wrong edge counts, nonpositive capture margin or a missed 100 µs frame.

## Package audit

201 proposed fitted instances across 151 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsROOT plus wiper, minus E, drive B · 7/6/5 hands/frontsPULL plus wiper, minus E, drive B · 8/9/10 hands/frontkSTICK unity wiper buffer · 14/13/12 hands/frontbTRIM unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiNOTE sense follower, local feedback · 7/6/5 send/frontoTUNED plus CV, split feedback at tip and driver · 8/9/10 send/frontoERROR plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| sar | 1 NOTE through input reservoir | — | sarAVDD, sarDVDD, refHold0, refHold1 |
| pair | 1 TUNED · 2 ERROR | — | pairVDD, pairbulk, pairVREFIO |
| handsslow1 | 1/2/3 ROOT from + ROOT wiper independent of lamp and − ROOT unity feedback · 7/6/5 PULL from + PULL wiper independent of lamp and − PULL unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow1VCC, handsslow1VEE |
| pathamp1 | 1/2/3 v4 from + tap4 and − v4 unity feedback · 7/6/5 acquire from + mean and − acquire unity feedback · 8/9/10 TUNEDlive from + TUNEDraw and − TUNEDnull · 14/13/12 TUNED from + TUNEDtap and − TUNED unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 ERRORlive from + ERRORraw and − ERRORnull · 7/6/5 ERROR from + ERRORtap and − ERROR unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| pathmux1 | 3/1/2 TUNEDlive through switch high on ARM to TUNEDtap · 14/16/15 ERRORlive through switch high on ARM to ERRORtap | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ADS8866IDGSR | dynamic accuracy | Unverified conversion during reference and lamp transients | Log code residual during full steps, boot and hot operation |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80502DRXT | dynamic accuracy | Unverified conversion during reference and lamp transients | Log code residual during full steps, boot and hot operation |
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

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 3 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
