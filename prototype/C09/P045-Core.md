# P045-Core · Slope Distortion

Slow UP, keep DOWN fast and add back only a little RASP on a square wave.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p045) · [Grouped population](P045-Core-bom.md) · [Per-instance CSV](P045-Core.csv)

## Playing states

Select bias from the sign of target minus tracking result. Compare target to MOVE ahead of the stability resistor and steer one current-limited OTA. The direct residual stays accessible even when its mix fader is closed.

| Condition | Response |
| --- | --- |
| Timing | Continuous response. A current-limited segment ends with a 220 µs nominal tracking tail. Use plateaux longer than the step time plus five tails. |
| Startup | Start at zero GAIN and allow the steering loop to centre. No stored digital mode. An initial charge can produce a transient. |
| Reset | Power cycle only. The direct residual stays accessible even when its mix fader is closed. |
| Simultaneous | U-CV and D-CV add independently to their tracks. Positive error selects UP, otherwise DOWN. Tiny errors may commute the bias near equality. |
| Clipping | A fast reversal can arrive before tracking completes. Reduce frequency to recover the plateau. Limit the target to ±3 V. |
| Inactive | At rest EDGES tends toward zero. Lowering RASP leaves the attenuated tracking path on MIX. |
| Failure | Loop ringing can make a frequency-dependent slope appear constant on a single trace. |
| Recovery | Remove fault, discharge both reservoirs, reapply both rails and repeat startup with outputs muted. Verify steady state before patching. |
| Impedance | Keep timing, storage and summing nodes on the engine. Raw wipers terminate on the front. Only driven signals cross with their listed returns. |
| Depth with cable | 10 mm shoulder, 12 mm stack, estimated 43.3 mm through plug. Reserve 53…58 mm including bend. Engagement and cable unknown. |

## Signal flow

