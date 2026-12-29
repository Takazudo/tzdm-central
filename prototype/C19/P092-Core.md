# P092-Core · Spring Brake

Fire a short chord into the tank, let it bloom and pull BRAKE down on the next beat.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p092) · [Grouped population](P092-Core-bom.md) · [Per-instance CSV](P092-Core.csv)

## Playing states

FIRE admits a slice. Recovery continues independently of the drive window. ADD retains half dry. Shortening OPEN reduces drive energy without chopping the dry attack.

| Condition | Response |
| --- | --- |
| Timing | 7…77 ms nominal slice. Allow 0.5 ms per gain control time constant, 15 ms for THRU. |
| Startup | Start with HIT down and FIRE low. After RC release send a new rising edge. |
| Reset | Power cycle clears timing. Allow 500 ms to settle with drive down. Wait for residual energy to decay. |
| Simultaneous | Ignore FIRE during SLICE. Pulling BRAKE never retriggers HIT. THRU affects only the dry feed. ADD retains half dry. Shortening OPEN reduces drive energy without chopping the dry attack. |
| Clipping | Keep pickup below 30 mV peak and excite with ±3 V or less. Limit fast edges after HIT to 3.65 V peak at the driver. Stop on driver heat, hum or clipping. |
| Inactive | Closing BRAKE leaves the mechanics ringing. WET on THRU removes the dry branch. |
| Failure | Coil mismatch could heat the driver or induce a sustained oscillation. |
| Recovery | Mute downstream, remove fault, discharge, reapply both rails and repeat startup. Reject persistent DC or unexpected retrigger. |
| Impedance | Pickup preamp stays at the front. Test OPEN timing lead parasitics. Buffered signal returns. See manifest for cable loads. |
| Depth with cable | 10 mm shoulder + 12 mm separation + estimated 21.3 mm board and rear plug allowance. Reserve 53…58 mm including uncertain bend. |

## Signal flow

~~~text
IN → HPF → SLICE → HIT → limiter → ballast → DRIVE ⇢ tank ⇢ PICK
PICK → two gains → WASH → BRAKE → WET → MIX ← THRU × IN
~~~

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
  hands -->|"VCC VEE GND · power"| send
  rack -->|"VCC VEE GND ±REF · power"| path
  rack -->|"5V GND · supply"| time
  time -->|"RUN and qualified commands · 5 V logic"| path
  rack -->|"5V · logic bias"| hands
  rack -->|"GND · logic bias"| hands
  rack -->|"CREF · threshold"| hands
  rack -->|"GND · threshold"| hands
  hands -->|"HPF · signal or control"| path
  hands -->|"OPEN · signal or control"| path
  hands -->|"HIT · signal or control"| path
  hands -->|"WASH · signal or control"| path
  hands -->|"BRAKE · signal or control"| path
  hands -->|"IN · signal or control"| path
  hands -->|"RECOVER · signal or control"| path
  hands -->|"THRU · 5 V events"| time
  hands -->|"FIRE · 5 V events"| time
  path -->|"DRIVE · analog drive"| send
  path -->|"WET · analog drive"| send
  path -->|"MIX · analog drive"| send
  path -->|"OPEN · timing resistance"| time
  hands -->|"+REF -REF · clamp references"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 30 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 60 |
| send | Separate cable loads | Unity before 1.5 kΩ except dedicated spring ballast | 32 |
| time | Suppress power-on events | 5 V Schmitt logic and RC release | 9 |
| path | Turn a strike into a separately gated wash | Non-retriggerable gate, exponential drive, bipolar limiter and ballasted power buffer, two-stage recovery and cascaded return cells | 61 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate10 | mate10.plug ↔ mate10.socket | 5V, GND, NC |
| mate12 | mate12.plug ↔ mate12.socket | CREF, GND, NC |
| mate14 | mate14.plug ↔ mate14.socket | HPF, OPEN, HIT |
| mate17 | mate17.plug ↔ mate17.socket | WASH, BRAKE, IN |
| mate20 | mate20.plug ↔ mate20.socket | RECOVER, NC, NC |
| mate21 | mate21.plug ↔ mate21.socket | THRU, FIRE, NC |
| mate23 | mate23.plug ↔ mate23.socket | DRIVE, WET, MIX |

