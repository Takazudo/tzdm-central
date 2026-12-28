# P087-Core · Attack Share

Feed a drum to IN, send TIP into a short effect and return REST dry. Extend SLOW without changing FAST, then move EDGE alone.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p087) · [Grouped population](P087-Core-bom.md) · [Per-instance CSV](P087-Core.csv)

## Playing states

Subtract two filtered copies of the rectified detector. Increase the share with BIAS, clamp negatives and subtract the actual extracted audio before either fader. At full faders the original is recovered by summing the two contributions.

| Condition | Response |
| --- | --- |
| Timing | FAST resolves the tip before SLOW catches up. Both are symmetric averages. Servo stability and minimum reproducible pulse width need measurement. |
| Startup | No digital memory. Mute downstream during power up. Leave SENSE quiet for 100 ms to settle the slow detector and check SUM. |
| Reset | Passive decay restores both contours. No reset jack. Full reset requires both rails off and capacitors discharged. |
| Simultaneous | The detector plug takes precedence. A positive bias can sustain TIP through a steady note. Independent faders apply after subtraction. |
| Clipping | The servo limits near unity once the reference cell reaches 0 V control. Saturated extraction can spoil reconstruction through the summer. |
| Inactive | Zero difference at neutral BIAS sends about 99.97% to REST after settling. Lowering EDGE does not put its removed audio back into REST. |
| Failure | Phase lag in the subtraction path can leave a narrow spike at the split. |
| Recovery | Remove fault and mute the downstream patch. Verify both rails, then repeat startup and the rejection test before use. |
| Impedance | Raw track ends and knob timing capacitors stay on the front. Summing, gain and sample nodes stay on their own board. Only buffered signals, logic and rails cross. |
| Depth with cable | 10 mm shoulder + two 1.6 mm boards + 12 mm spacer + assumed 18 mm plug = 43.2 mm behind plate. Allow 10…15 mm extra bend pending cable measurement. |

| Prior condition | Event | Proposed response |
| --- | --- | --- |
| Quiet or opposite edge | FAST − SLOW + BIAS/11 ≤ 25 mV | Settled nominal extraction below 1%, remainder before BODY |
| Partial share | 25 mV to 1.024 V | Servo divides input. Recombine after both trims |
| Large edge | Above 1.024 V | Unity ceiling, steering diode sinks surplus above 1.036 V |

## Signal flow

