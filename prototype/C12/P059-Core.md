# P059-Core · Landing Vibrato

Hold a pitch with FAST above SLOW. Bring in a broader, slower vibrato after the attack.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p059) · [Proposed parts](P059-Core-bom.md) · [Expanded CSV](P059-Core.csv)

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
  path -->|"wave endpoints, wait and progress comparators · 0/5 V thresholds"| time
  time -->|"wave direction, note and progress enables · logic enable"| path
  hands -->|"FAST, SLOW, GND, OPEN, WAIT, DEPTH, SKEW · buffered setting"| path
  hands -->|"GATE, GND · 0/5 V"| time
  hands -->|"TIME, GND · DC voltage"| path
  path -->|"VIB, RAMP, GND · slow CV"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Furnish protected rails, local logic and references | Shrouded header, diodes, PTCs, reservoirs, 5 V regulator and buffered reference pair | 29 |
| hands | Condition FAST, SLOW, OPEN, WAIT, DEPTH, SKEW, GATE, TIME | Wiper followers, red current meters, gate threshold and contact filters where fitted | 46 |
| path | Interpolate vibrato speed and control the pitch span | Free triangle, switched linear ramp stores, differential multiplier and exponential VCA | 156 |
| time | Qualify wave direction, note and progress enables | Power-on RC and Schmitt logic and direction latch | 13 |
| send | Drive VIB, RAMP | Tip feedback for DC, local feedback for pulses and levels | 9 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, CREF, +REF |
| mate6 | mate6.plug ↔ mate6.socket | -REF, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | FAST, SLOW, GND |
| mate15 | mate15.plug ↔ mate15.socket | OPEN, WAIT, GND |
| mate18 | mate18.plug ↔ mate18.socket | DEPTH, SKEW, GND |
| mate21 | mate21.plug ↔ mate21.socket | GATE, GND, NC |
| mate23 | mate23.plug ↔ mate23.socket | TIME, GND, NC |
| mate25 | mate25.plug ↔ mate25.socket | VIB, RAMP, GND |

## Playing states

A falling control current lengthens each transition. The speed weight moves from FAST to SLOW. Depth progress reduces the VCA attenuation, then the output gate selects sound or silence. The gate starts WAIT and its fall resets both progress paths. OPEN sets their common duration.

| Condition | Response |
| --- | --- |
| Timing | Stable gate levels ≥20 ms allow ramp discharge. A waiting comparator launches progress after the adjustable delay. Oscillator phase runs continuously. |
| Startup | Ramp both rails together. Hold controls steady through the 100 ms RC start. Allow one second before the first event. |
| Reset | Startup clears wave and ramp memories. Start with GATE low. End an active window to discharge its ramps. |
| Simultaneous | TIME adds to WAIT. SKEW changes unequal slopes independently of the transition. The gate starts WAIT and its fall resets both progress paths. OPEN sets their common duration. |
| Clipping | Progress stops near the upper reference. If transfer error drives an endpoint out of range, narrow the speed spread and retrigger. |
| Inactive | Outside the note window a switch selects ground at VIB. RAMP decays to zero when the start condition clears. In release mode after expiry it retains progress until a new note. The oscillator returns to FAST. |
| Failure | VCA feedthrough or instantaneous gating can shift pitch. Discard output on rail loss. |
| Recovery | Remove external drive or short. Reapply reset where present, otherwise discharge rails and restart. Repeat the rejection test. |
| Impedance | Wipers and contact filters stay on front. Guard memory and virtual grounds locally on engine. Cross buffered signals and gate levels only. |
| Depth with cable | Two boards, 10 mm shoulder and 12 mm posts. Estimate 53 mm including plug and bend by analogy. Reserve another 5 mm pending mated cable tests. |

## Panel interface

The printed legend is the ID without its role prefix. Toggle order is open then grounded. Swap track ends for inverted faders and retain B positive, E negative, L isolated.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sFAST | FAST | unipolar fader | live | Initial speed | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsFAST |
| sSLOW | SLOW | unipolar fader | live | Final speed | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsSLOW |
| sOPEN | OPEN | unipolar fader | live | Lengthen the common transition | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsOPEN |
| sWAIT | WAIT | unipolar fader | live | Delay before the transition | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsWAIT |
| kDEPTH | DEPTH | continuous | live | Increase final vibrato span | 0…5 V, continuous | As set, clockwise increases | Wiper into high impedance buffer | — | partkDEPTH |
| bSKEW | SKEW | centre click | secondary | Bias rising versus falling slope | ±5 V, click at zero | As set, clockwise increases | Wiper into high impedance buffer | — | partbSKEW |
| iGATE | GATE | input | patch | Define the note | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ sense | — | iGATE.panel |
| iTIME | TIME | input | patch | Add to the waiting threshold | 0…5 V | 0 V | 1 MΩ | — | iTIME.panel |
| oVIB | VIB | output | patch | Pitch modulation | ±0.25 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oVIB.panel |
| oRAMP | RAMP | output | patch | Depth progress | 0…5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oRAMP.panel |

