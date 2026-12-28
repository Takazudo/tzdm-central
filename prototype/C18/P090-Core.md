# P090-Core · Cycle Evidence

Feed a buzzy tone to IN. Monitor CLEAN and EXTRA together, then lower BLANK with HYST halfway until the main cycles pass.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p090) · [Grouped population](P090-Core-bom.md) · [Per-instance CSV](P090-Core.csv)

## Playing states

Capture level qualification and the old busy state on the selected edge. Only after that decision can CLEAN discharge the timing ramp. Use rising crossings. The capture must precede any ramp discharge from that same event.

| Condition | Response |
| --- | --- |
| Timing | Require both edge phases ≥30 µs, arrivals ≥150 µs apart, ≤5 kHz. Avoid ±30 µs around timeout or level changes. No pitch guarantee. |
| Startup | STOP clears both registers and timers and discharges the ramp. Keep input quiet for 0.4 s including initial ramp recovery. |
| Reset | STOP clears the event registers and both pulse timers. Full reset requires both rails off and capacitors discharged. |
| Simultaneous | Sample ACTIVE and BUSY together. Ignore low activity, use captured BUSY for EXTRA. A rejected event cannot restart blanking. |
| Clipping | A clipped tone can generate extra crossings. Inside the timing aperture classification is uncertain, so reject that operating point. |
| Inactive | Low activity blocks fresh events. A running pulse finishes and the timing ramp continues to recover. |
| Failure | The first pulse may reject itself, or a rejected spike may extend blanking. |
| Recovery | Remove fault and mute the downstream patch. Verify both rails, then repeat startup and the rejection test before use. |
| Impedance | Raw track ends and knob timing capacitors stay on the front. Summing, gain and sample nodes stay on their own board. Only buffered signals, logic and rails cross. |
| Depth with cable | 10 mm shoulder + two 1.6 mm boards + 12 mm spacer + assumed 18 mm plug = 43.2 mm behind plate. Allow 10…15 mm extra bend pending cable measurement. |

| Prior condition | Event | Proposed response |
| --- | --- | --- |
| STOP | Any crossing | Hold both timers clear, discharge ramp |
| ACTIVE low | Rising crossing | No new pulse |
| ACTIVE high, BUSY low | Rising crossing | CLEAN, discharge ramp then recharge |
| ACTIVE high, BUSY high | Rising crossing | EXTRA, leave ramp alone |
| Ramp crosses trip | No edge | Change BUSY only |

## Signal flow

