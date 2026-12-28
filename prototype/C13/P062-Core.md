# P062-Core · Two-finger Spread

Raise two voices together, then exchange finger heights around the same middle note.

**Physical hold · tests NOT RUN.** One instrument with either front. [Operating limits](engineering.md#p062) · [Proposed parts](P062-Core-bom.md) · [Expanded CSV](P062-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF, -REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply and reference"| path
  hands -->|"WIDTH · local control to GAP"| send
  path -->|"absolute, GND · buffered track or switch source"| hands
  hands -->|"LEFT, RIGHT, GND · control voltage"| path
  hands -->|"SHIFT, GND · buffered CV"| path
  path -->|"MID, GND · CV to MID"| send
  path -->|"LEAD, GND · CV to LEAD"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and generate VCC, VEE, GND, +REF, -REF, 5V | Keyed entry, reservoirs, precision 5 V and inverter, filtered regulator | 24 |
| hands | Condition WIDTH, LEFT, RIGHT, SHIFT | Track buffers, lamp servos, analog switches where specified | 22 |
| path | Compare the two fingers | Buffered average, signed subtraction, precision magnitude and Schmitt decision | 53 |
| send | Drive MID, GAP, LEAD | Split feedback and individual 1.5 kΩ limits | 17 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate8 | mate8.plug ↔ mate8.socket | absolute, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | LEFT, RIGHT, GND |
| mate13 | mate13.plug ↔ mate13.socket | SHIFT, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | MID, GND, NC |
| mate17 | mate17.plug ↔ mate17.socket | LEAD, GND, NC |

## Playing states

R is the effective right position. MID = (LEFT + R)/2 + SHIFT. WIDTH multiplies the magnitude of R − LEFT. LEAD compares the two before SHIFT or WIDTH. At equality GAP touches zero. The last leader survives until the other fader wins by the hysteresis margin.

| Condition | Response |
| --- | --- |
| Timing | Continuous. Allow 2 ms after a step. LEAD retains the former winner inside about ±25 mV. |
| Startup | Bring rails up together. Keep event jacks low, wait one second and confirm references and an idle state before playing. |
| Reset | No digital reset. Allow filters to settle and establish a known setting after power returns. |
| Simultaneous | Parallel moves translate MID. Exchanging heights crosses one threshold. Equal startup positions give no defined first winner. At equality GAP touches zero. The last leader survives until the other fader wins by the hysteresis margin. |
| Clipping | Keep LEFT and RIGHT in 0…5 V. Outside the declared combined range the average or difference can saturate. |
| Inactive | WIDTH at zero silences GAP while the winner and MID remain live. |
| Failure | Contact noise produces double leadership changes. Discard outputs after rail loss or during a short. |
| Recovery | Remove abnormal drive, establish quiet inputs and recheck the stated test. Fully discharge and restart after a supply fault. |
| Impedance | Keep switch commons, wipers and input sense on front. Virtual grounds and charge storage stay on engine. Only buffered signals and supply services cross. |
| Depth with cable | 10 mm shoulder and 12 mm posts. Allow about 53 mm including plugged cable by precedent plus 5 mm bend uncertainty. Engagement unverified. |

## Panel interface

Source labels retained. Switch choices run from terminal 1 to 3. Confirm lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kWIDTH | WIDTH | continuous | live | Scale the gap alone. | 0…100% of absolute | Physical setting, clockwise increases | Buffered track, 100 kΩ | — | partkWIDTH |
| sLEFT | LEFT | unipolar fader | live | First finger position. | 0…5 V | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | sLEFT.panel |
| sRIGHT | RIGHT | unipolar fader | live | Second finger position before remote adjustment. | 0…5 V | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | sRIGHT.panel |
| iSHIFT | SHIFT | input | patch | Add a common transpose to MID. | ±1 V | 0 V | 1 MΩ, source ≤100 Ω | — | iSHIFT.panel |
| oMID | MID | output | patch | Average the effective finger positions and add SHIFT. | −2…7 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oMID.panel |
| oGAP | GAP | output | patch | Scaled separation. | 0…5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oGAP.panel |
| oLEAD | LEAD | output | patch | High for right above left outside the hysteresis band. | 0/5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oLEAD.panel |

## Calculated limits

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Ideal upward decision | 10 kΩ / 1 MΩ × (2.5 − 0) | 25 mV | Ideal at the stated settings. See operating notes for tolerances and load limits. |
| Lamp allowance | 2 × 2.31 | 4.62 mA | 5.02 V / 2.178 kΩ ceiling in normal operation, including negative return magnitude |
| Reference screen | 0.63s + 0.064k + 1.26b + 1.2 | 2.524 mA | Track counts at −20%, excluding LA…LD driven by zone amplifiers. Additional 1.2 mA for bias networks |
| Dual rail standing load | 6 per quad + 6 per multiplier + 0.1 per switch IC | 42.0 mA | Standing current allowance including parked sections |
| Regulator feed | 7 + 3 + 1.2 per comparator IC | 11.2 mA | Includes logic, divider and collector loads. Measure switching spikes |
| Regulator heat | 6.3 × (feed − 7) + 11.3 × 7 | 105.56 mW | Ignore feed drop for dissipation |
| Positive rail | standing + regulator + lamps + reference + 1.2 + comparator count + 8 | 70.544 mA | 1.2 mA reference overhead, 1 mA per comparator pair, 8 mA signal and cable reserve |
| Negative rail | standing + lamps + 1.26b + 9 | 55.62 mA | Count lamp returns conservatively, 9 mA signal and inverter reserve |

## Rejection test

Contact noise produces double leadership changes.

Cross 1 and 4 V over 500 ms with WIDTH full, SHIFT zero. Reverse and add +1 V SHIFT.

Pass condition — MID stays within 20 mV of 2.5 V before transposition. GAP dips below 20 mV and returns within 40 mV of 3 V. One LEAD transition per pass.

## Package audit

116 proposed installations in 86 lines. Every line awaits assembly confirmation. Open identity, primary source or terminal checks include 1206L016WR, BAV199-7-F, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for each resolution.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sLEFT plus wiper, minus E, drive B · 7/6/5 hands/sRIGHT plus wiper, minus E, drive B · 8/9/10 hands/iSHIFT sense follower, local feedback · 14/13/12 send/oMID plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oGAP plus CV, split feedback at tip and driver · 7/6/5 send/oLEAD plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 WIDTH from + WIDTH wiper and − WIDTH unity feedback · 7/6/5 LEFT from + LEFT wiper and − LEFT unity feedback · 8/9/10 RIGHT from + RIGHT wiper and − RIGHT unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 middle from + middle tap and − middle unity feedback · 7/6/5 transpose from + GND and − transpose virtual ground · 8/9/10 MID from + GND and − MID virtual ground · 14/13/12 negRightSignal from + GND and − negRightSignal virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 difference from + GND and − difference virtual ground · 7/6/5 negGapNeg drive from + GND and − negGapNeg virtual earth · 8/9/10 negGapNeg from + negGapNeg rectified bus and − negGapNeg unity feedback · 14/13/12 negGap from + GND and − negGap virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 absolute from + GND and − absolute virtual ground · 7/6/5 halfRail from + halfRail tap and − halfRail unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
| pathcmp1 | 1/2/3 LEAD open collector, + leader and − other | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
