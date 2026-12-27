# P086-Core · Ghost Window

Patch a sustained tone to IN. Strike KEY repeatedly and pinch FLOOR and ROOF around the weaker strikes with SOFT fixed.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p086) · [Grouped population](P086-Core-bom.md) · [Per-instance CSV](P086-Core.csv)

## Playing states

Average the absolute key and require both threshold tests plus positive width. Slew gain after the decision. Only the interval is admitted, with a deliberate minimum width.

| Condition | Response |
| --- | --- |
| Timing | 10…110 ms mean. MASK leads the 1…22 ms blend of two attack and release poles. Allow five longest time constants. |
| Startup | Power inhibit forces MASK down. Wait 0.7 s on a quiet key for the detector to settle. No deliberate bypass. |
| Reset | STOP suppresses admission until RUN returns. Full reset requires both rails off and capacitors discharged. |
| Simultaneous | KEY plug replaces the IN normal. A closing width veto wins over either comparator and leaves only the release tail. |
| Clipping | Above 3 V peak the mean can exceed the set range. Guard and gate do not guarantee silence during rail faults. |
| Inactive | Below or above the accepted region the gain command relaxes toward mute. An unplugged IN cannot supply program audio. |
| Failure | Offsets or hysteresis might keep a backwards interval alive. |
| Recovery | Remove fault and mute the downstream patch. Verify both rails, then repeat startup and the rejection test before use. |
| Impedance | Raw track ends and knob timing capacitors stay on the front. Summing, gain and sample nodes stay on their own board. Only buffered signals, logic and rails cross. |
| Depth with cable | 10 mm shoulder + two 1.6 mm boards + 12 mm spacer + assumed 18 mm plug = 43.2 mm behind plate. Allow 10…15 mm extra bend pending cable measurement. |

| Prior condition | Event | Proposed response |
| --- | --- | --- |
| STOP or invalid width | Any key and mode | MASK low, begin shaped close |
| Valid, outside | level enters interval | MASK high, begin shaped opening |
| Valid, inside | level leaves interval | MASK low, slew toward silence |
| At either limit | No trip across hysteresis | Keep the prior comparator state |

## Signal flow

