# P091-Core · Echo Relay

Play one rimshot, set unequal times and sweep PASS between local and crossed replies.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p091) · [Grouped population](P091-Core-bom.md) · [Per-instance CSV](P091-Core.csv)

## Playing states

Delay A and B independently. Route both outputs back through the matrix. At full RETURN, compare alternate line arrivals against the dry attack.

| Condition | Response |
| --- | --- |
| Timing | Nominal 156…256 ms. Control filter ≈0.4 ms. Allow 15 ms contact settling. |
| Startup | Set CUT, allow bias to settle, then select RUN. Wait one longest delay before assessing noise. |
| Reset | Power cycle clears timing. Allow 500 ms to settle with drive down. Wait for residual energy to decay. |
| Simultaneous | CUT overrides injection and feedback. Last in-flight repeats may emerge. DAMP and WET cannot alter the matrix. At full RETURN, compare alternate line arrivals against the dry attack. |
| Clipping | Limit each send before AC coupling. Reject persistent overload, even when the matrix should decay. |
| Inactive | Zero RETURN attenuates. CUT physically opens both feeds. The dry contribution remains available. |
| Failure | A middle position may reinforce both loops. |
| Recovery | Mute downstream, remove fault, discharge, reapply both rails and repeat startup. Reject persistent DC or unexpected retrigger. |
| Impedance | Keep VCO leads short and test lamp pickup. Buffered signal returns. See manifest for cable loads. |
| Depth with cable | 10 mm shoulder + 12 mm separation + estimated 21.3 mm board and rear plug allowance. Reserve 53…58 mm including uncertain bend. |
| Processing | Internal clocked echo RAM on each line, no host program. |

## Signal flow

~~~text
IN → injection switch → two summing stages ← gated SSI returns
A/B sums → clamps → delay filters → A/B tips and matrix
A+B → bright / low-pass → DAMP → WET against IN → MIX
~~~

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  time["engine · time · logic"]
  local["engine · local · power"]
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
  rack -->|"VCC GND · supply"| local
  local -->|"VA GND · 5 V analog power"| path
  hands -->|"MIX · audio"| send
  hands -->|"IN · signal or control"| path
  hands -->|"XCV · signal or control"| path
  hands -->|"TIME1tap · signal or control"| path
  hands -->|"TIME2tap · signal or control"| path
  hands -->|"PASS · signal or control"| path
  hands -->|"RETURN · signal or control"| path
  hands -->|"KILL · 5 V events"| time
  path -->|"A · analog drive"| send
  path -->|"B · analog drive"| send
  path -->|"BRIGHT · wet audio"| hands
  path -->|"DARK · wet audio"| hands
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 26 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 44 |
| send | Separate cable loads | Unity before 1.5 kΩ except dedicated spring ballast | 10 |
| time | Suppress power-on events | 5 V Schmitt logic and RC release | 7 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 13 |
| path | Distribute timed answers | Two PT2399S wet paths, four exponential gain cells, separate feedback switches and an isolated monitor blend | 166 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate10 | mate10.plug ↔ mate10.socket | 5V, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | IN, XCV, TIME1tap |
| mate18 | mate18.plug ↔ mate18.socket | TIME2tap, PASS, RETURN |
| mate21 | mate21.plug ↔ mate21.socket | KILL, NC, NC |
| mate22 | mate22.plug ↔ mate22.socket | A, B, NC |
| mate24 | mate24.plug ↔ mate24.socket | BRIGHT, DARK, NC |

## Surface and normals

