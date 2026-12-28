# P032-Core · Rotating Sine Pair

Set ANGLE halfway. Sweep MOVE slowly and raise DEPTH while comparing TURN with both fixed outputs.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p032) · [Proposed parts](P032-Core-bom.md) · [Expanded CSV](P032-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  time["engine · time · mixed"]
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| path
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| time
  path -->|"under, over · analog and comparator decisions"| time
  time -->|"endpoint enables, HALF pair when fitted · logic 0/5 V"| path
  hands -->|"FREQ, TUNE, GND, ANGLE, DEPTH · buffered control"| path
  hands -->|"PITCH, MOVE, GND · buffered input"| path
  path -->|"SIN, COS, GND, TURN · audio"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and furnish VCC, VEE, GND, +REF, -REF, 5V | Shrouded entry, filtered precision reference and inverter, filtered local regulator | 24 |
| hands | Read FREQ, TUNE, ANGLE, DEPTH, PITCH, MOVE | Input followers, lamp feedback and debounced toggles where fitted | 30 |
| path | Maintain quadrature and rotate a reference | Matched SSI2164 integrators, symmetric amplitude control, bounded interpolation and radius correction. | 88 |
| send | Drive SIN, COS, TURN | Local unity feedback before series isolation | 11 |
| time | Select the active quadrant | Schmitt NAND control and polarity complements | 2 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, 5V |
| mate11 | mate11.plug ↔ mate11.socket | FREQ, TUNE, GND |
| mate14 | mate14.plug ↔ mate14.socket | ANGLE, DEPTH, GND |
| mate17 | mate17.plug ↔ mate17.socket | PITCH, MOVE, GND |
| mate20 | mate20.plug ↔ mate20.socket | SIN, COS, GND |
| mate23 | mate23.plug ↔ mate23.socket | TURN, GND, NC |

## Playing states

At combined 4 V, speed = +0.2 V. g = 10^(−0.2/0.66) ≈ 0.498. With 51 kΩ and 1 nF, f ≈ 1553 Hz. Select C and input R pairs to 0.5%. Each inverted axis feeds 4 MΩ for startup. Its buffered sixth feeds a bipolar limiter through 51 kΩ. Retain <5% THD on both axes. The reciprocal pitch slope is about 0.199 V/octave at 25 °C and varies with absolute temperature. With t in volts clipped to 0…5, line = SIN/2 + (COS−SIN)t/10. TURN = 2 line × [1 + 6.1 t(5−t)/100]. At endpoints the other basis vanishes ideally. At quarter travel the radius is 1.017. Reject offsets that stop the loop at the low end.

| Condition | Response |
| --- | --- |
| Timing | Continuous oscillator. Keep combined FREQ + PITCH + TUNE/10 between 2 and 5 V. MOVE is designed for ≤100 Hz. |
| Startup | Bring up both rails together. Discard the first second and wait for stable outputs. |
| Reset | Noise starts the loop. No phase reset. Check both axes build up within 250 ms and return after overload. |
| Simultaneous | MOVE adds DEPTH × MOVE / 10 V to ANGLE before endpoint selection. Excess excursion dwells at the nearest basis. |
| Clipping | Angle clips at the quadrant limits. Excess pitch can collapse or distort the loop. |
| Inactive | At zero DEPTH the rotation stays manual. Both basis signals continue at either endpoint. |
| Failure | Amplitude movement can be mistaken for phase movement. Discard output on rail loss or a sustained short. |
| Recovery | Remove the offending patch and reduce levels. If state persists, discharge both rails and restart, then repeat the witness. |
| Impedance | Keep raw wipers on front. Keep timing capacitors, virtual grounds and any stored charge on engine. Cross only buffered signals, logic and the listed contact filters. |
| Depth with cable | Front and engine, 10 mm shoulder, 12 mm stack. About 53 mm including rear plug and cable by two-board precedent, allow 5 mm extra pending bend and engagement tests. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kFREQ | FREQ | continuous | live | Set free-running pitch before fine tune | 0…5 V, continuous | As set, clockwise increases | High impedance follower | — | kFREQ.panel |
| bTUNE | TUNE | centre click | secondary | Trim pitch above or below the centre note | ±5 V, zero at click | As set, clockwise increases | High impedance follower | — | bTUNE.panel |
| sANGLE | ANGLE | unipolar fader | live | Rotate from SIN toward COS | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sANGLE.panel |
| sDEPTH | DEPTH | unipolar fader | live | Scale the bipolar MOVE excursion | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDEPTH.panel |
| iPITCH | PITCH | input | patch | Add pitch before the oscillator | 0…2 V, nominal octave/V within combined range | 0 V | 1 MΩ | — | iPITCH.panel |
| iMOVE | MOVE | input | patch | Sweep the angle around its setting | ±5 V | 0 V | 1 MΩ | — | iMOVE.panel |
| oSIN | SIN | output | patch | First oscillator phase | ±5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oSIN.panel |
| oCOS | COS | output | patch | Second phase, leads SIN by a quarter cycle | ±5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oCOS.panel |
| oTURN | TURN | output | patch | Bow-corrected blend of the two phases | ±5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oTURN.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p032)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Midpoint radius | sqrt(0.5) × (1 + 6.1 × 0.625/10) | 0.97669 relative | Equal matched bases, 2.5 V angle and zero MOVE |
| Lamp ceiling | 2 × 2.31 | 4.62 mA | 5.01 V on 2.178 kΩ, rounded up |
| Reference load | 0.625s + 0.063k + 1.25b + 1 + 0 | 3.563 mA | s, k, b are track counts at −20%, 1 mA for networks plus 0.67 per bipolar offset trim |
| Dual rail allowance | 8 × 6 + 1 × 8 + 4 × 6 + 1 × 0.05 | 80.05 mA | In order of fitted types only. OPA4197IPWR, SSI2164S-TU, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.2 per comparator pair + 0.54 per toggle + 5 per source IC on 5V | 11.2 mA | Quiescent allowance, logic, CREF, collector pulls, contacts and source. Verify transient loads |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 105.56 mW | Ignore filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference load + 1.2 + comparator packages + 8 | 109.633 mA | Continuous proposal including 8 mA signal and output allowance |
| Negative rail | dual + 7 per negative regulator + 5 per SSI2130 + 10 + 0 | 90.05 mA | Includes inverted reference loads and signal returns |

