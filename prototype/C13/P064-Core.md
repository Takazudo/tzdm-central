# P064-Core · Signed Interaction

Hold X positive and move Y slowly across zero to mute and reverse a gesture.

**Physical hold · tests NOT RUN.** One instrument with either front. [Operating limits](engineering.md#p064) · [Proposed parts](P064-Core-bom.md) · [Expanded CSV](P064-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF, -REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF · supply and reference"| path
  hands -->|"AMOUNT, XA, GND, YB · control voltage"| path
  path -->|"dry, soft, GND · buffered track or switch source"| hands
  hands -->|"X, Y, GND · buffered CV"| path
  path -->|"PROD, GND · CV to PROD"| send
  path -->|"MASK, GND · CV to MASK"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and generate VCC, VEE, GND, +REF, -REF | Keyed entry, reservoirs, precision 5 V and inverter | 20 |
| hands | Condition AMOUNT, ROUND, XA, YB, X, Y | Track buffers, lamp servos, analog switches where specified | 26 |
| path | Multiply two signed gestures | Offset summers, four-quadrant product, diode blend and precision absolute value | 46 |
| send | Drive PROD, MASK | Split feedback and individual 1.5 kΩ limits | 13 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate7 | mate7.plug ↔ mate7.socket | AMOUNT, XA, GND |
| mate10 | mate10.plug ↔ mate10.socket | YB, GND, NC |
| mate12 | mate12.plug ↔ mate12.socket | dry, soft, GND |
| mate15 | mate15.plug ↔ mate15.socket | X, Y, GND |
| mate18 | mate18.plug ↔ mate18.socket | PROD, GND, NC |
| mate20 | mate20.plug ↔ mate20.socket | MASK, GND, NC |

## Playing states

a = X + 0.51 XA, b = Y + 0.51 YB. Start at W = ab/10 V. ROUND blends W with its diode-compressed image. AMOUNT scales that blend to p. MASK = abs(p). PROD carries p. A positive MASK should survive either sign and reach its minimum at the same null.

| Condition | Response |
| --- | --- |
| Timing | DC to 100 Hz gesture target. Allow 2 ms after a step, and 40 ms after a mechanical change. |
| Startup | Bring rails up together. Keep event jacks low, wait one second and confirm references and an idle state before playing. |
| Reset | No digital reset. Allow filters to settle and establish a known setting after power returns. |
| Simultaneous | Two negatives produce positive p. At either effective null the ideal wet term disappears. PROD carries p. A positive MASK should survive either sign and reach its minimum at the same null. |
| Clipping | At ±3 V input and ±5 V bias each operand reaches 5.55 V. Excess drive compresses and eventually overloads the multiplier. |
| Inactive | AMOUNT down puts the ideal wet term and MASK at zero. A disconnected input can still carry its bias. |
| Failure | Multiplier offset leaves a false floor on MASK. Discard outputs after rail loss or during a short. |
| Recovery | Remove abnormal drive, establish quiet inputs and recheck the stated test. Fully discharge and restart after a supply fault. |
| Impedance | Keep switch commons, wipers and input sense on front. Virtual grounds and charge storage stay on engine. Only buffered signals and supply services cross. |
| Depth with cable | 10 mm shoulder and 12 mm posts. Allow about 53 mm including plugged cable by precedent plus 5 mm bend uncertainty. Engagement unverified. |

## Panel interface

Source labels retained. Switch choices run from terminal 1 to 3. Confirm lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sAMOUNT | AMOUNT | unipolar fader | live | Level of the shaped product. | 0…100% of ROUND | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | partsAMOUNT |
| kROUND | ROUND | continuous | secondary | Blend from linear to symmetric diode compression. | Dry to rounded, continuous | Physical setting, clockwise increases | Buffered track, 100 kΩ | — | partkROUND |
| bXA | XA | centre click | live | Shift X before multiplication. | ±5 V, zero at click | Physical setting, clockwise increases | Buffered track, 10 kΩ | — | bXA.panel |
| bYB | YB | centre click | live | Shift Y before multiplication. | ±5 V, zero at click | Physical setting, clockwise increases | Buffered track, 10 kΩ | — | bYB.panel |
| iX | X | input | patch | First operand. | ±3 V | 0 V | 1 MΩ, source ≤100 Ω | — | iX.panel |
| iY | Y | input | patch | Second operand. | ±3 V | 0 V | 1 MΩ, source ≤100 Ω | — | iY.panel |
| oPROD | PROD | output | patch | Signed depth output. | ±3.2 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oPROD.panel |
| oMASK | MASK | output | patch | Magnitude after depth, excluding any dry path. | 0…3.2 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oMASK.panel |

## Calculated limits

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Opposite polarity | 3 × (−3) / 10 | -0.9 V | Ideal at the stated settings. See operating notes for tolerances and load limits. |
| Lamp allowance | 1 × 2.31 | 2.31 mA | 5.02 V / 2.178 kΩ ceiling in normal operation, including negative return magnitude |
| Reference screen | 0.63s + 0.064k + 1.26b + 1.2 | 4.414 mA | Track counts at −20%, excluding LA…LD driven by zone amplifiers. Additional 1.2 mA for bias networks |
| Dual rail standing load | 6 per quad + 6 per multiplier + 0.1 per switch IC | 48.0 mA | Standing current allowance including parked sections |
| Positive rail | standing + regulator + lamps + reference + 1.2 + comparator count + 8 | 63.924 mA | 1.2 mA reference overhead, 1 mA per comparator pair, 8 mA signal and cable reserve |
| Negative rail | standing + lamps + 1.26b + 9 | 61.83 mA | Count lamp returns conservatively, 9 mA signal and inverter reserve |

## Rejection test

Multiplier offset leaves a false floor on MASK.

With electrical zero biases, ROUND down and AMOUNT full, drive all sign pairs of 3 V, then short Y to its normal.

Pass condition — PROD takes the sign of XY and MASK remains positive, both magnitudes 0.65…1.15 V. Null below 0.1 V.

## Package audit

105 proposed installations in 76 lines. Every line awaits assembly confirmation. Open identity, primary source or terminal checks include 1206L016WR, BAV199-7-F, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for each resolution.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/bXA unity wiper buffer · 7/6/5 hands/bYB unity wiper buffer · 8/9/10 hands/iX sense follower, local feedback · 14/13/12 hands/iY sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oPROD plus CV, split feedback at tip and driver · 7/6/5 send/oMASK plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| product | XY 7 X1 Xdrive, 8 X2 GND, 1 Y1 Ydrive, 2 Y2 GND, 3 VEE, 4 Z GND, 5 W raw, 6 VCC | — | productVCC, productVEE |
| handsamp1 | 1/2/3 AMOUNT B from + AMOUNT wiper and − AMOUNT E · 7/6/5 AMOUNT from + AMOUNT wiper and − AMOUNT unity feedback · 8/9/10 ROUND from + ROUND wiper and − ROUND unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 Xminus from + GND and − Xminus virtual ground · 7/6/5 Xdrive from + GND and − Xdrive virtual ground · 8/9/10 Yminus from + GND and − Yminus virtual ground · 14/13/12 Ydrive from + GND and − Ydrive virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 dry from + raw and − dry unity feedback · 7/6/5 soft from + curved and − soft unity feedback · 8/9/10 maskNegNeg drive from + GND and − maskNegNeg virtual earth · 14/13/12 maskNegNeg from + maskNegNeg rectified bus and − maskNegNeg unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 maskNeg from + GND and − maskNeg virtual ground · 7/6/5 MASK from + GND and − MASK virtual ground · 8/9/10 PROD from + AMOUNT and − PROD unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
