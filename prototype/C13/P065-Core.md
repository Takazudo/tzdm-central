# P065-Core · Pitch Mirror

Slide the meeting note through a two-voice phrase while keeping ROOT still.

**Physical hold · tests NOT RUN.** One instrument with either front. [Operating limits](engineering.md#p065) · [Proposed parts](P065-Core-bom.md) · [Expanded CSV](P065-Core.csv)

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
  hands -->|"AXIS, FINE, GND · control voltage"| path
  hands -->|"NOTE, ROOT, GND · buffered CV"| path
  path -->|"UP, GND · CV to UP"| send
  path -->|"reflected, GND · CV to DOWN"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and generate VCC, VEE, GND, +REF, -REF | Keyed entry, reservoirs, precision 5 V and inverter | 20 |
| hands | Condition AXIS, RANGE, FINE, NOTE, ROOT | Track buffers, lamp servos, analog switches where specified | 23 |
| path | Reflect pitch about a movable axis | Scaled reference, fine attenuator and selected equal-ratio summers | 37 |
| send | Drive UP, DOWN | Split feedback and individual 1.5 kΩ limits | 13 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate7 | mate7.plug ↔ mate7.socket | AXIS, FINE, GND |
| mate10 | mate10.plug ↔ mate10.socket | NOTE, ROOT, GND |
| mate13 | mate13.plug ↔ mate13.socket | UP, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | reflected, GND, NC |

## Playing states

Manual axis = 0.4 × RANGE × AXIS fraction. Add FINE/101 to obtain pivot P. UP = NOTE + ROOT and DOWN = 2P − NOTE + ROOT. One volt per octave. RANGE sets the AXIS ceiling from 0 to 2 V. ROOT shifts both lines without moving their interval.

| Condition | Response |
| --- | --- |
| Timing | Allow 3 ms after a step with 100 kΩ and up to 10 nF. Keep P between −0.05 and 2.05 V including trim and any captured pitch. |
| Startup | Bring rails up together. Keep event jacks low, wait one second and confirm references and an idle state before playing. |
| Reset | No digital reset. Allow filters to settle and establish a known setting after power returns. |
| Simultaneous | Both voices follow ROOT. At NOTE = P they meet in mirror mode. Moving the pivot changes the reflection at double rate. RANGE sets the AXIS ceiling from 0 to 2 V. ROOT shifts both lines without moving their interval. |
| Clipping | Excess pivot or transpose breaks the sum invariant as soon as a summer or tip driver runs out of swing. |
| Inactive | Empty NOTE gives UP = ROOT and DOWN = 2P + ROOT. An unplugged ROOT adds zero. |
| Failure | Two independent resistor ratios can put the reflected voice audibly out of tune. Discard outputs after rail loss or during a short. |
| Recovery | Remove abnormal drive, establish quiet inputs and recheck the stated test. Fully discharge and restart after a supply fault. |
| Impedance | Keep switch commons, wipers and input sense on front. Virtual grounds and charge storage stay on engine. Only buffered signals and supply services cross. |
| Depth with cable | 10 mm shoulder and 12 mm posts. Allow about 53 mm including plugged cable by precedent plus 5 mm bend uncertainty. Engagement unverified. |

## Panel interface

Source labels retained. Switch choices run from terminal 1 to 3. Confirm lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sAXIS | AXIS | unipolar fader | live | Set the manual pivot contribution within RANGE. | 0…100% of RANGE | Physical setting, up increases | Buffered track, 10 kΩ | Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative. | partsAXIS |
| kRANGE | RANGE | continuous | secondary | Supply the upper end of AXIS. | 0…5 V | Physical setting, clockwise increases | Buffered track, 100 kΩ | — | kRANGE.panel |
| bFINE | FINE | centre click | secondary | Offset the pivot by about ±59 cents, click targets zero. | ±5 V, zero at click | Physical setting, clockwise increases | Buffered track, 10 kΩ | — | bFINE.panel |
| iNOTE | NOTE | input | patch | Direct pitch and source of reflected motion. | 0…2 V | 0 V | 1 MΩ, source ≤100 Ω | — | iNOTE.panel |
| iROOT | ROOT | input | patch | Add equally to both outputs after determining the pivot. | ±1 V | 0 V | 1 MΩ, source ≤100 Ω | — | iROOT.panel |
| oUP | UP | output | patch | NOTE plus ROOT. | −1…3 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oUP.panel |
| oDOWN | DOWN | output | patch | Twice the pivot minus NOTE plus ROOT. | −3.1…5.1 V target | Driven, TN isolated | ≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback | — | oDOWN.panel |

## Calculated limits

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| DOWN for NOTE 1.25 V, ROOT 0 | 2 × 1 − 1.25 | 0.75 V | Ideal at the stated settings. See operating notes for tolerances and load limits. |
| Lamp allowance | 1 × 2.31 | 2.31 mA | 5.02 V / 2.178 kΩ ceiling in normal operation, including negative return magnitude |
| Reference screen | 0.63s + 0.064k + 1.26b + 1.2 | 3.154 mA | Track counts at −20%, excluding LA…LD driven by zone amplifiers. Additional 1.2 mA for bias networks |
| Dual rail standing load | 6 per quad + 6 per multiplier + 0.1 per switch IC | 36.0 mA | Standing current allowance including parked sections |
| Positive rail | standing + regulator + lamps + reference + 1.2 + comparator count + 8 | 50.664 mA | 1.2 mA reference overhead, 1 mA per comparator pair, 8 mA signal and cable reserve |
| Negative rail | standing + lamps + 1.26b + 9 | 48.57 mA | Count lamp returns conservatively, 9 mA signal and inverter reserve |

## Rejection test

Two independent resistor ratios can put the reflected voice audibly out of tune.

Set measured P = 1 V. Sweep NOTE 0…2 V with ROOT zero into 100 kΩ and 10 nF. Repeat with ROOT +0.5 V.

Pass condition — After 3 ms the sum differs from 2P + 2ROOT by ≤4 cents. Log both tip errors and reject unmatched sets.

## Package audit

93 proposed installations in 69 lines. Every line awaits assembly confirmation. Open identity, primary source or terminal checks include 1206L016WR, BAV199-7-F, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for each resolution.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kRANGE unity wiper buffer · 7/6/5 hands/bFINE unity wiper buffer · 8/9/10 hands/iNOTE sense follower, local feedback · 14/13/12 hands/iROOT sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oUP plus CV, split feedback at tip and driver · 7/6/5 send/oDOWN plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 AXIS B from + AXIS wiper and − AXIS E · 7/6/5 AXIS from + AXIS wiper and − AXIS unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 manual from + axisTap and − manual unity feedback · 7/6/5 fineTrim from + fine tap and − fineTrim unity feedback · 8/9/10 negativePivot from + GND and − negativePivot virtual ground · 14/13/12 negativeUp from + GND and − negativeUp virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 UP from + GND and − UP virtual ground · 7/6/5 negativeRoot from + GND and − negativeRoot virtual ground · 8/9/10 reflected from + GND and − reflected virtual ground | 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