```text
KEY (normal IN) → absolute value → HOLD mean
mean vs FLOOR and ROOF → inside → width and RUN veto → MASK
MASK → switched reference → quick/rounded blend SOFT → gain CV
IN → exponential gain → PASS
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
  hands -->|"IN · audio and buffered control"| path
  hands -->|"KEY · audio and buffered control"| path
  hands -->|"level · audio and buffered control"| path
  hands -->|"FLOOR · audio and buffered control"| path
  hands -->|"ROOF · audio and buffered control"| path
  hands -->|"SOFT · audio and buffered control"| path
  path -->|"magnitude · rectified"| hands
  path -->|"PASS · audio"| send
  time -->|"MASK · gate"| send
  path -->|"ABOVE BELOW VALID · 5 V collector"| time
  time -->|"MASK · gate"| path
  time -->|"notMASK · gate"| path
  path -->|"targetDrive · gain target"| hands
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and condition rack power | Keyed entry, series Schottkys, PTCs, reservoirs, REF5050 and inverter, UA78L05 | 24 |
| hands | Read the playing controls and tips | Switched inputs, clamps, RC networks and wiper followers | 40 |
| send | Drive each cable independently | 1.5 kΩ isolation with remote DC feedback on contour outputs | 9 |
| time | Qualify changes before sending gates | Schmitt NAND logic and RC start inhibit | 9 |
| path | Admit a range of playing strengths | Precision maximum, biased Schmitt pair, independent width comparator, switched reference and exponential gain | 84 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate9 | mate9.plug ↔ mate9.socket | IN, KEY, level |
| mate12 | mate12.plug ↔ mate12.socket | FLOOR, ROOF, SOFT |
| mate15 | mate15.plug ↔ mate15.socket | magnitude, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | PASS, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | MASK, NC, NC |
| mate21 | mate21.plug ↔ mate21.socket | targetDrive, NC, NC |

## Surface and normals

Source IDs retain their kind and label. Only centre clicks are signed. Switch legends follow contact 1 then contact 3.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kHOLD | HOLD | continuous | secondary | Lengthen detector averaging | 10…110 ms | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkHOLD |
| sFLOOR | FLOOR | unipolar fader | live | Raise minimum level | 0…5 V | Live, up increases | Local high impedance follower | Red follows the manual fraction | portsFLOOR.panel |
| sROOF | ROOF | unipolar fader | live | Raise maximum level | 0…5 V | Live, up increases | Local high impedance follower | Red follows the manual fraction | portsROOF.panel |
| sSOFT | SOFT | unipolar fader | live | Blend toward slow gain transitions | 1…22 ms endpoints | Live, up increases | Local high impedance follower | Red meters positive wiper voltage, reverse excursions bypass the lamp | partsSOFT |
| iIN | IN | input | patch | Supply the waveform | ±3 V peak, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ series | — | portiIN.panel |
| iKEY | KEY | input | patch | Replace the internal detector source | ±3 V peak, DC coupled | buffered IN via 1.5 kΩ | 1 MΩ tip, 4.7 kΩ series | — | portiKEY.panel |
| oPASS | PASS | output | patch | Listen through the shaped window | ±3 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoPASS.panel |
| oMASK | MASK | output | patch | Unsmoothed admission gate | 0/5 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoMASK.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Admitted plateau | 2 V × 10^(−0/20) × 100/101.5 | 1.97044 V peak | Settled detector 1.5 V between 0.8 and 2.2 V, FOLLOW absent |
| Closed attenuation | 5 / (2 × 0.033) | 75.75758 dB nominal | Settled zero command, ignore feedthrough. About 0.49 mV for 3 V in |
| Width guard | 2 × (5 × 2.2/102.2 + 0.01175) | 0.23876 V | Nominal reopen. Close near 0.192 V before the ordering can reverse |
| Cable divider | 100 / (100 + 1.5) | 0.98522 ratio | 100 kΩ receiver. Capacitive pole at 1 nF is above 106 kHz. DC contour outputs sense the tip |
| Opposed fault | 24²/1485 | 0.38788 W | 1% low 1206 limit. Single 12 V ground short draws ≤8.09 mA in this model |
| Dual rail packages | 7 × 6 + 2 × 1 + 1 × 8 + 1 × 0.05 | 52.05 mA per rail | OPA4197, OPA4191, SSI2164, TMUX6112 package allowances in order. No signal current included |
| Reference upper estimate | 3 × 0.625 + 1 × .063 + 0 × 1.25 + 1.1 | 3.038 mA | Count every pot as a load even on audio, add inverter and 1 mA reserve. Target <10 mA |
| Lamp allowance | 3 × 2.45 | 7.35 mA | 5.3 V / 2.178 kΩ rounded up. Reserve reverse current too |
| Logic feed | 9 + 3 × .54 + 0 × 1.35 | 10.62 mA | 7 regulator, 2 switching reserve, collectors, external gate and threshold. Screen below 20 mA |
| Positive rail | 52.05 + 7.35 + 3.038 + 1.2 + 10.62 + 2 + 13 | 89.258 mA | Dual packages, lamps, tracks, reference quiescent, logic, comparator packages and drive reserve |
| Negative rail | 52.05 + 13 + 1.25 × 0 + 7.35 | 72.4 mA | Dual packages, sink reserve, signed track and lamps |
| Hot rail margin | 96 − max(positive, negative) | 6.742 mA | 80% of 120 mA hold at 50 °C. Excludes faults, inrush and hot-spot coupling |

## Rejection experiment

Offsets or hysteresis might keep a backwards interval alive.

Step KEY magnitude 0…3…0 V by 20 mV, waiting 0.7 s per step, with limits 0.8 and 2.2 V. Repeat with limits reversed.

Proposed pass condition. One connected pass band per direction and MASK low throughout reversal. After 150 ms at invalid width require PASS below 1% of the carrier.

## Package audit

166 proposed fitted instances across 136 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| bias.ic | 1 reference | — | bias.ic.VCC |
| five.ic | 1 logic | — | five.ic.input, five.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/portsFLOOR plus wiper, minus E, drive B · 7/6/5 hands/portsROOF plus wiper, minus E, drive B · 8/9/10 hands/portiIN sense follower, local feedback · 14/13/12 hands/portiKEY sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/portoPASS plus audio, unity feedback before limit · 7/6/5 send/portoMASK plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 FLOOR from + FLOOR wiper and − FLOOR unity feedback · 7/6/5 ROOF from + ROOF wiper and − ROOF unity feedback · 8/9/10 SOFT from + SOFT tap and − SOFT unity feedback · 14/13/12 SOFT B from + SOFT and − SOFT E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 level from + HOLDRC and − level unity feedback · 7/6/5 quick from + quickcap and − quick unity feedback · 8/9/10 rounded from + roundedcap and − rounded unity feedback | 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, POR) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 N3 = NAND(ABOVE, BELOW) · 12/13/11 notN3 = NAND(N3, N3) | — | timenand15V |
| timenand2 | 1/2/3 INSIDE = NAND(N3, 5V) · 4/5/6 N6 = NAND(VALID, RUN) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 N8 = NAND(INSIDE, notN6) | — | timenand25V |
| timenand3 | 1/2/3 MASK = NAND(N8, 5V) · 4/5/6 notMASK = NAND(MASK, MASK) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| pathamp1 | 1/2/3 magnitudeinv from + GND and − magnitudeinvnull · 7/6/5 magnitudeA from + KEY and − magnitudeAsense · 8/9/10 magnitudeB from + magnitudeinv and − magnitudeBsense · 14/13/12 magnitude from + magnitudebus and − magnitude unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 lift from + +REF and − lift unity feedback · 7/6/5 half from + halftap and − half unity feedback · 8/9/10 gap from + gaphalf and − gapsense · 14/13/12 minimum from + minimumtap and − minimum unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 halfGap from + halfGaptap and − halfGap unity feedback · 7/6/5 targetDrive from + target and − targetDrive unity feedback · 8/9/10 close from + closehalf and − closesense · 14/13/12 atten from + attentap and − atten unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 PASSinv from + GND and − PASSinvnull · 7/6/5 PASS from + GND and − PASSsum | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathcmp1 | 1/2/3 ABOVE open collector, + ABOVEP and − ABOVEM · 7/6/5 BELOW open collector, + BELOWP and − BELOWM | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 VALID open collector, + VALIDP and − VALIDM | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| pathmux1 | 3/1/2 passFeed through switch high on MASK to target · 14/16/15 muteFeed through switch high on notMASK to target | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| cell1 | 2/3/4 PASSvcaI, control atten, current into PASSsum | 7/6/5 Ground I, VC and O · 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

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
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen ABOVEPin/Pup and ABOVEMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen BELOWPin/Pup and BELOWMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen VALIDPin/Pup and VALIDMin/Mup ratios within 0.1% of unity, then check both trips |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
