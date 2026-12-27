# P041-Core · Wave Splice

Patch a sustained tone to A and a quieter second voice to B. Move WIDTH with SOFT low, then round the join.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p041) · [Grouped population](P041-Core-bom.md) · [Per-instance CSV](P041-Core.csv)

## Playing states

Lift the crossing detector above ground. Store the old ramp, compare the next ramp to its scaled copy and slew a complementary gain command. A supplies timing and the surviving dry interval. A new rising crossing replaces the old timing estimate.

| Condition | Response |
| --- | --- |
| Timing | Allow two complete arrivals after reset. READ ≈26 µs, ZERO ≈70 µs. Use 80…250 Hz with single clean crossings. Ignore transitions in the strobes. |
| Startup | STOP discharges ramp and memory. Allow the 100 ms nominal POR and discard the first interval. Before VALID the insert is shut. |
| Reset | Power cycle only. A supplies timing and the surviving dry interval. A new rising crossing replaces the old timing estimate. |
| Simultaneous | Source motion continues through both strobes. WIDTH plus W-CV is live, so fast modulation can split a window. SHIFT moves the trigger independently. |
| Clipping | Overwidth reaches the next crossing. A lost clock leaves a rising ramp that eventually rails. Return to a valid period for three cycles. |
| Inactive | Zero width inhibits the window apart from comparator and product errors. Without arrivals expect A after the stored window expires. |
| Failure | Several zero crossings in one period fracture the edit. |
| Recovery | Remove fault, discharge both reservoirs, reapply both rails and repeat startup with outputs muted. Verify steady state before patching. |
| Impedance | Keep timing, storage and summing nodes on the engine. Raw wipers terminate on the front. Only driven signals cross with their listed returns. |
| Depth with cable | 10 mm shoulder, 12 mm stack, estimated 43.3 mm through plug. Reserve 53…58 mm including bend. Engagement and cable unknown. |

## Signal flow

