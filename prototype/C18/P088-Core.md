# P088-Core · Tide Compressor

Send a bass line to IN and a burst of accents to KEY. Turn MEMORY up and compare how long the last strike holds down OUT.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p088) · [Grouped population](P088-Core-bom.md) · [Per-instance CSV](P088-Core.csv)

## Playing states

Choose the larger of fast excess and a weighted long memory. Scale that winner once for both reduction and the meter. The slow store builds across the phrase without feeding itself once the key falls.

| Condition | Response |
| --- | --- |
| Timing | Separate charging resistors set buildup. Release constants 10…110 and 300…600 ms nominal, no tempo clock. |
| Startup | Allow 4 s of silence with both rails valid before setting MAKE. Discharge depends on both timing tracks. |
| Reset | Both memories discharge through their timing controls. Full reset requires both rails off and capacitors discharged. |
| Simultaneous | A KEY plug takes over detection. Equal contours share the transition. SQUASH at zero wins over either stored level. |
| Clipping | A full-scale 3 V program can reach 6 V after makeup. Reduce MAKE after overload, then let both stores decay. |
| Inactive | MEMORY down suppresses the slow contribution while keeping it updated. LOSS measures the command before makeup. |
| Failure | Standby diode currents or offsets might extend the tail indefinitely. |
| Recovery | Remove fault and mute the downstream patch. Verify both rails, then repeat startup and the rejection test before use. |
| Impedance | Raw track ends and knob timing capacitors stay on the front. Summing, gain and sample nodes stay on their own board. Only buffered signals, logic and rails cross. |
| Depth with cable | 10 mm shoulder + two 1.6 mm boards + 12 mm spacer + assumed 18 mm plug = 43.2 mm behind plate. Allow 10…15 mm extra bend pending cable measurement. |

| Prior condition | Event | Proposed response |
| --- | --- | --- |
| Below threshold | Both stores exceed excess | Release independently, larger weighted voltage sets loss |
| First peak | Excess exceeds both stores | Charge both, FAST usually dominates |
| Repeated peaks | Weighted SLOW overtakes FAST | Long release controls until FAST wins again |

## Signal flow