Legends retain their source text. All tracks have continuous travel. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | input | patch | Excite both lines and supply the dry mix | ±3 V audio | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiIN.panel |
| iXCV | XCV | input | patch | Bias PASS toward crossing with positive CV | ±5 V | 0 V | 1 MΩ, 4.7 kΩ sense limit | — | fiXCV.panel |
| oA | A | output | patch | First recovered delay | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoA |
| oB | B | output | patch | Second recovered delay | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoB |
| oMIX | MIX | output | patch | Blend dry with the damped pair | ±6 V ceiling | Quiet after settling | 1.5 kΩ to ≥100 kΩ, ≤1 nF | — | partoMIX |
| sTIME1 | TIME1 | unipolar fader | live | Set first VCO resistance | ≈156…256 ms | Up lengthens | 10 kΩ rheostat, no detent | Meter VCO divider voltage. Brightness is qualitative | partsTIME1 |
| sTIME2 | TIME2 | unipolar fader | live | Set second VCO resistance | ≈156…256 ms | Up lengthens | 10 kΩ rheostat, no detent | Meter VCO divider voltage. Brightness is qualitative | partsTIME2 |
| sPASS | PASS | unipolar fader | live | Move returns from local to opposite line | 0…1 | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsPASS.panel |
| sRETURN | RETURN | unipolar fader | live | Raise both loop gains | 0…full limited feedback | Live, up increases | Buffered wiper, no detent | Red follows manual travel, excludes modulation | fsRETURN.panel |
| kDAMP | DAMP | continuous | secondary | Turn from bright to filtered repeats at MIX only | 0…1 | Live, clockwise increases | Buffered wiper, no detent | — | partkDAMP |
| kWET | WET | continuous | secondary | Fade MIX from dry to repeats | 0…1 | Live, clockwise increases | Buffered wiper, no detent | — | partkWET |
| tKILL | KILL | two-state toggle | live | RUN recirculates. CUT opens both feedback paths and blocks injection | Two positions | Maintained, open then grounded | 10 kΩ pull-up | RUN → CUT | parttKILL |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Audio rail | .768 × (1 + 55.7/10) | 5.04576 V | TPS562208 SLVSD91D §§5.5, 7.2.2. Calculated 4.866…5.229 V corners. Require ≤5.30 V including ripple. |
| VA nominal | 5 × 10 + 2 × .1 | 50.2 µF | Entire direct rail including pin bypass. Verify 20…68 µF effective under bias and temperature. |
| VA lower screen | 50 × .90 × .85 × .60 | 22.95 µF | Exclude bypass credit. Require ≥60% combined retention after initial tolerance and temperature. |
| VA upper screen | (50 + .1 × 2) × 1.10 × 1.15 | 63.503 µF | No loss assumed. Recheck effective LC, load steps and start-up before accepting the reduced reservoirs. |
| VA charging current | 63.50300 µF × 6 V/ms | 0.38102 A | Conditional ramp ceiling. Allow another 0.65 A for all indirect loads including bias charging. |
| Buck ripple | (12/4)/(3.3 × .45) | 2.0202 A pp | Upper envelope over the ramp. Require effective L ≥3.3 µH and switching ≥450 kHz in this model. |
| Start peak | charging + .65 + ripple/2 | 2.04112 A | Screen at 2.10 A peak against 2.32 A derated. Check actual waveform and hot saturation. |
| Start RMS | sqrt((charging + .65)² + ripple²/12) | 1.18452 A | Triangular envelope. Screen at 1.20 A RMS against 1.60 A derated. Inrush excluded from continuous rail budget. |
| First repeat | 3 × 10/100 × 14.7/19.4 × 10^(−0.5/20) × 5.1 | 1.09448 V peak | Either direct port before cable, no feedback, nominal 4 MHz midband, excludes coupling losses. |
| Loop ceiling | 20/51 × 10^(2.5/20) × 1.1 × 1.05 × 1.03 | 0.62213 per pass | Conditional measured row sum ≤1.10 including control error, filters ≤1.05 relative, 3% resistor allowance. Verify all frequencies. |
| Time floor | 10 × .99 | 9.9 kΩ | Above 6.6 kΩ at 5 MHz. Verify cold startup and wiper failure. |
| Reference load | .63 × 4 + .063 × 2 + 1.3 | 3.946 mA | Include even signal tracks as a reserve and allow 1.3 for inverter, thresholds, ADC bias and loss subtractors. |
| Integral lights | 2.31 × 4 | 9.24 mA | At 5.01 V and 2178 Ω minimum, include time meters at full travel. |
| Converted rail input | (5.30 × 62 + 4.75 × 0)/(.80 × 11.3) | 36.34956 mA | Upper rail ceilings, 80% efficiency assumption. Include control losses in reserve. Check low-load switching and hot protected input. |
| Positive rail | 27 + 9.24 + 3.946 + 1.2 + 36.3496 + 10 + 5 | 92.73556 mA | Dual rail packages, lamps, reference load and IQ, both bucks, logic and signal reserve. Check rail minimum and heating. |
| Negative rail | 27 + 5 + 1 | 33 mA | Dual rail ICs, drive allowance and bias sink. |
| Hot PTC margin | 96 − larger rail | 3.26444 mA | 50 °C still-air screening assumption. Excludes faults. |

