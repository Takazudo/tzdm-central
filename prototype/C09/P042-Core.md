# P042-Core · Sideband Pair

Monitor UP and DOWN separately. Turn RATE toward a 100 Hz offset and bring BLEND to centre.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p042) · [Grouped population](P042-Core-bom.md) · [Per-instance CSV](P042-Core.csv)

## Playing states

Delay the audio branches unequally. Multiply the leading branch by cosine and the lagging branch by sine. Subtract for UP and add for DOWN. Both internal phases stay live. Centring the two outputs leaves just the in-phase ring product.

| Condition | Response |
| --- | --- |
| Timing | Continuous analog multiplication. Allow 1 s for carrier buildup. Check 350…2500 Hz input before extrapolating to a wider spectrum. |
| Startup | Both 100 nF oscillator states start near ground. Noise and offsets start regeneration. Reject startup into a static or clipped state. |
| Reset | Power cycle only. Both internal phases stay live. Centring the two outputs leaves just the in-phase ring product. |
| Simultaneous | RANGE and RATE add continuously with the scaled R-CV. Moving BLEND does not change the two dedicated outputs. |
| Clipping | An excessive carrier drives the products beyond the cancellation budget. Reduce both sources and check residual sidebands again. |
| Inactive | With IN silent, only offsets and carrier breakthrough should remain. A centre blend cancels the quadrature term. |
| Failure | Quadrature and oscillator amplitude errors leak the rejected image. |
| Recovery | Remove fault, discharge both reservoirs, reapply both rails and repeat startup with outputs muted. Verify steady state before patching. |
| Impedance | Keep timing, storage and summing nodes on the engine. Raw wipers terminate on the front. Only driven signals cross with their listed returns. |
| Depth with cable | 10 mm shoulder, 12 mm stack, estimated 43.3 mm through plug. Reserve 53…58 mm including bend. Engagement and cable unknown. |

## Signal flow