```text
IN → GAIN → target − MOVE → steer → current → lead resistor → state → ROUND
UP + U-CV, DOWN + D-CV → polarity select → OTA bias
target − ROUND → EDGES → RASP
ROUND + RASP → 0.51 × sum → MIX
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
  rack -->|"5V · logic supply"| hands
  rack -->|"GND · logic supply"| hands
  hands -->|"UP · buffered input or wiper"| path
  hands -->|"DOWN · buffered input or wiper"| path
  hands -->|"RASP · buffered input or wiper"| path
  hands -->|"GAIN · buffered input or wiper"| path
  hands -->|"U-CV · buffered input or wiper"| path
  hands -->|"D-CV · buffered input or wiper"| path
  path -->|"raspFeed · buffered returns"| hands
  path -->|"ROUND · pre-driver"| send
  path -->|"EDGES · pre-driver"| send
  path -->|"MIX · pre-driver"| send
  rack -->|"5V GND · supply"| time
  path -->|"POS · collector logic"| time
  time -->|"notPOS · 5 V switches"| path
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rail faults and supply both boards | Shrouded bus, Schottkys, PTCs, reservoirs, REF5050 and precision inverter, UA78L05 | 25 |
| hands | Read the patch and playing surface | Protected followers, buffered tracks and independent red lamp returns | 40 |
| send | Isolate patch cables | Local feedback before each 1.5 kΩ limit | 7 |
| time | Resolve rising polarity and mode | Schmitt NAND complements and analog selection strobes | 2 |
| path | Extract edges the tracking capacitor cannot follow | GAIN → steering amplifier → LM13700 and 100 nF store → ROUND. Target minus ROUND → EDGES → RASP → MIX | 62 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | UP, DOWN, RASP |
| mate13 | mate13.plug ↔ mate13.socket | GAIN, U-CV, D-CV |
| mate16 | mate16.plug ↔ mate16.socket | raspFeed, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | ROUND, EDGES, MIX |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sUP | UP | unipolar fader | live | Raise positive slope ceiling | about 0.9…1.9 V/ms | Live position, up increases | High impedance wiper follower | Red tracks manual wiper. External modulation excluded | frontsUP.panel |
| sDOWN | DOWN | unipolar fader | live | Raise negative slope magnitude | about 0.9…1.9 V/ms | Live position, up increases | High impedance wiper follower | Red tracks manual wiper. External modulation excluded | frontsDOWN.panel |
| sRASP | RASP | unipolar fader | live | Return more of the lost edge to MIX | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsRASP |
| kGAIN | GAIN | continuous | secondary | Raise tracking target from zero to the input | 0…1 travel | Live position, clockwise increases | High impedance wiper follower | — | partkGAIN |
| iIN | IN | input | patch | Source before GAIN | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiIN.panel |
| iU-CV | U-CV | input | patch | Add to UP | ±2 V | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiU-CV.panel |
| iD-CV | D-CV | input | patch | Add to DOWN | ±2 V | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiD-CV.panel |
| oROUND | ROUND | output | patch | Tracking result | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoROUND.panel |
| oEDGES | EDGES | output | patch | Target less ROUND before any gating | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoEDGES.panel |
| oMIX | MIX | output | patch | Sum ROUND and the RASP return at half level | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoMIX.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Iabc maximum panel | (−5 + 5 + 10) / 52 kΩ | 192.308 µA | Assume Iabc input at −10 V, ignore switch drop |
| Positive ceiling | 192.308 µA × tanh(110/52) / 100 nF | 1.868 V/ms | 11.1 V steer, 26 mV thermal voltage |
| Tracking tail | I × 2.2 kΩ | 0.411 V | MOVE reaches target before the storage capacitor |
| Five volt step | 5 / 1.868 | 2.677 ms | Linear extrapolation before exponential tail |
| Positive reference | 3 × .625 + 1 × .063 + 0 × 1.25 + 1.1 | 3.038 mA | Pessimistic full track loads including signal pots, inverter and 1 mA local allocation |
| Integral lamps | 3 × 2.31 + 0.46 | 7.39 mA | 5.01 V on 2.178 kΩ, allow 6 V on RASP |
| 5 V feed | 9 + 1 × .53 + gate allowance | 9.53 mA | 7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate |
| Positive rail | 43.05 + 7.39 + 3.038 + 1.2 + 9.53 + 1 + 6 | 71.208 mA | Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages and drive reserve |
| Negative rail | 43.05 + 8 | 51.05 mA | Dual supply packages and sink reserve |
| Hot rail margin | 96 − max(positive, negative) | 24.792 mA | Continuous screen only. Recheck hot PTC resistance and combined faults |

## Rejection experiment

Loop ringing can make a frequency-dependent slope appear constant on a single trace.

Use 5 V steps at 20 and 80 Hz, GAIN full. Measure the first 60% of each edge and the last millisecond of each plateau.

Proposed pass condition. Slopes at each setting agree within 10% across rates. EDGES falls below 50 mV on a long plateau.

## Package audit

136 proposed fitted instances across 102 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| regulator.ic | 1 logic | — | regulator.ic.input, regulator.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsUP plus wiper, minus E, drive B · 7/6/5 hands/frontsDOWN plus wiper, minus E, drive B · 8/9/10 hands/frontiIN sense follower, local feedback · 14/13/12 hands/frontiU-CV sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiD-CV sense follower, local feedback · 7/6/5 send/frontoROUND plus audio, unity feedback before limit · 8/9/10 send/frontoEDGES plus audio, unity feedback before limit · 14/13/12 send/frontoMIX plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 UP from + UP wiper independent of lamp and − UP unity feedback · 7/6/5 DOWN from + DOWN wiper independent of lamp and − DOWN unity feedback · 8/9/10 RASP from + RASP wiper and − RASP unity feedback · 14/13/12 RASP B from + RASP and − RASP E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 GAIN from + GAIN wiper and − GAIN unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| pathamp1 | 1/2/3 EDGES from + EDGEShalf and − EDGESsense · 7/6/5 positive from + positivetap and − positive unity feedback · 8/9/10 mid from + midtap and − mid unity feedback · 14/13/12 UPneg from + GND and − UPneg virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 UPbias from + UPbiashalf and − UPbiassense · 7/6/5 DOWNneg from + GND and − DOWNneg virtual ground · 8/9/10 DOWNbias from + DOWNbiashalf and − DOWNbiassense · 14/13/12 steer from + GAIN and − MOVE | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 ROUND from + state and − ROUND unity feedback · 7/6/5 raspFeed from + EDGES and − raspFeed unity feedback · 8/9/10 negMix from + GND and − negMix virtual ground · 14/13/12 MIX from + GND and − MIX virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathcmp1 | 1/2/3 POS open collector, + positive and − mid | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| timenand1 | 1/2/3 notPOS = NAND(POS, POS) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand15V |
| pathmux1 | 3/1/2 upSafe through switch high on POS to bias · 14/16/15 downSafe through switch high on notPOS to bias | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| pathota1 | 1/2/3/4/5/7/8 Iabc, diode and buffers open, plus and minus sense, current to MOVE | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| CGA5L2C0G1H104J160AA | warm insulation | Unqualified one-second hold | Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 6 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