## Surface and normals

Legends retain their source text. All tracks have continuous travel. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kHPF | HPF | continuous | secondary | Remove bass from excitation | 145 Hz…1.59 kHz | Live, clockwise increases | 10…110 kΩ high-pass leg | — | partkHPF |
| kOPEN | OPEN | continuous | secondary | Lengthen the strike window | ≈7…77 ms | Live, clockwise increases | 0…100 kΩ timing resistance | — | partkOPEN |
| tTHRU | THRU | two-state toggle | live | WET removes dry from MIX. ADD includes it | Two positions | Maintained, open then grounded | 10 kΩ pull-up | WET → ADD | parttTHRU |
| sHIT | HIT | unipolar fader | live | Raise drive current | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsHIT.panel |
| sWASH | WASH | unipolar fader | live | Raise recovered level | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsWASH.panel |
| sBRAKE | BRAKE | unipolar fader | live | Pull down to close the return | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsBRAKE.panel |
| iIN | IN | input | patch | Audio to the strike and dry branches | ±3 V audio | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiIN.panel |
| iFIRE | FIRE | input | patch | Trigger one slice | 0…5 V, ≥1 ms | 0 V | 100 kΩ load plus 100 kΩ sense | — | fiFIRE.panel |
| iPICK | PICK | input | patch | Receive isolated tank output | ±30 mV target | 0 V | 100 kΩ, 1.5 kΩ series. Tank only | — | pickupTip |
| oDRIVE | DRIVE | output | patch | Feed isolated tank input only | ≈12 mA peak at 1 kHz | Quiet after settling | 250 Ω ballast into 8…10 Ω at 1 kHz, isolated | — | partoDRIVE |
| oWET | WET | output | patch | Gated recovery | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | foWET.panel |
| oMIX | MIX | output | patch | Half wet plus optional half dry | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | foMIX.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Window endpoints | .7 × (10 + 100) × 1 | 77 ms max nominal | 7 ms at minimum. Effective C, track and timer coefficient need testing. |
| Driver current | 3000 / hypot(250 + .8, 10) | 11.95223 mA peak | 3 V at unity HIT, 1 kHz inductive approximation. Current flatness deteriorates with frequency. |
| Fast edge | 6 × (1 − exp(−50/1100)) × 1100/50 | 5.86568 V peak | Settled −3 to +3 V over 50 µs, 110 kΩ and 10 nF. Reverse the edge too. Bound a full excursion by 6 V. |
| Limiter references | 5 × 74.8 / (51 + 74.8) | 2.97297 V magnitude | Two independent buffered dividers. Require each within ±3.05 V including offset and clamp current. |
| Ballast limit | 1000 × (3.05 + .50 + .10)/(1500 × .99 / 6) | 14.74747 mA peak | Shorted load, conditional diode drop ≤0.50 V and 100 mV total dynamic error. Reject driver peaks above 3.65 V. |
| Power buffer heating | (24 × .010 + 12 × .015) × 96.7 | 40.614 °C rise | Conservative continuous output envelope. Require hot dummy test, including clamp and driver dissipation. |
| Pickup | 0.020 × (1 + 100/10)² | 2.42 V peak | Both gains full. Check ±30 mV before overload. |
| Return attenuation | 2.5/.033 | 75.75758 dB | BRAKE down at nominal control slope. WASH remains independent. |
| Reference load | .63 × 3 + .063 × 2 + 1.3 | 3.316 mA | Include even signal tracks as a reserve and allow 1.3 for inverter, thresholds, ADC bias and loss subtractors. |
| Integral lights | 2.31 × 3 | 6.93 mA | At 5.01 V and 2178 Ω minimum, include time meters at full travel. |
| Converted rail input | (5.30 × 0 + 4.75 × 0)/(.80 × 11.3) | 0.0 mA | Upper rail ceilings, 80% efficiency assumption. Include control losses in reserve. Check low-load switching and hot protected input. |
| Positive rail | 47 + 6.93 + 3.316 + 1.2 + 0.0000 + 11.14 + 22 | 91.586 mA | Dual rail packages, lamps, reference load and IQ, both bucks, logic and signal reserve. Check rail minimum and heating. |
| Negative rail | 47 + 22 + 1 | 70 mA | Dual rail ICs, drive allowance and bias sink. |
| Hot PTC margin | 96 − larger rail | 4.414 mA | 50 °C still-air screening assumption. Excludes faults. |

