# P168-Core · Rung Gates

Envelope into IN, six gates to six voices. TOP and BOTTOM frame the part of the envelope that counts.

A bar: every rung below the voltage is lit. With BOTTOM above TOP it fills from G6 down.

**On paper only. Physical work is on hold, hardware tests are NOT RUN.** [How this study works](engineering.md#p168) · [Compared with real modules](research.md) · [Grouped parts](P168-Core-bom.md) · [Every part](P168-Core.csv)

## Controls

| ID | What it does | Range | Without a cable, or at rest | Load | Priority | Lamp or positions | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sTOP | Voltage at which G6 lights | 0…5 V | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| sBOTTOM | Voltage at which G1 lights | 0…5 V | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| kHYST | How far a gate must fall below its line before it goes out | 16…229 mV | Stays where it is put | Own follower | secondary | — | PTV09A-4025F-B104 |
| iIN | Voltage that climbs the ladder | 0…5 V, survives ±12 V | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| oG1 | Rung 1, at BOTTOM | 0/5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oG2 | Rung 2 | 0/5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oG3 | Rung 3 | 0/5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oG4 | Rung 4 | 0/5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oG5 | Rung 5 | 0/5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oG6 | Rung 6, at TOP | 0/5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |

## Signal path

```mermaid
flowchart LR
  rack["rack<br/>engine board, power"]
  hands["hands<br/>front board, mixed"]
  send["send<br/>front board, analog"]
  path["path<br/>engine board, mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF 5V · supply"| path
  hands -->|"TOP · setting or voltage"| path
  hands -->|"BOTTOM · setting or voltage"| path
  hands -->|"HYST · setting or voltage"| path
  hands -->|"IN · setting or voltage"| path
  path -->|"ON1 · 0/5 V gate"| send
  path -->|"ON2 · 0/5 V gate"| send
  path -->|"ON3 · 0/5 V gate"| send
  path -->|"ON4 · 0/5 V gate"| send
  path -->|"ON5 · 0/5 V gate"| send
  path -->|"ON6 · 0/5 V gate"| send
```

| Block | Job | How | Parts in order | Fitted |
| --- | --- | --- | --- | --- |
| rack | Protect the bus and make the references | Both rails rise through a Schottky and a PTC. The 5 V reference feeds every track and every decision level | Shrouded bus header, REF5050 with inverter, 5 V regulator | 24 |
| hands | Read what the player touches and patches | Each wiper has its own follower beside it. Tips are clamped before anything else sees them | Lit faders, dials, levers and switched jacks | 18 |
| send | Drive the cables | Every output has its own driver behind 1.5 kΩ | Pitch and level outputs sense the tip, gate outputs do not | 20 |
| path | Compare one voltage with six evenly spaced lines | Each lane has two comparators. The first adds hysteresis, the second turns the result into 5 V logic. | BOTTOM and TOP → equal loads → followers → five 1 kΩ rungs → six lines. IN → follower → six 51 kΩ lane inputs. HYST → collector supply of the first comparators | 59 |

## States

| Case | What happens |
| --- | --- |
| Timing | No clock. A gate follows IN within about 5 µs plus the 100 kΩ and cable load. |
| Startup | All six lanes settle within 1 ms after the reference. Inside a hysteresis band a lane may start lit or dark. |
| Reset | None needed. The state depends only on IN, the levers and HYST. |
| Simultaneous | A jump of IN over several lines changes all of them within 1 µs of each other. The order is not defined. |
| Clipping | IN below 0 V is held near 0 V, so G1 may stay lit if BOTTOM is at 0. IN above TOP keeps all six lit. |
| Inactive | Nothing in IN: 0 V. Raise BOTTOM a little above 0 and all gates are dark. |
| Failure | Two neighbouring lines could swap if comparator offsets exceed the distance between them. |
| Recovery | Remove the fault. Nothing is stored, so the gates are right again at once. |
| Impedance | Sources up to 1 kΩ at every input. |
| Depth with cable | Front board 10 mm behind the panel, 12 mm posts, about 43 mm with the bus plug and 58 mm with the bend of the ribbon. Not measured. |

## Numbers

Calculated from data sheet limits. None of them was measured.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Smallest band | 51/1000 × (0.42 − 0.10) V | 16.15 mV | HYST fully left. Out goes this far below its line |
| Largest band | 51/1000 × (4.58 − 0.10) V | 228.65 mV | HYST fully right |
| Line error | 4 + 2.4 + 2.6 | 9 mV | Comparator offset at −40…85 °C, 1 MΩ loads at ±1%, 50 nA in 51 kΩ. Two lines closer than 18 mV may swap |
| Ladder current | 5 V / 5 kΩ | 1 mA | BOTTOM and TOP at opposite ends |
| Rung error | 0.1% + 0.1% of 5 V × 0.24 | 2.4 mV | Middle line, five 1 kΩ 0.1% parts at opposite limits. Order of the lines cannot change |
| Packages on both rails | 6 × 5 + 8 × 0 + 0.05 × 0 | 30 mA | Quad op amps at 1.5 mA per section, gain cells at their maximum, switches |
| Fader lamps | 2 × 2.31 | 4.62 mA | All levers at the top |
| Reference load | 0.625 × 2 + 0.063 × 1 + 1.25 × 0 + 2.5 | 3.813 mA | Tracks 20% low, dividers, inverter. The REF5050 may give 10 mA |
| 5 V load | 9 + 0.54 × 6 | 12.24 mA | Regulator, logic and every 10 kΩ pull-up low at once |
| Positive rail | 30.00 + 4.62 + 3.81 + 1.2 + 12.24 + 0.00 + 6 + 6 | 63.873 mA | Everything above plus reference chip, comparators and 6 mA for cables |
| Negative rail | 30.00 + 1.25 × 0 + 8 | 38 mA | Packages, negative track end, cables |
| Margin on the worse rail | 96 − rail | 32.127 mA | 96 mA is 80% of the PTC hold current at 50 °C. Start-up current is not included |

## The test that can sink it

Risk: Two neighbouring lines could swap if comparator offsets exceed the distance between them.

Do: Set BOTTOM 2.0 V and TOP 2.1 V, ramp IN from 1.9 to 2.2 V and back at 0.1 V/s with HYST at minimum. Then cross the levers slowly until BOTTOM is above TOP.

Pass: At 0.5 V of span or more G1…G6 light strictly in order and each gate changes once per direction. Report the smallest span that still keeps the order. After crossing the order is G6…G1 and no gate is stuck.

## Chips

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsTOP plus wiper, minus E, drive B · 7/6/5 hands/frontsBOTTOM plus wiper, minus E, drive B · 8/9/10 hands/frontkHYST unity wiper buffer · 14/13/12 hands/frontiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoG1 plus audio, unity feedback before limit · 7/6/5 send/frontoG2 plus audio, unity feedback before limit · 8/9/10 send/frontoG3 plus audio, unity feedback before limit · 14/13/12 send/frontoG4 plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/frontoG5 plus audio, unity feedback before limit · 7/6/5 send/frontoG6 plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pathamp1 | 1/2/3 INB from + INCLAMP and − INB unity feedback · 7/6/5 TOPB from + TOPtap and − TOPB unity feedback · 8/9/10 BOTTOMB from + BOTTOMtap and − BOTTOMB unity feedback · 14/13/12 BAND from + hystTap and − BAND unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathcmp1 | 1/2/3 H1 open collector, + P1 and − BOTTOMB · 7/6/5 ON1 open collector, + H1 and − SLICE | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 H2 open collector, + P2 and − LINE2 · 7/6/5 ON2 open collector, + H2 and − SLICE | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 H3 open collector, + P3 and − LINE3 · 7/6/5 ON3 open collector, + H3 and − SLICE | — | pathcmp3VCC |
| pathcmp4 | 1/2/3 H4 open collector, + P4 and − LINE4 · 7/6/5 ON4 open collector, + H4 and − SLICE | — | pathcmp4VCC |
| pathcmp5 | 1/2/3 H5 open collector, + P5 and − LINE5 · 7/6/5 ON5 open collector, + H5 and − SLICE | — | pathcmp5VCC |
| pathcmp6 | 1/2/3 H6 open collector, + P6 and − TOPB · 7/6/5 ON6 open collector, + H6 and − SLICE | — | pathcmp6VCC |

## Board links

| Link | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / NC |
| mate7 | mate7.plug | mate7.socket | TOP / BOTTOM / HYST |
| mate10 | mate10.plug | mate10.socket | IN / NC / NC |
| mate11 | mate11.plug | mate11.socket | ON1 / ON2 / ON3 |
| mate14 | mate14.plug | mate14.socket | ON4 / ON5 / ON6 |

## Open questions about parts

Assembly is open for every line. These questions come on top.

| MPN | What | If it goes wrong | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |

## Not counted as fitted

| Kind | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 6 |
| finish | Silver 6 × 9 × 0.5 mm washers | 7 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
