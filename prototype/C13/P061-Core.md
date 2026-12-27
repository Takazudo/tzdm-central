# P061-Core · Fader Velocity

Send POS to a filter and the directional envelopes to two percussion voices. Repeat the same rise faster.

**Physical hold · tests NOT RUN.** One instrument with either front. [Operating limits](engineering.md#p061) · [Proposed parts](P061-Core-bom.md) · [Expanded CSV](P061-Core.csv)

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
  hands -->|"PLAY, DECAY, GND, SENSE, BIAS · control voltage"| path
  path -->|"slope, GND · buffered track or switch source"| hands
  path -->|"POS, GND · CV to POS"| send
  path -->|"UP, GND · CV to UP"| send
  path -->|"DOWN, GND · CV to DOWN"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and generate VCC, VEE, GND, +REF, -REF | Keyed entry, reservoirs, precision 5 V and inverter | 20 |
| hands | Condition PLAY, DECAY, SENSE, BIAS | Track buffers, lamp servos, analog switches where specified | 19 |
| path | Separate motion from position | Two-pole derivative, biased half waves and independent peak nodes | 74 |
| send | Drive POS, UP, DOWN | Split feedback and individual 1.5 kΩ limits | 18 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate7 | mate7.plug ↔ mate7.socket | PLAY, DECAY, GND |
| mate10 | mate10.plug ↔ mate10.socket | SENSE, BIAS, GND |
| mate13 | mate13.plug ↔ mate13.socket | slope, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | POS, GND, NC |
| mate17 | mate17.plug ↔ mate17.socket | UP, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | DOWN, GND, NC |

## Playing states

A 0.2 s differentiator with 10 and 20 ms poles drives SENSE. Speed = −SENSE − 0.051 BIAS. UPFast and DOWNFast take positive parts of ±speed less 5/11 V. Each charges its own tail through one junction. POS ignores both. At maximum DECAY the destination is zero. Lowering it shortens the audible part of either exponential.

| Condition | Response |
| --- | --- |
| Timing | Allow 100 ms for a rate plateau. Release follows 100 ms nominal toward DECAY − 5 V before clipping negative tails to zero. |
| Startup | Bring rails up together. Keep event jacks low, wait one second and confirm references and an idle state before playing. |
| Reset | No digital reset. Allow filters to settle and establish a known setting after power returns. |
| Simultaneous | A reversal starts a new attack while the opposite tail can still sound. At maximum DECAY the destination is zero. Lowering it shortens the audible part of either exponential. |
| Clipping | Extreme flicks saturate the derivative. Stay below 40 V/s for calibrated comparison. |
| Inactive | Stopped PLAY holds POS. With either bias extreme the 255 mV rate offset remains inside the 455 mV dead band. |
| Failure | Wiper noise can masquerade as a fast hit. Discard outputs after rail loss or during a short. |
| Recovery | Remove abnormal drive, establish quiet inputs and recheck the stated test. Fully discharge and restart after a supply fault. |
| Impedance | Keep switch commons, wipers and input sense on front. Virtual grounds and charge storage stay on engine. Only buffered signals and supply services cross. |
| Depth with cable | 10 mm shoulder and 12 mm posts. Allow about 53 mm including plugged cable by precedent plus 5 mm bend uncertainty. Engagement unverified. |

## Panel interface

Source labels retained. Switch choices run from terminal 1 to 3. Confirm lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sPLAY | PLAY | unipolar fader | live | Move the filter and excite the direction detectors. | 0…5 V | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | sPLAY.panel |
| sDECAY | DECAY | unipolar fader | live | Raise the discharge destination toward zero for longer tails. | 0…5 V | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | sDECAY.panel |
| kSENSE | SENSE | continuous | secondary | Scale both rates before the dead band. | 0…100% of slope | Physical setting, clockwise increases | Buffered track, 100 kΩ | — | partkSENSE |
| bBIAS | BIAS | centre click | secondary | At positive settings favour downward strokes. Click targets equal response. | ±5 V, zero at click | Physical setting, clockwise increases | Buffered track, 10 kΩ | — | bBIAS.panel |
| oPOS | POS | output | patch | Continuous position, independent of speed. | 0…5 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oPOS.panel |
| oUP | UP | output | patch | Positive envelope of an ascent. | 0…8 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oUP.panel |
| oDOWN | DOWN | output | patch | Positive envelope of a descent. | 0…8 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oDOWN.panel |

## Calculated limits

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Fast attack before catch diode | 0.2 × 5 / 0.25 − 5/11 | 3.54545 V | Ideal at the stated settings. See operating notes for tolerances and load limits. |
| Lamp allowance | 2 × 2.31 | 4.62 mA | 5.02 V / 2.178 kΩ ceiling in normal operation, including negative return magnitude |
| Reference screen | 0.63s + 0.064k + 1.26b + 1.2 | 3.784 mA | Track counts at −20%, excluding LA…LD driven by zone amplifiers. Additional 1.2 mA for bias networks |
| Dual rail standing load | 6 per quad + 6 per multiplier + 0.1 per switch IC | 54.0 mA | Standing current allowance including parked sections |
| Positive rail | standing + regulator + lamps + reference + 1.2 + comparator count + 8 | 71.604 mA | 1.2 mA reference overhead, 1 mA per comparator pair, 8 mA signal and cable reserve |
| Negative rail | standing + lamps + 1.26b + 9 | 68.88 mA | Count lamp returns conservatively, 9 mA signal and inverter reserve |

## Rejection test

Wiper noise can masquerade as a fast hit.

Start at rest. Centre BIAS electrically and open SENSE. Drive 0…5 V in 1 s then 250 ms with two seconds between strokes. Repeat downward.

Pass condition — Final POS differs by <10 mV. Fast peak exceeds slow by >1.5 V, quiet side <0.1 V on isolated strokes.

## Package audit

131 proposed installations in 100 lines. Every line awaits assembly confirmation. Open identity, primary source or terminal checks include 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for each resolution.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sPLAY plus wiper, minus E, drive B · 7/6/5 hands/sDECAY plus wiper, minus E, drive B · 8/9/10 hands/bBIAS unity wiper buffer · 14/13/12 send/oPOS plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oUP plus CV, split feedback at tip and driver · 7/6/5 send/oDOWN plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 PLAY from + PLAY wiper and − PLAY unity feedback · 7/6/5 DECAY from + DECAY wiper and − DECAY unity feedback · 8/9/10 SENSE from + SENSE wiper and − SENSE unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 slope from + GND and − derivative virtual ground · 7/6/5 speed from + GND and − speed virtual ground · 8/9/10 reverse from + GND and − reverse virtual ground · 14/13/12 floor from + guard and − floor unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 sink from + GND and − sink virtual ground · 7/6/5 tail from + GND and − tail virtual ground · 8/9/10 UPFast drive from + GND and − UPFast virtual earth · 14/13/12 UPFast from + UPFast rectified bus and − UPFast unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 UPHeld from + UP memory and − UPHeld unity feedback · 7/6/5 UPBack from + GND and − UPBack virtual ground · 8/9/10 UP drive from + GND and − UP virtual earth · 14/13/12 UP from + UP rectified bus and − UP unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 DOWNFast drive from + GND and − DOWNFast virtual earth · 7/6/5 DOWNFast from + DOWNFast rectified bus and − DOWNFast unity feedback · 8/9/10 DOWNHeld from + DOWN memory and − DOWNHeld unity feedback · 14/13/12 DOWNBack from + GND and − DOWNBack virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 DOWN drive from + GND and − DOWN virtual earth · 7/6/5 DOWN from + DOWN rectified bus and − DOWN unity feedback · 8/9/10 POS from + PLAY and − POS unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp5VCC, pathamp5VEE |