```text
A + SHIFT → crossing → READ → EDGE
READ → store ramp → ZERO → restart ramp
period × (WIDTH + W-CV) → threshold vs half ramp → WINDOW
WINDOW − wet → product with reversed SOFT → integrator → wet
A × (1 − wet) + LEVEL(B) × wet → JOIN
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
  hands -->|"WIDTH · buffered input or wiper"| path
  hands -->|"SOFT · buffered input or wiper"| path
  hands -->|"LEVEL · buffered input or wiper"| path
  hands -->|"SHIFT · buffered input or wiper"| path
  hands -->|"A · buffered input or wiper"| path
  hands -->|"W-CV · buffered input or wiper"| path
  path -->|"JOIN · pre-driver"| send
  path -->|"EDGE · pre-driver"| send
  rack -->|"5V GND · supply"| time
  path -->|"RISE INSIDE WIDE · 5 V collector"| time
  time -->|"READ ZERO VALID STOP WINDOW EDGE · 5 V switches"| path
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rail faults and supply both boards | Shrouded bus, Schottkys, PTCs, reservoirs, REF5050 and precision inverter, UA78L05 | 25 |
| hands | Read the patch and playing surface | Protected followers, buffered tracks and independent red lamp returns | 34 |
| send | Isolate patch cables | Local feedback before each 1.5 kΩ limit | 5 |
| time | Capture before clearing | Schmitt power reset, non-retriggerable monostables and validity register | 22 |
| path | Choose which source occupies each part of a cycle | LM393B → READ → TMUX sample → ZERO → ramp comparator → AD633 error integrator → paired 2164 servos → JOIN | 103 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | WIDTH, SOFT, LEVEL |
| mate13 | mate13.plug ↔ mate13.socket | SHIFT, A, W-CV |
| mate16 | mate16.plug ↔ mate16.socket | JOIN, EDGE, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sWIDTH | WIDTH | unipolar fader | live | Increase B time from none to a full stored period | 0…1 travel | Live position, up increases | High impedance wiper follower | Red tracks manual wiper. External modulation excluded | frontsWIDTH.panel |
| sSOFT | SOFT | unipolar fader | live | Lengthen both seam transitions | 44…1000 µs nominal | Live position, up increases | High impedance wiper follower | Red tracks manual wiper. External modulation excluded | frontsSOFT.panel |
| kLEVEL | LEVEL | continuous | secondary | Raise insert gain from silence to unity | 0…1 travel | Live position, clockwise increases | High impedance wiper follower | — | partkLEVEL |
| bSHIFT | SHIFT | centre click | secondary | Move the rising threshold through zero | ±108 mV nominal | Centre click targets zero, verify click error | High impedance wiper follower | — | frontbSHIFT.panel |
| iA | A | input | patch | Listen between windows. Also time the edits unless TRIG replaces that duty | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiA.panel |
| iB | B | input | patch | Supply the insert before LEVEL | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiB.panel |
| iW-CV | W-CV | input | patch | Add to WIDTH before the period product | ±5 V, 1 V adds 20 points | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiW-CV.panel |
| oJOIN | JOIN | output | patch | Emit the splice | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoJOIN.panel |
| oEDGE | EDGE | output | patch | Pulse at the accepted arrival, even at zero width | 0/5 V logic | Low at rest | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoEDGE.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Arrival period | 5 V × 10 ms / (1 MΩ × 10 nF) | 5 V | Ideal full cycle before timing overhead |
| Quarter insert | 0.25 × (10 − 0.096) + 0.070 | 2.546 ms | After settling, nominal READ 26 µs and ZERO 70 µs |
| Double pitch | 0.25 × (5 − 0.096) + 0.070 | 1.296 ms | One earlier cycle after each pitch step |
| Sample acquisition | 6.91 × 1.85 kΩ × 1.05 nF | 13.424 µs | 0.1% settling, assumed 350 Ω switch, below nominal READ |
| Slow seam | 10 × 2.2 kΩ × 10 nF / (5/23) | 1012 µs | Nominal 1/e error time, ignores product offset |
| Positive reference | 2 × .625 + 1 × .063 + 1 × 1.25 + 1.1 | 3.663 mA | Pessimistic full track loads including signal pots, inverter and 1 mA local allocation |
| Integral lamps | 2 × 2.31 | 4.62 mA | 5.01 V on 2.178 kΩ, allow 6 V on RASP |
| 5 V feed | 9 + 3 × .53 + gate allowance | 10.59 mA | 7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate |
| Positive rail | 48.05 + 4.62 + 3.663 + 1.2 + 10.59 + 2 + 6 | 76.123 mA | Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages and drive reserve |
| Negative rail | 48.05 + 8 | 56.05 mA | Dual supply packages and sink reserve |
| Hot rail margin | 96 − max(positive, negative) | 19.877 mA | Continuous screen only. Recheck hot PTC resistance and combined faults |

## Rejection experiment

Several zero crossings in one period fracture the edit.

Drive A with a 3 V peak 100 Hz sine, B with 1 V DC, LEVEL full, SHIFT centred and WIDTH at one quarter. Double frequency and wait three periods.

Proposed pass condition. One EDGE per period. Window high for 2.5 ±0.35 ms then 1.25 ±0.25 ms at minimum SOFT.

## Package audit

189 proposed fitted instances across 159 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| regulator.ic | 1 logic | — | regulator.ic.input, regulator.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsWIDTH plus wiper, minus E, drive B · 7/6/5 hands/frontsSOFT plus wiper, minus E, drive B · 8/9/10 hands/frontbSHIFT unity wiper buffer · 14/13/12 hands/frontiA sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiB sense follower, local feedback · 7/6/5 hands/frontiW-CV sense follower, local feedback · 8/9/10 send/frontoJOIN plus audio, unity feedback before limit · 14/13/12 send/frontoEDGE plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 WIDTH from + WIDTH wiper independent of lamp and − WIDTH unity feedback · 7/6/5 SOFT from + SOFT wiper independent of lamp and − SOFT unity feedback · 8/9/10 LEVEL from + LEVEL wiper and − LEVEL unity feedback | 14/13/12 Ground plus, minus follows isolated output | handsslow1VCC, handsslow1VEE |
| pathslow1 | 1/2/3 shifted from + shiftedtap and − shifted unity feedback · 7/6/5 ramp from + GND and − rampNull · 8/9/10 period from + memory and − period unity feedback · 14/13/12 negW from + GND and − negW virtual ground | — | pathslow1VCC, pathslow1VEE |
| pathslow2 | 1/2/3 halfRamp from + halfRamptap and − halfRamp unity feedback · 7/6/5 wCheck from + wChecktap and − wCheck unity feedback · 8/9/10 wZero from + wZerotap and − wZero unity feedback · 14/13/12 speed from + speedhalf and − speedsense | — | pathslow2VCC, pathslow2VEE |
| pathslow3 | 1/2/3 rate from + softBias and − rate unity feedback · 7/6/5 negativeWet from + GND and − smooth · 8/9/10 wet from + GND and − wet virtual ground · 14/13/12 dry from + dryhalf and − drysense | — | pathslow3VCC, pathslow3VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notlateRC = NAND(lateRC, lateRC) | — | timenand15V |
| timenand2 | 1/2/3 late = NAND(notlateRC, notlateRC) · 4/5/6 notlate = NAND(late, late) · 9/10/8 N7 = NAND(RISE, notlate) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(notN7, notZERO) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 N11 = NAND(notZERO, RUN) · 12/13/11 EDGE = NAND(notREAD, notREAD) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(VALID, WIDE) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 notINSIDE = NAND(INSIDE, INSIDE) · 12/13/11 N16 = NAND(notZERO, notINSIDE) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(notN13, N16) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 WINDOW = NAND(N17, 5V) | 12/13/11 Both inputs grounded, Y open | timenand55V |
| pathamp1 | 1/2/3 keepdrive from + GND and − keepnull · 7/6/5 adddrive from + GND and − addnull · 8/9/10 negJoin from + GND and − negJoinsum · 14/13/12 JOIN from + GND and − JOIN virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathcmp1 | 1/2/3 RISE open collector, + detect and − zero · 7/6/5 INSIDE open collector, + thresholdlift and − halfRamplift | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 WIDE open collector, + wZero and − wCheck | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| timetime1 | 13/1/2/3/14/15 READ on notN9 rise at B, A low, /CLR RUN, inverse notREAD · 5/9/10/11/6/7 ZERO on notREAD rise at B, A low, /CLR RUN, inverse notZERO | — | timetime15V |
| timeff1 | 1/2/3/4/5/6 ARMED samples 5V on READ rise. /CLR RUN, /PRE high, complement notARMED · 13/12/11/10/9/8 VALID samples ARMED on READ rise. /CLR RUN, /PRE high, complement notVALID | — | timeff15V |
| pathmux1 | 3/1/2 dump through switch high on N11 to rampNull · 14/16/15 sample through switch high on READ to memory · 11/9/10 clearIn through switch high on STOP to memory | 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| cell1 | 2/3/4 keepsenseI, control keepvc, current into keepnull · 7/6/5 keepvoiceI, control keepvc, current into negJoinsum · 10/11/12 addsenseI, control addvc, current into addnull · 15/14/13 addvoiceI, control addvc, current into negJoinsum | — | cell1VCC, cell1VEE |
| product1 | 7/8/1/2/4/5 threshold = (GND − negW) × (period − GND) / 10 V + GND | — | product1VCC, product1VEE |
| product2 | 7/8/1/2/4/5 slew = (WINDOW − wet) × (rate − GND) / 10 V + GND | — | product2VCC, product2VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| AD633ARZ | rail transfer | Carrier residual and DC terms uncertain at ±11.3 V | Check all quadrants, feedthrough and swing on protected rails |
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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
