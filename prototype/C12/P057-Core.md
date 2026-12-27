# P057-Core · Spring Return

Strike TRIG with PUSH grounded and listen to the bend settle. Introduce a slow PUSH and turn FORCE through zero.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p057) · [Proposed parts](P057-Core-bom.md) · [Expanded CSV](P057-Core.csv)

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
  time -->|"RUN, STOP and strike · logic enable"| path
  hands -->|"KICK, RATE, GND, DAMP, DRAG, FORCE · buffered setting"| path
  hands -->|"TRIG, GND · 0/5 V"| time
  hands -->|"PUSH, GND · DC voltage"| path
  path -->|"POS, VEL, GND · slow CV"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Furnish protected rails, local logic and references | Shrouded header, diodes, PTCs, reservoirs, 5 V regulator and buffered reference pair | 28 |
| hands | Condition KICK, RATE, DAMP, DRAG, FORCE, TRIG, PUSH | Wiper followers, red current meters, gate threshold and contact filters where fitted | 40 |
| path | Convert a kick and continuous push into displacement and velocity | Two matched OTA stores, weighted acceleration summer, diode drag and excursion knees | 94 |
| time | Qualify RUN, STOP and strike | Power-on RC and Schmitt logic and monostable impulse | 11 |
| send | Drive POS, VEL | Tip feedback for DC, local feedback for pulses and levels | 9 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, CREF, +REF |
| mate6 | mate6.plug ↔ mate6.socket | -REF, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | KICK, RATE, GND |
| mate14 | mate14.plug ↔ mate14.socket | DAMP, DRAG, GND |
| mate17 | mate17.plug ↔ mate17.socket | FORCE, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | TRIG, GND, NC |
| mate21 | mate21.plug ↔ mate21.socket | PUSH, GND, NC |
| mate23 | mate23.plug ↔ mate23.socket | POS, VEL, GND |

## Playing states

Velocity advances position. Position pulls velocity back. DAMP multiplies all velocity and DRAG multiplies the portion above a diode drop. KICK charges velocity directly. No external hold. A new strike adds velocity to the present motion.

| Condition | Response |
| --- | --- |
| Timing | Rising TRIG launches a nominal 262 µs impulse. Use ≥1 ms high and ≥20 ms between edges. Ignore new strikes during the one-shot. |
| Startup | Ramp both rails together. Hold controls steady through the 100 ms RC start. Allow one second before the first event. |
| Reset | Power clear zeros both states and clears the impulse timer. Start with TRIG low. |
| Simultaneous | PUSH and the kick add. FORCE signs only PUSH. Proportional and excess-speed losses operate together. No external hold. A new strike adds velocity to the present motion. |
| Clipping | Junction returns soften excursions above about 6 V. Reduce KICK and PUSH if the acceleration summer saturates. |
| Inactive | With FORCE centred there is no intended external acceleration. Damping decays both outputs toward rest. |
| Failure | Offset and weak damping can hide the return to tune. Discard output on rail loss. |
| Recovery | Remove external drive or short. Reapply reset where present, otherwise discharge rails and restart. Repeat the rejection test. |
| Impedance | Wipers and contact filters stay on front. Guard memory and virtual grounds locally on engine. Cross buffered signals and gate levels only. |
| Depth with cable | Two boards, 10 mm shoulder and 12 mm posts. Estimate 53 mm including plug and bend by analogy. Reserve another 5 mm pending mated cable tests. |

## Panel interface

The printed legend is the ID without its role prefix. Toggle order is open then grounded. Swap track ends for inverted faders and retain B positive, E negative, L isolated.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sKICK | KICK | unipolar fader | live | Set velocity injected on each strike | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsKICK |
| sRATE | RATE | unipolar fader | live | Set spring frequency | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsRATE |
| sDAMP | DAMP | unipolar fader | live | Increase proportional loss | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsDAMP |
| kDRAG | DRAG | continuous | secondary | Increase loss above the velocity knee | 0…5 V, continuous | As set, clockwise increases | Wiper into high impedance buffer | — | partkDRAG |
| bFORCE | FORCE | centre click | live | Scale and invert PUSH about zero | ±5 V, click at zero | As set, clockwise increases | Wiper into high impedance buffer | — | partbFORCE |
| iTRIG | TRIG | input | patch | Strike on the rising edge | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ sense | — | iTRIG.panel |
| iPUSH | PUSH | input | patch | Continuous signed force input | ±5 V | 0 V | 1 MΩ | — | iPUSH.panel |
| oPOS | POS | output | patch | Spring displacement | ±5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oPOS.panel |
| oVEL | VEL | output | patch | Signed velocity state | ±5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oVEL.panel |

## Separate finishing items

| Item | Count | Associated keys |
| --- | --- | --- |
| Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 | kDRAG, bFORCE |
| Black jack nuts | 2 | iTRIG, iPUSH |
| Red jack nuts | 2 | oPOS, oVEL |
| Silver 6 × 9 × 0.5 mm washers | 4 | iTRIG, iPUSH, oPOS, oVEL |
| Grounded 3U panel, selected alternative only | 1 | Whole instrument |
| 12 mm M3 loose stack posts | 4 | Whole instrument |
| M3 stack fasteners | 8 | Whole instrument |
| Rack fasteners, two diagonal | 2 | Whole instrument |
| Keyed rack power ribbon | 1 | Whole instrument |