```text
SENSE (normal IN) → absolute value → FAST and SLOW → difference
difference + scaled BIAS → positive edge → servo with bleed and overload return → shared VC
+REF → reference cell → refNull → refSense → negative servo feedback
IN × gain → extracted → EDGE → TIP
IN − extracted → BODY → REST
TIP + REST before limits → SUM
```

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  path["engine · path · analog"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND ±REF · supply"| path
  hands -->|"TIP · buffered signal"| send
  hands -->|"REST · buffered signal"| send
  hands -->|"SUM · buffered signal"| send
  hands -->|"IN · buffered audio or contour"| path
  hands -->|"SENSE · buffered audio or contour"| path
  hands -->|"immediate · buffered audio or contour"| path
  hands -->|"average · buffered audio or contour"| path
  hands -->|"BIAS · buffered audio or contour"| path
  path -->|"rect · absolute audio and split"| hands
  path -->|"extracted · absolute audio and split"| hands
  path -->|"remainder · absolute audio and split"| hands
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and condition rack power | Keyed entry, series Schottkys, PTCs, reservoirs, REF5050 and inverter | 20 |
| hands | Read the playing controls and tips | Switched inputs, clamps, RC networks and wiper followers | 43 |
| send | Drive each cable independently | 1.5 kΩ isolation with remote DC feedback on contour outputs | 9 |
| path | Distribute an edge and its exact remainder | Separated RC averages, precision floor, isolated reference transimpedance, anti-windup servo and differential return | 75 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate11 | mate11.plug ↔ mate11.socket | IN, SENSE, immediate |
| mate14 | mate14.plug ↔ mate14.socket | average, BIAS, NC |
| mate16 | mate16.plug ↔ mate16.socket | rect, extracted, remainder |

## Surface and normals

Source IDs retain their kind and label. Only centre clicks are signed. Switch legends follow contact 1 then contact 3.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sEDGE | EDGE | unipolar fader | live | Set extracted level | 0…1 | Live, up increases | Local high impedance follower | Red meters positive wiper voltage, reverse excursions bypass the lamp | partsEDGE |
| sBODY | BODY | unipolar fader | live | Set complementary level | 0…1 | Live, up increases | Local high impedance follower | Red meters positive wiper voltage, reverse excursions bypass the lamp | partsBODY |
| kFAST | FAST | continuous | live | Stretch the immediate contour | 10 µs…1.01 ms | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkFAST |
| kSLOW | SLOW | continuous | live | Stretch the reference contour | 2…12 ms | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkSLOW |
| bBIAS | BIAS | centre click | live | Offset the selected difference | ±0.455 V | Centre click for neutral, check offset | Local high impedance follower | — | portbBIAS.panel |
| iIN | IN | input | patch | Supply the waveform | ±3 V peak, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ series | — | portiIN.panel |
| iSENSE | SENSE | input | patch | Replace the internal detector source | ±3 V peak, DC coupled | buffered IN via 1.5 kΩ | 1 MΩ tip, 4.7 kΩ series | — | portiSENSE.panel |
| oTIP | TIP | output | patch | Extracted signal after EDGE | ±3 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoTIP.panel |
| oREST | REST | output | patch | Complement after BODY | ±3 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoREST.panel |
| oSUM | SUM | output | patch | Combine both level returns | ±3 V nominal | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoSUM.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Reference termination | −5 × 10/51 | -0.98039 V | Independent 10 kΩ transimpedance at nominal unity. The 66 pF feedback pole has τ = 0.66 µs |
| Peak select | 10 × (5/51 + 5/1000 − 0.60/1000) | 1.02439 V | Nominal unity onset at +0.60 V drive, 0.60 V model. A 2 V step reaches 1.452 V in 1 ms |
| Overload return | 1.45226 × 100 − 5000/51 − 5 − 0.6 | 41.58678 µA | At −0.6 V drive the first diode returns surplus from servoNull into drive, away from refNull |
| Half split | (0.54/10 − 5/1000 + 0.975/1000) × 51/5 | 0.50975 ratio | Approximate settled drive 0.975 V including the bleed. 2 V in gives 1.019 V TIP and 0.981 V REST |
| Cable phase error | 100 × x / √(1+x²), x = 2π × 5 kHz × (1.5 kΩ ∥ 100 kΩ) × 1 nF | 4.63775 % | Residual with DC correction only. Divide each measured complex spectrum by its own H(f) |
| Reconstruction | 3 × (1 − 100/101.5) | 0.04433 V peak | DC example only. Internal sum is IN. See the frequency-dependent test below |
| Timing separation | 20 × .99 × .09 − (1.001+120) × .0105 | 0.51149 ms | Assume 90 nF effective or more, ±20% pot and 5% FAST cap. Recheck bias |
| Cable divider | 100 / (100 + 1.5) | 0.98522 ratio | 100 kΩ receiver. Capacitive pole at 1 nF is above 106 kHz. DC contour outputs sense the tip |
| Opposed fault | 24²/1485 | 0.38788 W | 1% low 1206 limit. Single 12 V ground short draws ≤8.09 mA in this model |
| Dual rail packages | 7 × 6 + 3 × 1 + 1 × 8 + 0 × 0.05 | 53.0 mA per rail | OPA4197, OPA4191, SSI2164, TMUX6112 package allowances in order. No signal current included |
| Reference upper estimate | 2 × 0.625 + 2 × .063 + 1 × 1.25 + 1.22 | 3.846 mA | Count every pot as a load even on audio, add inverter and 1 mA reserve. Target <10 mA |
| Lamp allowance | 2 × 2.45 | 4.9 mA | 5.3 V / 2.178 kΩ rounded up. Reserve reverse current too |
| Logic feed | No 5 V logic | 0 mA | 7 regulator, 2 switching reserve, collectors, external gate and threshold. Screen below 20 mA |
| Positive rail | 53.0 + 4.9 + 3.846 + 1.2 + 0 + 0 + 10.4 | 73.346 mA | Dual packages, lamps, tracks, reference quiescent, logic, comparator packages and drive reserve |
| Negative rail | 53.0 + 10.4 + 1.25 × 1 + 4.9 | 69.55 mA | Dual packages, sink reserve, signed track and lamps |
| Hot rail margin | 96 − max(positive, negative) | 22.654 mA | 80% of 120 mA hold at 50 °C. Excludes faults, inrush and hot-spot coupling |

### Reconstruction reference

Measure IN at its buffered node. Load TIP, REST and SUM separately with 100 kΩ and 0…1 nF including probe. For each channel use measured Rs, RL and C to compute H(f) = 1/(1 + Rs/RL + j2πf Rs C). Divide each complex spectrum by its own H before addition or comparison. Use simultaneous samples, the same 0…5 kHz passband and inverse transform for every waveform. Subtract IN without aligning away internal delay. Repeat at 0 and 1 nF with 2 V band-limited impulses and 100 Hz, 1 kHz and 5 kHz tones.

## Rejection experiment

Phase lag in the subtraction path can leave a narrow spike at the split.

At measured zero bias, compare TIP + REST and SUM with IN on 2 V impulses limited to 5 kHz, then 100 Hz and 1 kHz sines. Use equal 100 kΩ loads. Also test 2 V detector steps and a sustained 3.5 V command for 10 ms followed by zero. Measure refNull, drive, VC and the two audio paths. For reconstruction divide each measured TIP, REST and SUM spectrum separately by H(f) = 1/(1 + Rs/RL + j2πf Rs C) before summing or comparing with buffered IN. Use measured Rs, 100 kΩ load and 0 then 1 nF including probe, with a common 0…5 kHz passband.

Proposed pass condition. Reject sustained oscillation at full faders. Keep |refNull| below 100 mV throughout and require gain below 1% within 1 ms after command removal. At full trims require the corrected peak residual below 2% of IN peak for both TIP + REST and SUM.

## Package audit

147 proposed fitted instances across 125 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| bias.ic | 1 reference | — | bias.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/portbBIAS unity wiper buffer · 7/6/5 hands/portiIN sense follower, local feedback · 8/9/10 hands/portiSENSE sense follower, local feedback · 14/13/12 send/portoTIP plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/portoREST plus audio, unity feedback before limit · 7/6/5 send/portoSUM plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 EDGE from + EDGE tap and − EDGE unity feedback · 7/6/5 EDGE B from + EDGE and − EDGE E · 8/9/10 BODY from + BODY tap and − BODY unity feedback · 14/13/12 BODY B from + BODY and − BODY E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 immediate from + FASTRC and − immediate unity feedback · 7/6/5 average from + SLOWRC and − average unity feedback · 8/9/10 TIP from + EDGE and − TIP unity feedback · 14/13/12 REST from + BODY and − REST unity feedback | — | handsslow2VCC, handsslow2VEE |
| handsslow3 | 1/2/3 SUM from + mix and − sumHalf | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow3VCC, handsslow3VEE |
| pathamp1 | 1/2/3 rectinv from + GND and − rectinvnull · 7/6/5 rectA from + SENSE and − rectAsense · 8/9/10 rectB from + rectinv and − rectBsense · 14/13/12 rect from + rectbus and − rect unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 attack from + attackhalf and − attacksense · 7/6/5 offset from + offsettap and − offset unity feedback · 8/9/10 minusBias from + GND and − minusBiasnull · 14/13/12 biased from + biasedhalf and − biasedsense | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 edgeA from + biased and − edgeAsense · 7/6/5 edgeB from + GND and − edgeBsense · 8/9/10 edge from + edgebus and − edge unity feedback · 14/13/12 refSense from + GND and − refNull | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 drive from + GND and − servoNull · 7/6/5 extractedinv from + GND and − extractedinvnull · 8/9/10 extracted from + GND and − extractedsum · 14/13/12 remainder from + remainderhalf and − remaindersense | — | pathamp4VCC, pathamp4VEE |
| cell1 | 2/3/4 referenceI, control vc, current into refNull · 7/6/5 extractedvcaI, control vc, current into extractedsum | 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| CC0603KRX7R9BB104 | effective capacitance | Timing order may reverse below minimum capacitance | Check at least 90 nF across 0…3 V and operating temperature |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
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