## Separate finishing items

| Item | Count | Associated keys |
| --- | --- | --- |
| Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 | kDEPTH, bSKEW |
| Black jack nuts | 2 | iGATE, iTIME |
| Red jack nuts | 2 | oVIB, oRAMP |
| Silver 6 × 9 × 0.5 mm washers | 4 | iGATE, iTIME, oVIB, oRAMP |
| Grounded 3U panel, selected alternative only | 1 | Whole instrument |
| 12 mm M3 loose stack posts | 4 | Whole instrument |
| M3 stack fasteners | 8 | Whole instrument |
| Rack fasteners, two diagonal | 2 | Whole instrument |
| Keyed rack power ribbon | 1 | Whole instrument |

## Calculated limits

[Review calculations and rejection limits](review.md#p059)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Common transition time | 0.2 × 4.9 / (5 − 2.5 × 5/6) | 0.336 s | OPEN at 2.5 V after WAIT |
| Lamp ceiling | 4 × 2.31 | 9.24 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference load | 0.63s + 0.064k + 1.26b + 0.2 | 4.044 mA | −20% track screen, inverter and two local followers. Trim tracks load hi and lo |
| Dual rail allowance | 2 × 6 + 10 × 1 + 1 × 8 + 1 × 5 + 2 × 6 + 3 × 0.05 | 47.15 mA | Per package, in order. OPA4197IPWR, OPA4196ID, SSI2164S-TU, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.13 × 1 + 0.54 × 4 | 13.29 mA | Quiescent, logic plus threshold divider, 4.7 kΩ gates, 10 kΩ collector pulls and contacts |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 118.727 mW | Ignoring filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference + 1.2 + comparator packages + 10 | 87.924 mA | 1 mA per comparator pair, reference idle and 10 mA signal reserve including trims, bias, loads |
| Negative rail | dual + 12 | 59.15 mA | Signal reserve and inverted reference. Fault currents separate |

## Rejection test

VCA feedthrough or instantaneous gating can shift pitch.

Record the first and final three cycles of a 5 s gate with 4 V FAST, 1 V SLOW and full DEPTH. Repeat at zero depth.

Pass if the following holds. Period and peak span both grow by ≥1.5× at full depth. With gate low, |VIB| falls below 2 mV after 5 ms.

## Package audit

253 proposed instances across 227 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iGATE plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| pool.front.amp.1 | 1/2/3 hands/iTIME sense follower, local feedback · 7/6/5 send/oVIB plus CV, split feedback at tip and driver · 8/9/10 send/oRAMP plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| handsamp1 | 1/2/3 FAST B from + FAST wiper and − FAST E · 7/6/5 FAST from + FAST wiper and − FAST unity feedback · 8/9/10 SLOW B from + SLOW wiper and − SLOW E · 14/13/12 SLOW from + SLOW wiper and − SLOW unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 OPEN B from + OPEN wiper and − OPEN E · 7/6/5 OPEN from + OPEN wiper and − OPEN unity feedback · 8/9/10 WAIT B from + WAIT wiper and − WAIT E · 14/13/12 WAIT from + WAIT wiper and − WAIT unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 DEPTH from + DEPTH wiper and − DEPTH unity feedback · 7/6/5 SKEW from + SKEW wiper and − SKEW unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp3VCC, handsamp3VEE |
| pathamp1 | 1/2/3 hi from + +REF and − hi unity feedback · 7/6/5 lo from + −REF and − lo unity feedback · 8/9/10 bottom from + bottom tap and − bottom unity feedback · 14/13/12 top from + top tap and − top unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 delayDial from + delayDial tap and − delayDial unity feedback · 7/6/5 startLevelMinus from + GND and − startLevelMinus virtual ground · 8/9/10 startLevel from + GND and − startLevel virtual ground · 14/13/12 waitLevel from + GND and − waitLevel VG | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 OPENportion from + OPENportion tap and − OPENportion unity feedback · 7/6/5 OPENdriveMinus from + GND and − OPENdriveMinus virtual ground · 8/9/10 OPENdrive from + GND and − OPENdrive virtual ground · 14/13/12 RAMP from + GND and − RAMP VG | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 minusWeight from + GND and − minusWeight virtual ground · 7/6/5 oscBiasHalf from + oscBiasHalf tap and − oscBiasHalf unity feedback · 8/9/10 oscBiasMinus from + GND and − oscBiasMinus virtual ground · 14/13/12 oscBias from + GND and − oscBias virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 wave from + GND and − wave VG · 7/6/5 directionV from + directionV tap and − directionV unity feedback · 8/9/10 asymMinus from + GND and − asymMinus virtual ground · 14/13/12 asym from + GND and − asym virtual ground | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 centre from + centre tap and − centre unity feedback · 7/6/5 centred from + GND and − centred virtual ground · 8/9/10 centreNeg from + GND and − centreNeg virtual ground · 14/13/12 atten from + GND and − atten virtual ground | — | pathamp6VCC, pathamp6VEE |
| pathamp7 | 1/2/3 mod from + GND and − mod VG · 7/6/5 VIB from + VIB tap and − VIB unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp7VCC, pathamp7VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 N4 = NAND(RUN, GATE) · 12/13/11 notN4 = NAND(N4, N4) | — | timenand15V |
| timenand2 | 1/2/3 notwaitLevelFull = NAND(waitLevelFull, waitLevelFull) · 4/5/6 N7 = NAND(notN4, notwaitLevelFull) · 9/10/8 notN7 = NAND(N7, N7) · 12/13/11 N9 = NAND(notN4, waitLevelFull) | — | timenand25V |
| timenand3 | 1/2/3 notN9 = NAND(N9, N9) · 4/5/6 notRAMPFull = NAND(RAMPFull, RAMPFull) · 9/10/8 N12 = NAND(notN9, notRAMPFull) · 12/13/11 notN12 = NAND(N12, N12) | — | timenand35V |
| timenand4 | 1/2/3 N14 = NAND(waveHigh, RUN) · 4/5/6 N16 = NAND(waveLow, RUN) · 9/10/8 N18 = NAND(N16, RUN) · 12/13/11 waveDown = NAND(N14, notwaveDown) | — | timenand45V |
| timenand5 | 1/2/3 notN18 = NAND(N18, N18) · 4/5/6 notwaveDown = NAND(notN18, waveDown) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand55V |
| pathmux1 | 3/1/2 waitLevelclear switch through switch high on N4 to waitLevel VG · 14/16/15 waitLeveldrive switch through switch high on notN7 to waitLevel VG · 11/9/10 RAMPclear switch through switch high on N9 to RAMP VG · 6/8/7 RAMPdrive switch through switch high on notN12 to RAMP VG | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 waveclear switch through switch high on STOP to wave VG · 14/16/15 directionV low branch through switch high on notwaveDown to directionV tap · 11/9/10 directionV high branch through switch high on waveDown to directionV tap · 6/8/7 osc current through switch high on RUN to wave VG | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 osc current through switch high on STOP to GND · 14/16/15 VIB low branch through switch high on N4 to VIB tap · 11/9/10 VIB high branch through switch high on notN4 to VIB tap | 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathcmp1 | 1/2/3 waitLevelFull open collector, + waitLevelFullP and − waitLevelFullM · 7/6/5 RAMPFull open collector, + RAMPFullP and − RAMPFullM | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 waveHigh open collector, + waveHighP and − waveHighM · 7/6/5 waveLow open collector, + waveLowP and − waveLowM | — | pathcmp2VCC |
| pathmul1 | product rateNow = (SLOW − FAST) × (RAMP − minusWeight) / 10 V + FAST | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product depthV = (RAMP − GND) × (DEPTH − GND) / 10 V + GND | — | pathmul2VCC, pathmul2VEE |
| pathota1 | 1/2/3/4/5/7/8 osc IABC, diode open, osc plus and minus, osc current, buffer in ground and out open | 16/15/14/13/12/10/9 IABC to VEE, diode open, both inputs, current output and buffer input grounded, buffer output open | pathota1VCC, pathota1VEE |
| pathquad1 | 2/3/4 gainCell current input, VC atten, current into mod VG | 7/6/5 All three pins grounded · 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad1VCC, pathquad1VEE |