```text
IN → LOWCUT → absolute mean vs FLOOR → ACTIVE
filtered audio → HYST crossing
edge samples ACTIVE and BUSY → delayed qualification → CLEAN or EXTRA
CLEAN → discharge → rising ramp vs BLANK → BUSY
```

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  time["engine · time · logic"]
  path["engine · path · mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND ±REF 5V · supply"| path
  rack -->|"5V GND · supply"| time
  hands -->|"ac · filtered audio and thresholds"| path
  hands -->|"FLOOR · filtered audio and thresholds"| path
  hands -->|"HYST · filtered audio and thresholds"| path
  hands -->|"BLANK · filtered audio and thresholds"| path
  path -->|"feedback · bipolar feedback"| hands
  path -->|"LOUD CROSS BUSY · 5 V collectors"| time
  time -->|"DUMP · 5 V timing"| path
  time -->|"CLEAN · 5 V pulses and gate"| send
  time -->|"EXTRA · 5 V pulses and gate"| send
  time -->|"ACTIVE · 5 V pulses and gate"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and condition rack power | Keyed entry, series Schottkys, PTCs, reservoirs, REF5050 and inverter, UA78L05 | 24 |
| hands | Read the playing controls and tips | Switched inputs, clamps, RC networks and wiper followers | 25 |
| send | Drive each cable independently | 1.5 kΩ isolation with remote DC feedback on contour outputs | 10 |
| time | Qualify changes before sending gates | Schmitt NAND logic and RC start inhibit, D registers and dual one-shot | 23 |
| path | Decide whether a crossing belongs to the current cycle | Variable high-pass, absolute mean, Schmitt sign receiver, ramp comparator and discharge switch | 70 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate9 | mate9.plug ↔ mate9.socket | ac, FLOOR, HYST |
| mate12 | mate12.plug ↔ mate12.socket | BLANK, NC, NC |
| mate13 | mate13.plug ↔ mate13.socket | feedback, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | CLEAN, EXTRA, ACTIVE |

## Surface and normals

Source IDs retain their kind and label. Only centre clicks are signed. Switch legends follow contact 1 then contact 3.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kLOWCUT | LOWCUT | continuous | live | Reject slower waveform motion | 15…339 Hz | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkLOWCUT |
| kFLOOR | FLOOR | continuous | secondary | Raise the minimum mean level | 0.089…0.974 V | Live, clockwise increases | Local high impedance follower | — | portkFLOOR.panel |
| sBLANK | BLANK | unipolar fader | live | Lengthen the interval after CLEAN | about 2.53…9.46 ms | Live, up increases | Local high impedance follower | Red follows the manual fraction | portsBLANK.panel |
| sHYST | HYST | unipolar fader | live | Separate crossing levels | 0.0235…0.259 V span | Live, up increases | Local high impedance follower | Red meters positive wiper voltage, reverse excursions bypass the lamp | partsHYST |
| iIN | IN | input | patch | Supply the waveform | ±3 V peak, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ series | — | portiIN.panel |
| oCLEAN | CLEAN | output | patch | Accepted cycle pulse | 0/5 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoCLEAN.panel |
| oEXTRA | EXTRA | output | patch | Rejected cycle pulse | 0/5 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoEXTRA.panel |
| oACTIVE | ACTIVE | output | patch | Signal clears FLOOR | 0/5 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoACTIVE.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Blank 0 V | 0.7 × 37.4 × .01 − 10 ln(1 − Vtrip/5) | 2.53316 ms | Vtrip 1.016 V. Ignore decision delay and small hysteresis |
| Blank 5 V | 0.7 × 37.4 × .01 − 10 ln(1 − Vtrip/5) | 9.46463 ms | Vtrip 3.008 V. Ignore decision delay and small hysteresis |
| Initial charge floor | 5 × 1.3/1001.3 | 6.49156 mV | Ramp continues to receive up to 5 µA during dump. Add the transient residue below |
| Discharge residue | 5e6 exp(−200/13.65) | 2.16611 µV | At least 200 µs CLEAN, 1.30 kΩ and 10.5 nF |
| Trigger example | 0.7 × 10 kΩ × 10 nF | 70 µs | EXTRA width. A 500 µs second arrival during a 5 ms blank leaves the ramp running |
| Cable divider | 100 / (100 + 1.5) | 0.98522 ratio | 100 kΩ receiver. Capacitive pole at 1 nF is above 106 kHz. DC contour outputs sense the tip |
| Opposed fault | 24²/1485 | 0.38788 W | 1% low 1206 limit. Single 12 V ground short draws ≤8.09 mA in this model |
| Dual rail packages | 6 × 6 + 1 × 1 + 0 × 8 + 1 × 0.05 | 37.05 mA per rail | OPA4197, OPA4191, SSI2164, TMUX6112 package allowances in order. No signal current included |
| Reference upper estimate | 2 × 0.625 + 2 × .063 + 0 × 1.25 + 1.1 | 2.476 mA | Count every pot as a load even on audio, add inverter and 1 mA reserve. Target <10 mA |
| Lamp allowance | 2 × 2.45 | 4.9 mA | 5.3 V / 2.178 kΩ rounded up. Reserve reverse current too |
| Logic feed | 9 + 3 × .54 + 0 × 1.35 | 10.62 mA | 7 regulator, 2 switching reserve, collectors, external gate and threshold. Screen below 20 mA |
| Positive rail | 37.05 + 4.9 + 2.476 + 1.2 + 10.62 + 2 + 11 | 69.246 mA | Dual packages, lamps, tracks, reference quiescent, logic, comparator packages and drive reserve |
| Negative rail | 37.05 + 11 + 1.25 × 0 + 4.9 | 52.95 mA | Dual packages, sink reserve, signed track and lamps |
| Hot rail margin | 96 − max(positive, negative) | 26.754 mA | 80% of 120 mA hold at 50 °C. Excludes faults, inrush and hot-spot coupling |

## Rejection experiment

The first pulse may reject itself, or a rejected spike may extend blanking.

Precondition ACTIVE, set measured blank to 5 ms and insert a second rising edge 0.5 ms later. Repeat with the second at 6 ms.

Proposed pass condition. One CLEAN then one EXTRA in the first trial, two CLEAN in the second. A third edge at 5.3 ms from the first must pass despite the rejected event.

## Package audit

152 proposed fitted instances across 131 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| bias.ic | 1 reference | — | bias.ic.VCC |
| five.ic | 1 logic | — | five.ic.input, five.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/portkFLOOR unity wiper buffer · 7/6/5 hands/portsBLANK plus wiper, minus E, drive B · 8/9/10 hands/portiIN sense follower, local feedback · 14/13/12 send/portoCLEAN plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/portoEXTRA plus audio, unity feedback before limit · 7/6/5 send/portoACTIVE plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 BLANK from + BLANK wiper and − BLANK unity feedback · 7/6/5 HYST from + HYST tap and − HYST unity feedback · 8/9/10 HYST B from + HYST and − HYST E · 14/13/12 ac from + LOWCUTIn and − ac unity feedback | — | handsslow1VCC, handsslow1VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, POR) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 N3 = NAND(RUN, LOUD) · 12/13/11 ACTIVE = NAND(N3, 5V) | — | timenand15V |
| timenand2 | 1/2/3 notCROSS = NAND(CROSS, CROSS) · 4/5/6 positive = NAND(notCROSS, 5V) · 9/10/8 notstrobeRC = NAND(strobeRC, strobeRC) · 12/13/11 strobe = NAND(notstrobeRC, notstrobeRC) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(positive, strobe) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 N11 = NAND(notN9, seen) · 12/13/11 notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(notN11, notoccupied) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 N15 = NAND(notN11, occupied) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 DUMP = NAND(notCLEAN, RUN) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand55V |
| pathamp1 | 1/2/3 lift from + +REF and − lift unity feedback · 7/6/5 half from + halftap and − half unity feedback · 8/9/10 rectinv from + GND and − rectinvnull · 14/13/12 rectA from + ac and − rectAsense | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 rectB from + rectinv and − rectBsense · 7/6/5 rect from + rectbus and − rect unity feedback · 8/9/10 level from + mean and − level unity feedback · 14/13/12 floor from + floorTap and − floor unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 raw from + CROSS and − raw unity feedback · 7/6/5 feedback from + feedbackhalf and − feedbacksense · 8/9/10 rampV from + ramp and − rampV unity feedback · 14/13/12 period from + reference and − period unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathcmp1 | 1/2/3 LOUD open collector, + LOUDP and − LOUDM · 7/6/5 CROSS open collector, + CROSSP and − CROSSM | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 BUSY open collector, + BUSYP and − BUSYM | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| timeff1 | 1/2/3/4/5/6 seen samples ACTIVE on positive rise. /CLR RUN, /PRE high, complement notseen · 13/12/11/10/9/8 occupied samples BUSY on positive rise. /CLR RUN, /PRE high, complement notoccupied | — | timeff15V |
| timetime1 | 13/1/2/3/14/15 CLEAN on notN13 rise at B, A low, /CLR RUN, inverse notCLEAN · 5/9/10/11/6/7 EXTRA on notN15 rise at B, A low, /CLR RUN, inverse notEXTRA | — | timetime15V |
| pathmux1 | 3/1/2 dumpSource through switch high on DUMP to ramp | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen BUSYPin/Pup and BUSYMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen CROSSPin/Pup and CROSSMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen LOUDPin/Pup and LOUDMin/Mup ratios within 0.1% of unity, then check both trips |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
