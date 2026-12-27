# P081-Core · Common Ground

Set three equal copies, bring up REJECT, then change the first voice.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p081) · [Proposed parts](P081-Core-bom.md) · [Expanded CSV](P081-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF -REF · supply"| path
  hands -->|"A, B, GND, C, REJECT, TRIM · buffered track"| path
  path -->|"AVG, GND · track drive"| hands
  hands -->|"IN1, IN2, GND, IN3 · audio or CV"| path
  path -->|"DIF1, DIF2, GND, DIF3, AVG · audio"| send
```

### Inside the transfer

* IN1…3 → level cells A/B/C → three negative voices → DIF summing legs
* Negative voices → mean → inverter → AVG
* AVG → TRIM → REJECT cell → sign restore → DIF1…3 summing legs

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect ±12 V, establish reference and local services | Shrouded entry and filtered reference with inverter | 20 |
| hands | Read A, B, C, REJECT, TRIM, IN1, IN2, IN3 | Local followers, LED feedback and contact filters where fitted | 45 |
| path | Remove a variable share of the common bus | Three inverting current receivers, passive mean, positive AVG, reference cell and three inverting summers | 80 |
| send | Drive DIF1, DIF2, DIF3, AVG | Feedback upstream of 1.5 kΩ | 13 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, NC, NC |
| mate6 | mate6.plug ↔ mate6.socket | A, B, GND |
| mate9 | mate9.plug ↔ mate9.socket | C, REJECT, GND |
| mate12 | mate12.plug ↔ mate12.socket | TRIM, GND, NC |
| mate14 | mate14.plug ↔ mate14.socket | AVG, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | IN1, IN2, GND |
| mate19 | mate19.plug ↔ mate19.socket | IN3, GND, NC |
| mate21 | mate21.plug ↔ mate21.socket | DIF1, DIF2, GND |
| mate24 | mate24.plug ↔ mate24.socket | DIF3, AVG, GND |

## Playing states

Level each source before averaging. At full TRIM and REJECT each difference approaches its own levelled input minus the selected mean. AVG uses every lane. Full subtraction gives zero sum for the three residuals.

| Condition | Response |
| --- | --- |
| Timing | Continuous. Start null checks below 200 Hz, then sweep. Let contacts settle 40 ms. |
| Startup | Apply both rails. Begin with attenuation high and disregard the first two seconds. |
| Reset | No retained state. Unplug external normal before checking the local null. |
| Simultaneous | All lane faders also move AVG. REJECT acts equally on all residuals. AVG uses every lane. Full subtraction gives zero sum for the three residuals. |
| Inactive | At minimum REJECT the lanes pass independently within cell leakage. AVG stays live. |
| Clipping | Opposite signals can demand 10 V difference. Reduce lane or reference level before the ±9 V margin. |
| Failure | Gain tracking and reference delay limit the null. Treat rail loss, excessive heating and sustained short as invalid output. |
| Recovery | Remove the patch fault, turn down the mix, allow reservoirs to discharge and the PTC to cool before restarting. |
| Impedance | Keep unbuffered wipers on front, summing and timing nodes on engine except the local wiper glide. Cross buffered signals, supply returns and named switch filters only. |
| Depth with cable | Front and engine. 10 mm jack shoulder, 12 mm posts, about 43.3 mm plugged or 53 mm with bend. Allow 5 mm uncertainty pending connector, cable and panel tests. |

## Panel interface

Original legend retained. Toggle states follow physical order, open first.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sA | A | unipolar fader | live | Fader for lane A | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sA.panel |
| sB | B | unipolar fader | live | Fader for lane B | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sB.panel |
| sC | C | unipolar fader | live | Fader for lane C | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sC.panel |
| sREJECT | REJECT | unipolar fader | live | Raise the shared subtraction | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sREJECT.panel |
| kTRIM | TRIM | continuous | secondary | Scale the chosen reference before REJECT | 0…1 continuous | As set, clockwise increases | High impedance wiper follower | — | partkTRIM |
| iIN1 | IN1 | input | patch | Voice one | ±5 V peak | 0 V | 1 MΩ shunt | — | iIN1.panel |
| iIN2 | IN2 | input | patch | Voice two | ±5 V peak | 0 V | 1 MΩ shunt | — | iIN2.panel |
| iIN3 | IN3 | input | patch | Voice three | ±5 V peak | 0 V | 1 MΩ shunt | — | iIN3.panel |
| oDIF1 | DIF1 | output | patch | Residual of lane A | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oDIF1.panel |
| oDIF2 | DIF2 | output | patch | Residual of lane B | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oDIF2.panel |
| oDIF3 | DIF3 | output | patch | Residual of lane C | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oDIF3.panel |
| oAVG | AVG | output | patch | Local average before trim and rejection | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oAVG.panel |

## Calculated limits

[Review calculations and rejection limits](engineering.md#p081)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Second lane change | −0.6 / 3 | -0.2 V | Ideal gains, coherent copies, before output loss |
| Lamp drive | 4 × 2.31 | 9.24 mA | 5.01 V over 2.178 kΩ, rounded up per slider |
| Reference output | 0.63 per illuminated track + 0.064 per DC dial + 1 | 3.52 mA | Track tolerance −20%, 1 mA reserve for dividers, ladder and inverter, hold charging checked separately |
| Dual supplies | 4 × 6 + 6 × 3 + 1 × 8 | 50.0 mA | Each rail, idle allowance in order OPA4197IPWR / OPA4991IPWR / SSI2164S-TU |
| Positive rail | dual + lamps + reference + 1.2 + regulator + 0.0 + 8 | 71.96 mA | Includes comparator supply and 8 mA combined signal reserve. Check hot PTC and inrush. |
| Negative rail | dual + 9 | 59.0 mA | 8 mA signal reserve and 1 mA for negative reference distribution |

## Rejection test

Gain tracking and reference delay limit the null.

Feed three synchronous 100 Hz tones at 2 V peak, levels, TRIM and REJECT full. Then add 0.6 V peak to IN1.

Pass if the following holds. Equal residuals each stay below 0.2 V peak. The three changes at the drivers are +0.4, −0.2 and −0.2 V within 50 mV.

## Package audit

158 proposed instances across 108 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sA plus wiper, minus E, drive B · 7/6/5 hands/sB plus wiper, minus E, drive B · 8/9/10 hands/sC plus wiper, minus E, drive B · 14/13/12 hands/sREJECT plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iIN1 sense follower, local feedback · 7/6/5 hands/iIN2 sense follower, local feedback · 8/9/10 hands/iIN3 sense follower, local feedback · 14/13/12 send/oDIF1 plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oDIF2 plus audio, unity feedback before limit · 7/6/5 send/oDIF3 plus audio, unity feedback before limit · 8/9/10 send/oAVG plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsamp1 | 1/2/3 A from + A wiper and − A unity feedback · 7/6/5 B from + B wiper and − B unity feedback · 8/9/10 C from + C wiper and − C unity feedback · 14/13/12 REJECT from + REJECT wiper and − REJECT unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 TRIM from + TRIM tap and − TRIM unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 AVC from + GND and − AVC virtual ground · 7/6/5 minusA from + GND and − minusA node · 8/9/10 BVC from + GND and − BVC virtual ground · 14/13/12 minusB from + GND and − minusB node | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 CVC from + GND and − CVC virtual ground · 7/6/5 minusC from + GND and − minusC node · 8/9/10 negativeMean from + negativeMean star and − negativeMean unity feedback · 14/13/12 AVG from + GND and − AVG virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 REJECTVC from + GND and − REJECTVC virtual ground · 7/6/5 negativeBus from + GND and − negativeBus node · 8/9/10 shared from + GND and − shared virtual ground · 14/13/12 DIF1 from + GND and − DIF1 virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 DIF2 from + GND and − DIF2 virtual ground · 7/6/5 DIF3 from + GND and − DIF3 virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathquad1 | 2/3/4 minusA current input, VC AVC, current into minusA node · 7/6/5 minusB current input, VC BVC, current into minusB node · 10/11/12 minusC current input, VC CVC, current into minusC node · 15/14/13 negativeBus current input, VC REJECTVC, current into negativeBus node | — | pathquad1VCC, pathquad1VEE |