```text
KEY (normal IN) → absolute value − THRESH → positive excess
excess → FAST and SLOW
max(FAST, MEMORY × SLOW) → SQUASH → LOSS → gain CV
IN → gain cell → MAKE → OUT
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
  hands -->|"OUT · buffered signal"| send
  hands -->|"LOSS · buffered signal"| send
  hands -->|"IN · audio and reference"| path
  hands -->|"KEY · audio and reference"| path
  hands -->|"THRESH · audio and reference"| path
  hands -->|"SQUASH · audio and reference"| path
  path -->|"excess · excess and compressed signal"| hands
  path -->|"reduced · excess and compressed signal"| hands
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and condition rack power | Keyed entry, series Schottkys, PTCs, reservoirs, REF5050 and inverter | 20 |
| hands | Read the playing controls and tips | Switched inputs, clamps, RC networks and wiper followers | 82 |
| send | Drive each cable independently | 1.5 kΩ isolation with remote DC feedback on contour outputs | 6 |
| path | Transfer repeated accents into a longer memory | Steered RC stores, maximum follower, one exponential gain cell and buffered makeup | 48 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate10 | mate10.plug ↔ mate10.socket | IN, KEY, THRESH |
| mate13 | mate13.plug ↔ mate13.socket | SQUASH, NC, NC |
| mate14 | mate14.plug ↔ mate14.socket | excess, reduced, NC |

## Surface and normals

Source IDs retain their kind and label. Only centre clicks are signed. Switch legends follow contact 1 then contact 3.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | input | patch | Supply the waveform | ±3 V peak, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ series | — | portiIN.panel |
| iKEY | KEY | input | patch | Replace the internal detector source | ±3 V peak, DC coupled | buffered IN via 1.5 kΩ | 1 MΩ tip, 4.7 kΩ series | — | portiKEY.panel |
| oOUT | OUT | output | patch | Makeup after reduction | ±6 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoOUT.panel |
| oLOSS | LOSS | output | patch | Positive weighted reduction command | 0…3 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ in split feedback | — | portoLOSS.panel |
| sSQUASH | SQUASH | unipolar fader | live | Increase attenuation per volt of excess | 0…5.46 dB/V | Live, up increases | Local high impedance follower | Red meters positive wiper voltage, reverse excursions bypass the lamp | partsSQUASH |
| sMEMORY | MEMORY | unipolar fader | live | Increase the slow contribution | 0…1 | Live, up increases | Local high impedance follower | Red meters positive wiper voltage, reverse excursions bypass the lamp | partsMEMORY |
| kTHRESH | THRESH | continuous | live | Raise the compression start | 0…5 V | Live, clockwise increases | Local high impedance follower | — | portkTHRESH.panel |
| kFAST | FAST | continuous | live | Lengthen early release | 10…110 ms | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkFAST |
| kSLOW | SLOW | continuous | live | Lengthen stored release | 300…600 ms | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkSLOW |
| kMAKE | MAKE | continuous | secondary | Raise final audio gain | 0…2 | Live, clockwise increases | Local high impedance follower | — | partkMAKE |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| FAST single | 2R/(R+Rc) × (1−exp(−10/τup)) | 1.96714 V | 2 V excess for 10 ms, both time knobs midway. τup = 0.984 ms |
| FAST burst | single × (1−q^12)/(1−q) | 1.96718 V | 12 hits with 40 ms gaps. q = exp(−10/τup−40/τdown), τdown = 60 ms |
| SLOW single | 2R/(R+Rc) × (1−exp(−10/τup)) | 0.12516 V | 2 V excess for 10 ms, both time knobs midway. τup = 114.179 ms |
| SLOW burst | single × (1−q^12)/(1−q) | 0.68057 V | 12 hits with 40 ms gaps. q = exp(−10/τup−40/τdown), τdown = 450 ms |
| Tail separation | 0.68057 exp(−250/450) − 0.12516 exp(−250/450) | 0.31867 V | MEMORY and SQUASH full. FAST falls to 30.5 mV so SLOW wins both at 250 ms |
| Gain loss | 2 × 22 / 122 / 0.033 | 10.92896 dB nominal | 2 V LOSS, unity MAKE. 2 V audio becomes 0.56 V before cable |
| Cable divider | 100 / (100 + 1.5) | 0.98522 ratio | 100 kΩ receiver. Capacitive pole at 1 nF is above 106 kHz. DC contour outputs sense the tip |
| Opposed fault | 24²/1485 | 0.38788 W | 1% low 1206 limit. Single 12 V ground short draws ≤8.09 mA in this model |
| Dual rail packages | 6 × 6 + 5 × 1 + 1 × 8 + 0 × 0.05 | 49.0 mA per rail | OPA4197, OPA4191, SSI2164, TMUX6112 package allowances in order. No signal current included |
| Reference upper estimate | 2 × 0.625 + 4 × .063 + 0 × 1.25 + 1.1 | 2.602 mA | Count every pot as a load even on audio, add inverter and 1 mA reserve. Target <10 mA |
| Lamp allowance | 2 × 2.45 | 4.9 mA | 5.3 V / 2.178 kΩ rounded up. Reserve reverse current too |
| Logic feed | No 5 V logic | 0 mA | 7 regulator, 2 switching reserve, collectors, external gate and threshold. Screen below 20 mA |
| Positive rail | 49.0 + 4.9 + 2.602 + 1.2 + 0 + 0 + 11 | 68.702 mA | Dual packages, lamps, tracks, reference quiescent, logic, comparator packages and drive reserve |
| Negative rail | 49.0 + 11 + 1.25 × 0 + 4.9 | 64.9 mA | Dual packages, sink reserve, signed track and lamps |
| Hot rail margin | 96 − max(positive, negative) | 27.298 mA | 80% of 120 mA hold at 50 °C. Excludes faults, inrush and hot-spot coupling |

## Rejection experiment

Standby diode currents or offsets might extend the tail indefinitely.

Set THRESH to 0.5 V, both times halfway and both faders full. Compare one 10 ms, 2.5 V key pulse to twelve at 50 ms intervals.

Proposed pass condition. At 250 ms after the last pulse require at least twice the single-pulse LOSS. By 4 s both must return within 0.03 V of zero and gain within 2% of idle.

## Package audit

156 proposed fitted instances across 136 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| bias.ic | 1 reference | — | bias.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/portiIN sense follower, local feedback · 7/6/5 hands/portiKEY sense follower, local feedback · 8/9/10 send/portoOUT plus audio, unity feedback before limit · 14/13/12 send/portoLOSS plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/portkTHRESH unity wiper buffer | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 SQUASH from + SQUASH tap and − SQUASH unity feedback · 7/6/5 SQUASH B from + SQUASH and − SQUASH E · 8/9/10 MEMORY from + MEMORY tap and − MEMORY unity feedback · 14/13/12 MEMORY B from + MEMORY and − MEMORY E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 MAKE from + MAKE tap and − MAKE unity feedback · 7/6/5 FAST from + FASTcap and − FAST unity feedback · 8/9/10 FASTpeakA from + excess and − FASTpeakAsense · 14/13/12 FASTpeakB from + FAST and − FASTpeakBsense | — | handsslow2VCC, handsslow2VEE |
| handsslow3 | 1/2/3 FASTpeak from + FASTpeakbus and − FASTpeak unity feedback · 7/6/5 SLOW from + SLOWcap and − SLOW unity feedback · 8/9/10 SLOWpeakA from + excess and − SLOWpeakAsense · 14/13/12 SLOWpeakB from + SLOW and − SLOWpeakBsense | — | handsslow3VCC, handsslow3VEE |
| handsslow4 | 1/2/3 SLOWpeak from + SLOWpeakbus and − SLOWpeak unity feedback · 7/6/5 winnerA from + FAST and − winnerAsense · 8/9/10 winnerB from + MEMORY and − winnerBsense · 14/13/12 winner from + winnerbus and − winner unity feedback | — | handsslow4VCC, handsslow4VEE |
| handsslow5 | 1/2/3 LOSS from + SQUASH and − LOSS unity feedback · 7/6/5 OUT from + MAKE and − makehalf | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow5VCC, handsslow5VEE |
| pathamp1 | 1/2/3 peakinv from + GND and − peakinvnull · 7/6/5 peakA from + KEY and − peakAsense · 8/9/10 peakB from + peakinv and − peakBsense · 14/13/12 peak from + peakbus and − peak unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 over from + overhalf and − oversense · 7/6/5 excessA from + over and − excessAsense · 8/9/10 excessB from + GND and − excessBsense · 14/13/12 excess from + excessbus and − excess unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 command from + commandtap and − command unity feedback · 7/6/5 reducedinv from + GND and − reducedinvnull · 8/9/10 reduced from + GND and − reducedsum | 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
| cell1 | 2/3/4 reducedvcaI, control command, current into reducedsum | 7/6/5 Ground I, VC and O · 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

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
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 4 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