```text
RATE + RANGE + DEPTH(R-CV) → common OTA bias → cosine, sine
cosine, sine → product carriers
IN → C1 → C2 × first carrier → real
same source → S1 → S2 × second carrier → imag
real − imag → UP     real + imag → DOWN
DOWN ↔ BLEND ↔ UP → wiper → BOTH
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
  send -->|"UP and DOWN pre-limit · audio"| hands
  hands -->|"BLEND · buffered audio"| send
  hands -->|"DEPTH · buffered input or wiper"| path
  hands -->|"RATE · buffered input or wiper"| path
  hands -->|"RANGE · buffered input or wiper"| path
  hands -->|"IN · buffered input or wiper"| path
  path -->|"UP · pre-driver"| send
  path -->|"DOWN · pre-driver"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rail faults and supply both boards | Shrouded bus, Schottkys, PTCs, reservoirs, REF5050 and precision inverter | 20 |
| hands | Read the patch and playing surface | Protected followers, buffered tracks and independent red lamp returns | 26 |
| send | Isolate patch cables | Local feedback before each 1.5 kΩ limit | 10 |
| path | Resolve upward and downward shifts | Four first-order all-pass cells → two AD633 products with OTA quadrature → sum and difference → two-ended BLEND | 78 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate10 | mate10.plug ↔ mate10.socket | DEPTH, RATE, RANGE |
| mate13 | mate13.plug ↔ mate13.socket | IN, NC, NC |
| mate14 | mate14.plug ↔ mate14.socket | UP, DOWN, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sBLEND | BLEND | unipolar fader | live | Crossfade DOWN to UP. Centre retains their common product | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsBLEND |
| sDEPTH | DEPTH | unipolar fader | live | Scale external rate modulation | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsDEPTH |
| kRATE | RATE | continuous | live | Move both carrier biases together | about +20 Hz | Live position, clockwise increases | High impedance wiper follower | — | frontkRATE.panel |
| kRANGE | RANGE | continuous | secondary | Lift the continuous coarse bias | about +40 Hz | Live position, clockwise increases | High impedance wiper follower | — | frontkRANGE.panel |
| iIN | IN | input | patch | Supply the spectrum to shift | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiIN.panel |
| iR-CV | R-CV | input | patch | Bend the common carrier rate through DEPTH | ±2 V, fine modulation | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiR-CV.panel |
| oUP | UP | output | patch | Difference of quadrature products | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoUP.panel |
| oDOWN | DOWN | output | patch | Sum of quadrature products | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoDOWN.panel |
| oBOTH | BOTH | output | patch | Listen to the BLEND wiper | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoBOTH.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Quadrature separation | Σ ±2 atan(2π f RC) | 85.83252 degrees | 1 kHz, two all-pass sections per branch |
| Carrier setpoint | 2π × 100 × 100 nF × 101 / 19.2 | 330.522 µA | Small-signal gm/Iabc = 19.2 per volt at room temperature |
| Upper partial | 1000 + 100 | 1100 Hz | Matched 3 V peak carriers, correct handedness |
| Lower partial | 1000 − 100 | 900 Hz | DOWN, same test |
| Single shifted peak | 3 × 3 / 10 | 0.9 V | Ideal cancellation, open loop |
| Positive reference | 2 × .625 + 2 × .063 + 0 × 1.25 + 1.1 | 2.476 mA | Pessimistic full track loads including signal pots, inverter and 1 mA local allocation |
| Integral lamps | 2 × 2.31 | 4.62 mA | 5.01 V on 2.178 kΩ, allow 6 V on RASP |
| 5 V feed | No regulator | 0 mA | 7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate |
| Positive rail | 60 + 4.62 + 2.476 + 1.2 + 0 + 0 + 6 | 74.296 mA | Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages and drive reserve |
| Negative rail | 60 + 8 | 68.0 mA | Dual supply packages and sink reserve |
| Hot rail margin | 96 − max(positive, negative) | 21.704 mA | Continuous screen only. Recheck hot PTC resistance and combined faults |

## Rejection experiment

Quadrature and oscillator amplitude errors leak the rejected image.

Set 1 kHz IN, 100 Hz measured carrier and DEPTH down. Sweep IN from 350 to 2500 Hz and record both images.

Proposed pass condition. UP peaks at 1100 Hz, DOWN at 900 Hz within 3 Hz. Reject under 15 dB opposite-image suppression at 1 kHz or under 10 dB over the sweep.

## Package audit

134 proposed fitted instances across 111 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontkRATE unity wiper buffer · 7/6/5 hands/frontkRANGE unity wiper buffer · 8/9/10 hands/frontiIN sense follower, local feedback · 14/13/12 hands/frontiR-CV sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoUP plus audio, unity feedback before limit · 7/6/5 send/frontoDOWN plus audio, unity feedback before limit · 8/9/10 send/frontoBOTH plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 BLEND from + BLEND wiper and − BLEND unity feedback · 7/6/5 BLEND B from + BLEND and − BLEND E · 8/9/10 DEPTH from + DEPTH wiper and − DEPTH unity feedback · 14/13/12 DEPTH B from + DEPTH and − DEPTH E | — | handsslow1VCC, handsslow1VEE |
| pathamp1 | 1/2/3 negTune from + GND and − negTune virtual ground · 7/6/5 tune from + tunehalf and − tunesense · 8/9/10 cosstate from + coscap and − cosstate unity feedback · 14/13/12 cos from + cosstate and − cosfb | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 sinstate from + sincap and − sinstate unity feedback · 7/6/5 sin from + sinstate and − sinfb · 8/9/10 S1 from + S1cap and − S1fb · 14/13/12 S2 from + S2cap and − S2fb | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 C1 from + C1cap and − C1fb · 7/6/5 C2 from + C2cap and − C2fb · 8/9/10 UP from + UPhalf and − UPsense · 14/13/12 negDown from + GND and − negDown virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 DOWN from + GND and − DOWN virtual ground | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathota1 | 1/2/3/4/5/7/8 cosIabc, diode and buffers open. − input cossmall, opposite input coszero, current into coscap · 16/15/14/13/12/10/9 sinIabc, diode and buffers open. + input sinsmall, opposite input sinzero, current into sincap | — | pathota1VCC, pathota1VEE |
| product1 | 7/8/1/2/4/5 real = (C2 − GND) × (cos − GND) / 10 V + GND | — | product1VCC, product1VEE |
| product2 | 7/8/1/2/4/5 imag = (S2 − GND) × (sin − GND) / 10 V + GND | — | product2VCC, product2VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| AD633ARZ | rail transfer | Carrier residual and DC terms uncertain at ±11.3 V | Check all quadrants, feedthrough and swing on protected rails |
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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