## Rejection experiment

A middle position may reinforce both loops.

Log isolated and simultaneous impulses at both time stops and five PASS positions. Throw CUT after the second arrival. Sweep VA startup and load at rail and temperature extremes, including hot restart.

Proposed pass condition. Loop peak ratio below 0.7 per circulation above noise. No regenerated arrival one longest transit after CUT. Require 20…68 µF effective, settled VA 4.5…5.30 V, no hiccup or growing oscillation and coil ≤2.10 A peak, ≤1.20 A RMS.

## Package audit

266 proposed fitted instances across 241 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/fiIN sense follower, local feedback · 7/6/5 hands/fiXCV sense follower, local feedback · 8/9/10 hands/fsPASS plus wiper, minus E, drive B · 14/13/12 hands/fsRETURN plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| Aline | 1 A delay and reconstruction | — | Alinedec0 |
| Bline | 1 B delay and reconstruction | — | Blinedec0 |
| sendlow1 | 1/2/3 Adrive from + A and − Adrive unity feedback · 7/6/5 Bdrive from + B and − Bdrive unity feedback · 8/9/10 MIXdrive from + MIX and − MIXdrive unity feedback | 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 loss from + losshalf and − losssense · 7/6/5 cvHalf from + cvHalftap and − cvHalf unity feedback · 8/9/10 steer from + steertap and − steer unity feedback · 14/13/12 inverse from + inversehalf and − inversesense | — | pathlow1VCC, pathlow1VEE |
| pathlow2 | 1/2/3 stay from + staytap and − stay unity feedback · 7/6/5 cross from + crosstap and − cross unity feedback · 8/9/10 Areturn from + GND and − Areturnsum · 14/13/12 Aexcite from + GND and − Aexcite virtual ground | — | pathlow2VCC, pathlow2VEE |
| pathlow3 | 1/2/3 Atap from + AACout and − Atap unity feedback · 7/6/5 A from + GND and − A virtual ground · 8/9/10 Breturn from + GND and − Breturnsum · 14/13/12 Bexcite from + GND and − Bexcite virtual ground | — | pathlow3VCC, pathlow3VEE |
| pathlow4 | 1/2/3 Btap from + BACout and − Btap unity feedback · 7/6/5 B from + GND and − B virtual ground · 8/9/10 BRIGHT from + GND and − BRIGHT virtual ground · 14/13/12 DARK from + DARKpole and − DARK unity feedback | — | pathlow4VCC, pathlow4VEE |
| handsslow1 | 1/2/3 TIME1B from + TIME1tap and − TIME1E · 7/6/5 TIME2B from + TIME2tap and − TIME2E · 8/9/10 PASS from + PASS wiper independent of lamp and − PASS unity feedback · 14/13/12 RETURN from + RETURN wiper independent of lamp and − RETURN unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 DAMP from + DAMPtap and − DAMP unity feedback · 7/6/5 MIX from + WETtap and − MIX unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notKILL = NAND(KILL, KILL) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notKILL) · 4/5/6 notN5 = NAND(N5, N5) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand25V |
| handsnand1 | 1/2/3 KILL from tied KILLrc, grounded selects second state | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | handsnand15V |
| pathmux1 | 3/1/2 IN through switch high on notN5 to fresh · 14/16/15 Areturn through switch high on notN5 to Afeed · 11/9/10 Breturn through switch high on notN5 to Bfeed | 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| cell1 | 2/3/4 AsameI, control stay, current into Areturnsum · 7/6/5 AswapI, control cross, current into Areturnsum · 10/11/12 BsameI, control stay, current into Breturnsum · 15/14/13 BswapI, control cross, current into Breturnsum | — | cell1VCC, cell1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PT2399S | application | Transfer at design extremes uncertain | Confirm wide body and V1.9 time curve at both limits, including hot restart. |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