## Rejection experiment

Coil mismatch could heat the driver or induce a sustained oscillation.

Start on the dummy specified in the notes. After separate coil approval compare long and short OPEN with a sustained input. Pull BRAKE at 500 ms. With full HIT and FIRE open apply both ±3 V reversals in 50 µs at maximum HPF resistance. Check driver pin 6 and ballast current on 10 Ω and shorted dummies.

Proposed pass condition. Peak drive under 15 mA, no sustained oscillation, shorter drive interval and earlier crossing of a fixed audible threshold. Dry change under 0.2 dB and wet drop above 40 dB in 10 ms. Require |pin 6| ≤3.65 V and |drive| <15 mA including overshoot.

## Package audit

192 proposed fitted instances across 159 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/fsHIT plus wiper, minus E, drive B · 7/6/5 hands/fsWASH plus wiper, minus E, drive B · 8/9/10 hands/fsBRAKE plus wiper, minus E, drive B · 14/13/12 hands/fiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/foWET plus audio, unity feedback before limit · 7/6/5 send/foMIX plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/fiFIRE plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| receiver | 1/2/3 P1 from protected coil, negative input P1fb · 7/6/5 RECOVER from P1AC, negative input P2fb | — | receiverdec0, receiverdec1 |
| driver | 6/2/3 Drive six parallel ballast branches | — | driverdec0, driverdec1, driverdec2, driverdec3 |
| sendlow1 | 1/2/3 upper from + uppertap and − upper unity feedback · 7/6/5 lower from + lowertap and − lower unity feedback | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 HITloss from + HITlosshalf and − HITlosssense · 7/6/5 HITgain from + HITgaintap and − HITgain unity feedback · 8/9/10 WASHloss from + WASHlosshalf and − WASHlosssense · 14/13/12 WASHgain from + WASHgaintap and − WASHgain unity feedback | — | pathlow1VCC, pathlow1VEE |
| pathlow2 | 1/2/3 BRAKEloss from + BRAKElosshalf and − BRAKElosssense · 7/6/5 BRAKEgain from + BRAKEgaintap and − BRAKEgain unity feedback · 8/9/10 DRIVE from + GND and − DRIVEsum · 14/13/12 wash from + GND and − washsum | — | pathlow2VCC, pathlow2VEE |
| pathlow3 | 1/2/3 WET from + GND and − WETsum · 7/6/5 MIX from + GND and − MIX virtual ground | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow3VCC, pathlow3VEE |
| handsslow1 | 1/2/3 HPF from + HPFnode and − HPF unity feedback · 7/6/5 HIT from + HIT wiper independent of lamp and − HIT unity feedback · 8/9/10 WASH from + WASH wiper independent of lamp and − WASH unity feedback · 14/13/12 BRAKE from + BRAKE wiper independent of lamp and − BRAKE unity feedback | — | handsslow1VCC, handsslow1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) | 12/13/11 Both inputs grounded, Y open | timenand15V |
| handsnand1 | 1/2/3 THRU from tied THRUrc, grounded selects second state | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | handsnand15V |
| timetime1 | 13/1/2/3/14/15 SLICE on B FIRE rise, A GND, clear RUN, complement open | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathmux1 | 3/1/2 HPF through switch high on SLICE to hitWindow · 14/16/15 IN through switch high on THRU to dry | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| cell1 | 2/3/4 strikeCellI, control HITgain, current into DRIVEsum · 7/6/5 washCellI, control WASHgain, current into washsum · 10/11/12 brakeCellI, control BRAKEgain, current into WETsum | 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA1652AIDR | application | Transfer at design extremes uncertain | Measure hum and gain with actual output-coil impedance and long pickup cable. |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| OPA551UA | application | Transfer at design extremes uncertain | Prove short, coil kickback and thermal margin on an isolated dummy load before attaching the tank. |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 6 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| mechanical | Accutronics 9AB2D1B isolated external tank, TAD Z-9AB2D1B | 1 |
| lead | Separate shielded 3.5 mm TS to RCA leads | 2 |