## Rejection test

Amplitude movement can be mistaken for phase movement.

Sweep combined pitch from 2 to 5 V in octave steps. At each, scope basis phase and RMS TURN at both limits and halfway.

Pass if the following holds. 90° ±5° between bases, midpoint within 1 dB of endpoints and no loss of oscillation.

## Package audit

155 proposed instances across 122 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kFREQ unity wiper buffer · 7/6/5 hands/bTUNE unity wiper buffer · 8/9/10 hands/sANGLE plus wiper, minus E, drive B · 14/13/12 hands/sDEPTH plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iPITCH sense follower, local feedback · 7/6/5 hands/iMOVE sense follower, local feedback · 8/9/10 send/oSIN plus audio, unity feedback before limit · 14/13/12 send/oCOS plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oTURN plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsamp1 | 1/2/3 ANGLE from + ANGLE wiper and − ANGLE unity feedback · 7/6/5 DEPTH from + DEPTH wiper and − DEPTH unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 speed from + GND and − speed virtual ground · 7/6/5 SIN from + GND and − SIN summing node · 8/9/10 negSIN from + GND and − negSIN virtual ground · 14/13/12 SINsixth from + SINsixth tap and − SINsixth unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 COS from + GND and − COS summing node · 7/6/5 negCOS from + GND and − negCOS virtual ground · 8/9/10 COSsixth from + COSsixth tap and − COSsixth unity feedback · 14/13/12 floor from + floor tap and − floor unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 t from + t tap and − t unity feedback · 7/6/5 halfSin from + halfSin tap and − halfSin unity feedback · 8/9/10 curve from + bow and − curve feedback divider · 14/13/12 TURN from + bulged and − TURN feedback divider | — | pathamp3VCC, pathamp3VEE |
| pathquad1 | 2/3/4 SIN current input, VC speed, current into SIN summing node · 7/6/5 COS current input, VC speed, current into COS summing node | 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad1VCC, pathquad1VEE |
| pathmul1 | product position = (DEPTH − GND) × (MOVE − GND) / 10 V + ANGLE | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product line = (COS − SIN) × (t − GND) / 10 V + halfSin | — | pathmul2VCC, pathmul2VEE |
| pathmul3 | product bow = (t − GND) × (+REF − t) / 10 V + GND | — | pathmul3VCC, pathmul3VEE |
| pathmul4 | product bulged = (line − GND) × (curve − GND) / 10 V + line | — | pathmul4VCC, pathmul4VEE |
| pathcmp1 | 1/2/3 under open collector, + offset and − sense · 7/6/5 over open collector, + sense and − +REF | — | pathcmp1VCC |
| timenand1 | 1/2/3 notunder = NAND(under, under) · 4/5/6 notover = NAND(over, over) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand15V |
| pathmux1 | 3/1/2 floor low branch through switch high on notunder to floor tap · 14/16/15 floor high branch through switch high on under to floor tap · 11/9/10 t low branch through switch high on notover to t tap · 6/8/7 t high branch through switch high on over to t tap | — | pathmux1VCC, pathmux1VEE |