## Calculated limits

[Review calculations and rejection limits](review.md#p057)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Successive peak ratio | exp(−π × 0.35 / √(1−0.175²)) | 0.327328 ratio | Linear loss only, small signal |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference load | 0.63s + 0.064k + 1.26b + 0.2 | 3.414 mA | −20% track screen, inverter and two local followers. Trim tracks load hi and lo |
| Dual rail allowance | 3 × 6 + 5 × 1 + 1 × 5 + 3 × 6 + 2 × 0.05 | 46.1 mA | Per package, in order. OPA4197IPWR, OPA4196ID, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.13 × 1 + 0.54 × 0 | 11.13 mA | Quiescent, logic plus threshold divider, 4.7 kΩ gates, 10 kΩ collector pulls and contacts |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 105.119 mW | Ignoring filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference + 1.2 + comparator packages + 10 | 79.774 mA | 1 mA per comparator pair, reference idle and 10 mA signal reserve including trims, bias, loads |
| Negative rail | dual + 12 | 58.1 mA | Signal reserve and inverted reference. Fault currents separate |

## Rejection test

Offset and weak damping can hide the return to tune.

Test minimum, half and full DAMP with DRAG at zero. At half measure three successive positive peaks and the velocity zeros.

Pass if the following holds. Successive same-sign peaks decay. At the marked half setting their ratio is 0.2…0.5 with VEL within 0.1 V of zero at each turn.

## Package audit

182 proposed instances across 156 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| pool.front.amp.1 | 1/2/3 hands/iPUSH sense follower, local feedback · 7/6/5 send/oPOS plus CV, split feedback at tip and driver · 8/9/10 send/oVEL plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| handsamp1 | 1/2/3 KICK B from + KICK wiper and − KICK E · 7/6/5 KICK from + KICK wiper and − KICK unity feedback · 8/9/10 RATE B from + RATE wiper and − RATE E · 14/13/12 RATE from + RATE wiper and − RATE unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 DAMP B from + DAMP wiper and − DAMP E · 7/6/5 DAMP from + DAMP wiper and − DAMP unity feedback · 8/9/10 DRAG from + DRAG wiper and − DRAG unity feedback · 14/13/12 FORCE from + FORCE wiper and − FORCE unity feedback | — | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 hi from + +REF and − hi unity feedback · 7/6/5 lo from + −REF and − lo unity feedback · 8/9/10 springBiasHalf from + springBiasHalf tap and − springBiasHalf unity feedback · 14/13/12 springBiasMinus from + GND and − springBiasMinus virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 springBias from + GND and − springBias virtual ground · 7/6/5 kickMinus from + GND and − kickMinus virtual ground · 8/9/10 fastOnly from + fast node and − fastOnly unity feedback · 14/13/12 opposing from + GND and − opposing virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 accelInMinus from + GND and − accelInMinus virtual ground · 7/6/5 accelIn from + GND and − accelIn virtual ground · 8/9/10 negV from + GND and − negV virtual ground · 14/13/12 POS from + GND and − POS VG | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 VEL from + GND and − VEL VG · 7/6/5 POSlimitTap from + POSlimitTap tap and − POSlimitTap unity feedback · 8/9/10 VELlimitTap from + VELlimitTap tap and − VELlimitTap unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 N4 = NAND(TRIG, TRIG) · 12/13/11 hitEdge = NAND(N4, N4) | — | timenand15V |
| timenand2 | 1/2/3 N6 = NAND(RUN, strike) · 4/5/6 notN6 = NAND(N6, N6) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand25V |
| timetime1 | 13/1/2/3/14/15 strike on hitEdge rise at B, A low, /CLR RUN, inverse notstrike | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathmul1 | product pushTerm = (PUSH − GND) × (FORCE − GND) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product linearLoss = (VEL − GND) × (DAMP − GND) / 10 V + GND | — | pathmul2VCC, pathmul2VEE |
| pathmul3 | product fastLoss = (fastOnly − GND) × (DRAG − GND) / 10 V + GND | — | pathmul3VCC, pathmul3VEE |
| pathmux1 | 3/1/2 POSclear switch through switch high on STOP to POS VG · 14/16/15 VELclear switch through switch high on STOP to VEL VG · 11/9/10 position current through switch high on RUN to POS VG · 6/8/7 position current through switch high on STOP to GND | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 velocity current through switch high on RUN to VEL VG · 14/16/15 velocity current through switch high on STOP to GND · 11/9/10 kick switch through switch high on notN6 to VEL VG | 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathota1 | 1/2/3/4/5/7/8 position IABC, diode open, position plus and minus, position current, buffer in ground and out open · 16/15/14/13/12/10/9 velocity IABC, diode open, velocity plus and minus, velocity current, buffer in ground and out open | — | pathota1VCC, pathota1VEE |
