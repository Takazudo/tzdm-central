# P056-Core · Rotating Ellipse

Patch X to cutoff and Y to fold. Pull WIDTH down without slowing the vertical sweep.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p056) · [Proposed parts](P056-Core-bom.md) · [Expanded CSV](P056-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  time["engine · time · logic"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF, -REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND 5V +REF -REF · supply"| path
  rack -->|"5V GND · supply"| time
  time -->|"RUN and STOP · logic enable"| path
  hands -->|"ROUND, LEAN, GND, RATE, WIDTH, HEIGHT · buffered setting"| path
  hands -->|"SPEED, GND · DC voltage"| path
  hands -->|"SYNC, GND · 0/5 V"| time
  path -->|"X, Y, GND · slow CV"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Furnish protected rails, local logic and references | Shrouded header, diodes, PTCs, reservoirs, 5 V regulator and buffered reference pair | 28 |
| hands | Condition ROUND, LEAN, RATE, WIDTH, HEIGHT, SPEED, SYNC | Wiper followers, red current meters, gate threshold and contact filters where fitted | 40 |
| path | Rotate two states, then shear and scale their readouts | Dual OTA into capacitive feedback, opposed junction loss and five product stages | 102 |
| time | Qualify RUN and STOP | Power-on RC and Schmitt logic with level reset | 5 |
| send | Drive X, Y | Tip feedback for DC, local feedback for pulses and levels | 9 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, CREF, +REF |
| mate6 | mate6.plug ↔ mate6.socket | -REF, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | ROUND, LEAN, GND |
| mate14 | mate14.plug ↔ mate14.socket | RATE, WIDTH, GND |
| mate17 | mate17.plug ↔ mate17.socket | HEIGHT, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | SPEED, GND, NC |
| mate21 | mate21.plug ↔ mate21.socket | SYNC, GND, NC |
| mate23 | mate23.plug ↔ mate23.socket | X, Y, GND |

## Playing states

Each virtual earth integrates an orthogonal drive. Slow positive feedback sustains motion. The scaled diode returns dissipate excess energy. ROUND softens before LEAN and the two radius products. SYNC release resumes forward rotation.

| Condition | Response |
| --- | --- |
| Timing | Continuous motion. Hold SYNC high for ≥10 ms. Allow one second of settling at each speed before judging amplitude. |
| Startup | Ramp both rails together. Hold controls steady through the 100 ms RC start. Allow one second before the first event. |
| Reset | SYNC or start inhibits rotation and growth, drives u near +5 V and returns v to zero. |
| Simultaneous | Reset wins over speed and direction. Both radius settings remain live. SYNC release resumes forward rotation. |
| Clipping | Combined negative speed can starve both OTAs. Return SPEED to zero and sync. Excess radial growth reaches the diode shunts. |
| Inactive | Zero WIDTH leaves both internal states and Y running. Zero HEIGHT does the converse. |
| Failure | At low bias the amplitude correction can dominate rotation. Discard output on rail loss. |
| Recovery | Remove external drive or short. Reapply reset where present, otherwise discharge rails and restart. Repeat the rejection test. |
| Impedance | Wipers and contact filters stay on front. Guard memory and virtual grounds locally on engine. Cross buffered signals and gate levels only. |
| Depth with cable | Two boards, 10 mm shoulder and 12 mm posts. Estimate 53 mm including plug and bend by analogy. Reserve another 5 mm pending mated cable tests. |

## Panel interface

The printed legend is the ID without its role prefix. Toggle order is open then grounded. Swap track ends for inverted faders and retain B positive, E negative, L isolated.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kROUND | ROUND | continuous | secondary | Blend the two soft knees into the orbit | 0…5 V, continuous | As set, clockwise increases | Wiper into high impedance buffer | — | partkROUND |
| bLEAN | LEAN | centre click | live | Shear Y from the unscaled horizontal state | ±5 V, click at zero | As set, clockwise increases | Wiper into high impedance buffer | — | partbLEAN |
| sRATE | RATE | unipolar fader | live | Set angular speed | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsRATE |
| sWIDTH | WIDTH | unipolar fader | live | Scale X independently | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsWIDTH |
| sHEIGHT | HEIGHT | unipolar fader | live | Scale the sheared Y | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsHEIGHT |
| iSPEED | SPEED | input | patch | Add to the common bias | ±2 V | 0 V | 1 MΩ | — | iSPEED.panel |
| iSYNC | SYNC | input | patch | Hold the orbit at positive X | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ sense | — | iSYNC.panel |
| oX | X | output | patch | Horizontal voltage | ±2 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oX.panel |
| oY | Y | output | patch | Vertical voltage | ±3 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oY.panel |

## Separate finishing items

| Item | Count | Associated keys |
| --- | --- | --- |
| Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 | kROUND, bLEAN |
| Black jack nuts | 2 | iSPEED, iSYNC |
| Red jack nuts | 2 | oX, oY |
| Silver 6 × 9 × 0.5 mm washers | 4 | iSPEED, iSYNC, oX, oY |
| Grounded 3U panel, selected alternative only | 1 | Whole instrument |
| 12 mm M3 loose stack posts | 4 | Whole instrument |
| M3 stack fasteners | 8 | Whole instrument |
| Rack fasteners, two diagonal | 2 | Whole instrument |
| Keyed rack power ribbon | 1 | Whole instrument |

## Calculated limits

[Review calculations and rejection limits](review.md#p056)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Horizontal sample | 4 × 2.5 / 10 | 1 V | u = 4 V, WIDTH half, rounding off |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference load | 0.63s + 0.064k + 1.26b + 0.2 | 3.414 mA | −20% track screen, inverter and two local followers. Trim tracks load hi and lo |
| Dual rail allowance | 3 × 6 + 5 × 1 + 1 × 5 + 5 × 6 + 3 × 0.05 | 58.15 mA | Per package, in order. OPA4197IPWR, OPA4196ID, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.13 × 1 + 0.54 × 0 | 11.13 mA | Quiescent, logic plus threshold divider, 4.7 kΩ gates, 10 kΩ collector pulls and contacts |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 105.119 mW | Ignoring filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference + 1.2 + comparator packages + 10 | 91.824 mA | 1 mA per comparator pair, reference idle and 10 mA signal reserve including trims, bias, loads |
| Negative rail | dual + 12 | 70.15 mA | Signal reserve and inverted reference. Fault currents separate |

## Rejection test

At low bias the amplitude correction can dominate rotation.

Centre LEAN, set ROUND low and record ten orbits at RATE 0, 2.5 and 5 V. Halve WIDTH at each speed.

Pass if the following holds. Axis ratio before scaling lies within 0.9…1.1, phase within 90° ±10° and Y span changes under 2%.

## Package audit

184 proposed instances across 158 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iSPEED sense follower, local feedback · 7/6/5 send/oX plus CV, split feedback at tip and driver · 8/9/10 send/oY plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iSYNC plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 ROUND from + ROUND wiper and − ROUND unity feedback · 7/6/5 LEAN from + LEAN wiper and − LEAN unity feedback · 8/9/10 RATE B from + RATE wiper and − RATE E · 14/13/12 RATE from + RATE wiper and − RATE unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 WIDTH B from + WIDTH wiper and − WIDTH E · 7/6/5 WIDTH from + WIDTH wiper and − WIDTH unity feedback · 8/9/10 HEIGHT B from + HEIGHT wiper and − HEIGHT E · 14/13/12 HEIGHT from + HEIGHT wiper and − HEIGHT unity feedback | — | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 hi from + +REF and − hi unity feedback · 7/6/5 lo from + −REF and − lo unity feedback · 8/9/10 speedBiasHalf from + speedBiasHalf tap and − speedBiasHalf unity feedback · 14/13/12 speedBiasMinus from + GND and − speedBiasMinus virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 speedBias from + GND and − speedBias virtual ground · 7/6/5 u from + GND and − u VG · 8/9/10 negu from + GND and − negu virtual ground · 14/13/12 usixth from + usixth tap and − usixth unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 usoft from + u soft and − usoft unity feedback · 7/6/5 v from + GND and − v VG · 8/9/10 negv from + GND and − negv virtual ground · 14/13/12 vsixth from + vsixth tap and − vsixth unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 vsoft from + v soft and − vsoft unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| timenand1 | 1/2/3 notSYNC = NAND(SYNC, SYNC) · 4/5/6 STOP = NAND(POR, notSYNC) · 9/10/8 RUN = NAND(STOP, STOP) | 12/13/11 Both inputs grounded, Y open | timenand15V |
| pathmux1 | 3/1/2 uclear switch through switch high on STOP to u VG · 14/16/15 useed switch through switch high on STOP to u VG · 11/9/10 u gain3 through switch high on RUN to u VG · 6/8/7 u current through switch high on RUN to u VG | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 u current through switch high on STOP to GND · 14/16/15 vclear switch through switch high on STOP to v VG · 11/9/10 v gain3 through switch high on RUN to v VG · 6/8/7 v current through switch high on RUN to v VG | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 v current through switch high on STOP to GND | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathota1 | 1/2/3/4/5/7/8 u IABC, diode open, u plus and minus, u current, buffer in ground and out open · 16/15/14/13/12/10/9 v IABC, diode open, v plus and minus, v current, buffer in ground and out open | — | pathota1VCC, pathota1VEE |
| pathmul1 | product utone = (usoft − u) × (ROUND − GND) / 10 V + u | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product vtone = (vsoft − v) × (ROUND − GND) / 10 V + v | — | pathmul2VCC, pathmul2VEE |
| pathmul3 | product shear = (utone − GND) × (LEAN − GND) / 10 V + vtone | — | pathmul3VCC, pathmul3VEE |
| pathmul4 | product X = (utone − GND) × (WIDTH − GND) / 10 V + GND | — | pathmul4VCC, pathmul4VEE |
| pathmul5 | product Y = (shear − GND) × (HEIGHT − GND) / 10 V + GND | — | pathmul5VCC, pathmul5VEE |
