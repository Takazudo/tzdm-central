# P063-Core · Four-zone Sweep

Patch four envelopes to four voices and pass one hand from the first to the last.

**Physical hold · tests NOT RUN.** One instrument with either front. [Operating limits](engineering.md#p063) · [Proposed parts](P063-Core-bom.md) · [Expanded CSV](P063-Core.csv)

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
  hands -->|"SCAN, OVER, GND, SOFT, DEPTH · control voltage"| path
  path -->|"backwards, GND · buffered track or switch source"| hands
  hands -->|"TRAVEL, GND · buffered CV"| path
  path -->|"AZone, GND · CV to A"| send
  path -->|"BZone, GND · CV to B"| send
  path -->|"CZone, GND · CV to C"| send
  path -->|"DZone, GND · CV to D"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and generate VCC, VEE, GND, +REF, -REF | Keyed entry, reservoirs, precision 5 V and inverter | 20 |
| hands | Condition SCAN, OVER, SOFT, DEPTH, TRAVEL | Track buffers, lamp servos, analog switches where specified | 24 |
| path | Turn travel into four envelopes | Reference ladder, signed distance, precision half waves and shared soft ceiling | 114 |
| send | Drive A, B, C, D | Split feedback and individual 1.5 kΩ limits | 23 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate7 | mate7.plug ↔ mate7.socket | SCAN, OVER, GND |
| mate10 | mate10.plug ↔ mate10.socket | SOFT, DEPTH, GND |
| mate13 | mate13.plug ↔ mate13.socket | backwards, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | TRAVEL, GND, NC |
| mate17 | mate17.plug ↔ mate17.socket | AZone, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | BZone, GND, NC |
| mate21 | mate21.plug ↔ mate21.socket | CZone, GND, NC |
| mate23 | mate23.plug ↔ mate23.socket | DZone, GND, NC |

## Playing states

x = SCAN + DEPTH × TRAVEL. Each distance d = x − centre gives u = max(0, −d). A second rectifier delivers max(0, W − d − 2u). W = 5 × 22/122 + 0.51 OVER. A series resistor and a diode to 5 − 0.51 SOFT compress the peaks. The reference ladder places the peaks at 0, 5/3, 10/3 and 5 V. More OVER trades isolation for level as well as width.

| Condition | Response |
| --- | --- |
| Timing | Slow gestures to 10 Hz. Check return within 3 ms after a centre crossing and 10 ms after overdrive. |
| Startup | Bring rails up together. Keep event jacks low, wait one second and confirm references and an idle state before playing. |
| Reset | No digital reset. Allow filters to settle and establish a known setting after power returns. |
| Simultaneous | Opposite hand and CV motions cancel before windowing. At a boundary both outputs can be nonzero. The reference ladder places the peaks at 0, 5/3, 10/3 and 5 V. More OVER trades isolation for level as well as width. |
| Clipping | Operate at x = 0…5 V. Passing an endpoint fades the last region. Extreme overtravel can clip the distance amplifiers. |
| Inactive | At zero DEPTH, SCAN alone sets the position. Outside the selected width a channel falls to zero. |
| Failure | The narrowest setting can cut a hole between voices if the ladder or width shifts. Discard outputs after rail loss or during a short. |
| Recovery | Remove abnormal drive, establish quiet inputs and recheck the stated test. Fully discharge and restart after a supply fault. |
| Impedance | Keep switch commons, wipers and input sense on front. Virtual grounds and charge storage stay on engine. Only buffered signals and supply services cross. |
| Depth with cable | 10 mm shoulder and 12 mm posts. Allow about 53 mm including plugged cable by precedent plus 5 mm bend uncertainty. Engagement unverified. |

## Panel interface

Source labels retained. Switch choices run from terminal 1 to 3. Confirm lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSCAN | SCAN | unipolar fader | live | Move the common position through four centres. | 0…5 V | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | sSCAN.panel |
| sOVER | OVER | unipolar fader | live | Widen every window and increase peak level. | 0…5 V | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | sOVER.panel |
| kSOFT | SOFT | continuous | secondary | Lower the common diode knee to compress tall peaks. | 0…5 V | Physical setting, clockwise increases | Buffered track, 100 kΩ | — | kSOFT.panel |
| bDEPTH | DEPTH | centre click | live | Bipolar gain on TRAVEL before addition. | −1…+1, zero at click | Physical setting, clockwise increases | Buffered track, 10 kΩ | — | partbDEPTH |
| iTRAVEL | TRAVEL | input | patch | Offset the hand position via DEPTH. | ±5 V | 0 V | 1 MΩ, source ≤100 Ω | — | iTRAVEL.panel |
| oA | A | output | patch | Window A at 0 V. | 0…3.5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oA.panel |
| oB | B | output | patch | Window B at 5/3 V. | 0…3.5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oB.panel |
| oC | C | output | patch | Window C at 10/3 V. | 0…3.5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oC.panel |
| oD | D | output | patch | Window D at 5 V. | 0…3.5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oD.panel |

## Calculated limits

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Narrow crossover level | 5 × 22/122 − 5/6 | 0.06831 V | Ideal at the stated settings. See operating notes for tolerances and load limits. |
| Lamp allowance | 2 × 2.31 | 4.62 mA | 5.02 V / 2.178 kΩ ceiling in normal operation, including negative return magnitude |
| Reference screen | 0.63s + 0.064k + 1.26b + 1.2 | 3.784 mA | Track counts at −20%, excluding LA…LD driven by zone amplifiers. Additional 1.2 mA for bias networks |
| Dual rail standing load | 6 per quad + 6 per multiplier + 0.1 per switch IC | 60.0 mA | Standing current allowance including parked sections |
| Positive rail | standing + regulator + lamps + reference + 1.2 + comparator count + 8 | 77.604 mA | 1.2 mA reference overhead, 1 mA per comparator pair, 8 mA signal and cable reserve |
| Negative rail | standing + lamps + 1.26b + 9 | 74.88 mA | Count lamp returns conservatively, 9 mA signal and inverter reserve |

## Rejection test

The narrowest setting can cut a hole between voices if the ladder or width shifts.

SCAN zero, DEPTH fully positive, SOFT minimum. Ramp TRAVEL 0…5 V in two seconds and count outputs above 50 mV at 2.5 V.

Pass condition — Ordered peaks, two active at minimum and four at maximum OVER, no interval with all below 30 mV.

## Package audit

181 proposed installations in 142 lines. Every line awaits assembly confirmation. Open identity, primary source or terminal checks include 1206L016WR, BAV199-7-F, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for each resolution.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sSCAN plus wiper, minus E, drive B · 7/6/5 hands/sOVER plus wiper, minus E, drive B · 8/9/10 hands/kSOFT unity wiper buffer · 14/13/12 hands/iTRAVEL sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oA plus CV, split feedback at tip and driver · 7/6/5 send/oB plus CV, split feedback at tip and driver · 8/9/10 send/oC plus CV, split feedback at tip and driver · 14/13/12 send/oD plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 SCAN from + SCAN wiper and − SCAN unity feedback · 7/6/5 OVER from + OVER wiper and − OVER unity feedback · 8/9/10 DEPTH from + DEPTH wiper and − DEPTH unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 backwards from + GND and − backwards virtual ground · 7/6/5 negativePosition from + GND and − negativePosition virtual ground · 8/9/10 negativeWidth from + GND and − negativeWidth virtual ground · 14/13/12 baseWidth from + width tap and − baseWidth unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 knee from + GND and − knee virtual ground · 7/6/5 one from + third and − one unity feedback · 8/9/10 two from + twoThirds and − two unity feedback · 14/13/12 APos from + GND and − APos virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 ANeg drive from + GND and − ANeg virtual earth · 7/6/5 ARaw drive from + GND and − ARaw virtual earth · 8/9/10 AZone from + A rounded and − AZone unity feedback · 14/13/12 BPos from + GND and − BPos virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 BNeg drive from + GND and − BNeg virtual earth · 7/6/5 BRaw drive from + GND and − BRaw virtual earth · 8/9/10 BZone from + B rounded and − BZone unity feedback · 14/13/12 CPos from + GND and − CPos virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 CNeg drive from + GND and − CNeg virtual earth · 7/6/5 CRaw drive from + GND and − CRaw virtual earth · 8/9/10 CZone from + C rounded and − CZone unity feedback · 14/13/12 DPos from + GND and − DPos virtual ground | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 DNeg drive from + GND and − DNeg virtual earth · 7/6/5 DRaw drive from + GND and − DRaw virtual earth · 8/9/10 DZone from + D rounded and − DZone unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp6VCC, pathamp6VEE |
