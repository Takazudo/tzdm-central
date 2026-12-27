# P005-Core · Voltage Landmarks

Use a triangular LFO to address five fixed colours. Jump from the bottom to the top.

**Physical hold · hardware tests NOT RUN.** Calculated proposal for either panel option. [Engineering limits and sources](engineering.md) · [Expanded list](P005-Core.csv) · [Population table](P005-Core-bom.md)

## Playing states

Compare X = SCAN + SHIFT/5 with 1, 2, 3 and 4 V. A high comparison lowers its own release point by 0.051 × HYST volts. OR the bit mismatches and start wait on a rise. At wait end latch all bits and a changed flag. Blank switches during wait, then delay enable for ~10 µs and pulse only if changed. Decode the count plus one. Same level in two bands still gives STEP.

| Condition | Response |
| --- | --- |
| Timing | Admit changes ≥5 ms apart. Group threshold crossings within 200 µs. Capture at about 262 µs and strobe STEP for about 700 µs. |
| Startup | Reset registers low, inhibit selectors until RUN. Start with BAND1. Initial nonzero address may pulse on acquisition. |
| Reset | No reset jack. Power cycle with POR fully discharged and allow reference settling. |
| Simultaneous | A direct jump counts once after settling. Near the sampling aperture either adjacent code may win. TOP follows Q4, independent of fader values. |
| Clipping | X outside the ladder selects the nearest outer band. Excessive drive can violate comparator common mode. |
| Inactive | Empty inputs ground through TN. Inactive pulses stay low. Without a band update the chosen fader remains live. |
| Failure | Discard output during missing rails, reset, invalid timing or short. Watch for this failure. A fast sweep rings the detector four times or a slow one chatters. |
| Recovery | Remove fault, power down until reservoirs discharge, reapply both rails and wait ≥0.5 s before the stated reset and test. |
| Impedance | Keep raw wipers on front and storage, timing and virtual grounds on engine. Cross only the listed signals. Use short paired returns. Verify the rheostat and filtered switch crossings where fitted. |
| Depth with cable | Two boards, nominal 10 mm panel offset and 12 mm stack. Allow about 53 mm including cable, reserve another 5 mm pending engagement and bend trials. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  time["engine · time · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V · supply"| path
  rack -->|"VCC, GND, 5V · supply"| time
  rack -->|"VCC, VEE, GND, 5V, CREF · supply"| hands
  hands -->|"+REF · reference"| path
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"BAND1, BAND2, BAND3, BAND4, BAND5, HYST, SHIFT, SCAN · control or CV"| path
  path -->|"CV · analog CV"| send
  time -->|"STEP, TOP · logic"| send
  path -->|"T1…4 thermometer · 5 V"| time
  time -->|"feedback complements, band enables · 5 V"| path
```

| Block | Purpose | Topology | Physical obligations |
| --- | --- | --- | --- |
| rack | Protect rack and establish thresholds | Shrouded bus, series diodes and PTCs, linear regulator and filter | 16 |
| hands | Read BAND1, BAND2, BAND3, BAND4, BAND5, HYST, SHIFT, SCAN | Switched jacks, lamp feedback, divider tracks and the listed local exceptions | 44 |
| time | Capture an address after a settling interval | Schmitt gates, dual monostables and registered state where listed | 49 |
| path | Translate four live comparisons into one settled address | Reference ladder, switched hysteresis, thermometer memory and one-of-five selection | 86 |
| send | Drive CV, STEP, TOP | OPA4197 split feedback at each tip | 14 |

| Link | Mate ends | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate7 | mate7.plug ↔ mate7.socket | +REF, NC, NC |
| mate9 | mate9.plug ↔ mate9.socket | BAND1, BAND2, BAND3 |
| mate12 | mate12.plug ↔ mate12.socket | BAND4, BAND5, HYST |
| mate15 | mate15.plug ↔ mate15.socket | SHIFT, SCAN, NC |
| mate17 | mate17.plug ↔ mate17.socket | CV, NC, NC |
| mate18 | mate18.plug ↔ mate18.socket | STEP, TOP, NC |

## Playing surface

Keep every printed legend identical to its editable source label. Toggle meanings below run from open sense to grounded sense. Verify lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sBAND1 | BAND1 | unipolar fader | live | Set plateau 1 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sBAND1.panel |
| sBAND2 | BAND2 | unipolar fader | live | Set plateau 2 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sBAND2.panel |
| sBAND3 | BAND3 | unipolar fader | live | Set plateau 3 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sBAND3.panel |
| sBAND4 | BAND4 | unipolar fader | live | Set plateau 4 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sBAND4.panel |
| sBAND5 | BAND5 | unipolar fader | live | Set plateau 5 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sBAND5.panel |
| kHYST | HYST | continuous | secondary | Widen downward threshold separation | 0…255 mV | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | kHYST.panel |
| bSHIFT | SHIFT | centre click | live | Move scan voltage before comparison | −1…+1 V | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | bSHIFT.panel |
| iSCAN | SCAN | input | patch | Voltage compared to four thresholds | 0…5 V | 0 V | 1 MΩ nominal | — | iSCAN.panel |
| oCV | CV | output | patch | Addressed plateau | 0…5 V nominal | Track selected fader, BAND1 before first capture | ≥100 kΩ, 0…10 nF | — | oCV.panel |
| oSTEP | STEP | output | patch | Pulse on a new occupied band | 0/5 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oSTEP.panel |
| oTOP | TOP | output | patch | High in highest occupied band | 0/5 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oTOP.panel |

## Calculated limits

Five 51 kΩ 0.1% sections set 1 V spacing. Follower isolation avoids loading the ladder. SHIFT fraction is taken at the bottom of five 10 kΩ legs, then added using two inversions. With identical 51 kΩ signal and reference arms and a 1 MΩ injection leg, switching feedback from 0 to HYST changes threshold by at most 5.005 × 51.051/990 = 0.259 V. This leaves over 0.73 V even at 0.998 V band spacing, before offsets and noise. X = −1…6 V keeps the biased sense nodes near 1.95…5.5 V. Test the zero-hysteresis end for chatter. The 10 nF output memory bridges blanking with about 27 µV drift over 270 µs at 1 nA. Verify a single STEP even on skipped bands.

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Midpoint dead band | 2.5 × 51 / 1000 | 127.5 mV | Ideal feedback switch |
| Lamp ceiling | 5 × 2.31 | 11.55 mA | 5.01 V across 2.178 kΩ per LED, rounded up |
| Reference load | 5 × 0.625 + 1 × 0.063 + 0.1 + 1.25 + 1 | 5.538 mA | Worst tracks plus inverter and 1 mA network reserve. Include continuous knobs even if driven elsewhere |
| Regulator feed | 7 + 0 × 1.13 + 2.7 + 2 | 11.7 mA | Regulator overhead, gate and local pulls, 2 mA for CREF and switching |
| Positive rail | 36.2 + 11.55 + 5.538 + 1.2 + 11.7 + 0 + 0 + 2 + 6 | 74.188 mA | Amplifiers and switches, lamps, reference load and IQ, logic, CPU input, OTA, comparators, other loads. Continuous design allowances |
| Negative rail | 36.2 + 0 + 8 | 44.2 mA | Amplifiers and switches, OTA and return allowance |

## First experiment

A fast sweep rings the detector four times or a slow one chatters.

Set SHIFT to centre, HYST halfway. Sweep 0…5…0 V over 10 seconds. Jump 0 to 5 V in 20 µs.

Proposed pass condition. Four STEP pulses each way, TOP only in band five. One settled STEP on the jump.

## Package audit

209 fitted instances across 167 groups. Assembly confirmation remains open on every group. Exact primary documentation remains open for 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for each consequence and test.

| Package | Used sections | Parked sections | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sBAND1 plus wiper, minus E, drive B · 8/9/10 hands/sBAND2 plus wiper, minus E, drive B · 14/13/12 hands/sBAND3 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sBAND4 plus wiper, minus E, drive B · 7/6/5 hands/sBAND5 plus wiper, minus E, drive B · 8/9/10 hands/kHYST unity wiper buffer · 14/13/12 hands/bSHIFT unity wiper buffer | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/iSCAN sense follower, local feedback · 7/6/5 send/oCV plus CV, split feedback at tip and driver · 8/9/10 send/oSTEP plus CV, split feedback at tip and driver · 14/13/12 send/oTOP plus CV, split feedback at tip and driver | — | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notT1 = NAND(T1, T1) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(Q1, notT1) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 N7 = NAND(notQ1, T1) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(N5, N7) · 4/5/6 notT2 = NAND(T2, T2) · 9/10/8 N11 = NAND(Q2, notT2) · 12/13/11 notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(notQ2, T2) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 N15 = NAND(N11, N13) · 12/13/11 notT3 = NAND(T3, T3) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(Q3, notT3) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 N19 = NAND(notQ3, T3) · 12/13/11 notN19 = NAND(N19, N19) | — | timenand55V |
| timenand6 | 1/2/3 N21 = NAND(N17, N19) · 4/5/6 notT4 = NAND(T4, T4) · 9/10/8 N23 = NAND(Q4, notT4) · 12/13/11 notN23 = NAND(N23, N23) | — | timenand65V |
| timenand7 | 1/2/3 N25 = NAND(notQ4, T4) · 4/5/6 notN25 = NAND(N25, N25) · 9/10/8 N27 = NAND(N23, N25) · 12/13/11 notN9 = NAND(N9, N9) | — | timenand75V |
| timenand8 | 1/2/3 notN15 = NAND(N15, N15) · 4/5/6 N30 = NAND(notN9, notN15) · 9/10/8 notN30 = NAND(N30, N30) · 12/13/11 notN21 = NAND(N21, N21) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(notN30, notN21) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 notN27 = NAND(N27, N27) · 12/13/11 N36 = NAND(notN33, notN27) | — | timenand95V |
| timenand10 | 1/2/3 busy = NAND(notwait, notwait) · 4/5/6 take = NAND(busy, busy) · 9/10/8 notlateRC = NAND(lateRC, lateRC) · 12/13/11 late = NAND(notlateRC, notlateRC) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(late, changed) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 N43 = NAND(late, take) · 12/13/11 notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | 1/2/3 N45 = NAND(notN43, RUN) · 4/5/6 notN45 = NAND(N45, N45) · 9/10/8 N47 = NAND(notN45, notQ1) · 12/13/11 notN47 = NAND(N47, N47) | — | timenand125V |
| timenand13 | 1/2/3 N49 = NAND(Q1, notQ2) · 4/5/6 notN49 = NAND(N49, N49) · 9/10/8 N51 = NAND(notN45, notN49) · 12/13/11 notN51 = NAND(N51, N51) | — | timenand135V |
| timenand14 | 1/2/3 N53 = NAND(Q2, notQ3) · 4/5/6 notN53 = NAND(N53, N53) · 9/10/8 N55 = NAND(notN45, notN53) · 12/13/11 notN55 = NAND(N55, N55) | — | timenand145V |
| timenand15 | 1/2/3 N57 = NAND(Q3, notQ4) · 4/5/6 notN57 = NAND(N57, N57) · 9/10/8 N59 = NAND(notN45, notN57) · 12/13/11 notN59 = NAND(N59, N59) | — | timenand155V |
| timenand16 | 1/2/3 N61 = NAND(notN45, Q4) · 4/5/6 notN61 = NAND(N61, N61) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand165V |
| pathamp1 | 1/2/3 reverseX from + GND and − reverseX virtual ground · 7/6/5 offset from + S4 and − offset unity feedback · 8/9/10 X from + GND and − X virtual ground · 14/13/12 negOffset from + GND and − negOffset virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 threshold1 from + L1 and − threshold1 unity feedback · 7/6/5 threshold2 from + L2 and − threshold2 unity feedback · 8/9/10 threshold3 from + L3 and − threshold3 unity feedback · 14/13/12 threshold4 from + L4 and − threshold4 unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 CV from + CV memory and − CV unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
| pathmux1 | 3/1/2 Hdrive through switch high on T1 to feedback1 · 14/16/15 GND through switch high on notT1 to feedback1 · 11/9/10 Hdrive through switch high on T2 to feedback2 · 6/8/7 GND through switch high on notT2 to feedback2 | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 Hdrive through switch high on T3 to feedback3 · 14/16/15 GND through switch high on notT3 to feedback3 · 11/9/10 Hdrive through switch high on T4 to feedback4 · 6/8/7 GND through switch high on notT4 to feedback4 | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 feed1 through switch high on notN47 to selected bus · 14/16/15 feed2 through switch high on notN51 to selected bus · 11/9/10 feed3 through switch high on notN55 to selected bus · 6/8/7 feed4 through switch high on notN59 to selected bus | — | pathmux3VCC, pathmux3VEE |
| pathmux4 | 3/1/2 feed5 through switch high on notN61 to selected bus · 14/16/15 GND through switch high on STOP to selected bus | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux4VCC, pathmux4VEE |
| pathcmp1 | 1/2/3 T1 open collector, + plus1 and − minus1 · 7/6/5 T2 open collector, + plus2 and − minus2 | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 T3 open collector, + plus3 and − minus3 · 7/6/5 T4 open collector, + plus4 and − minus4 | — | pathcmp2VCC |
| timeff1 | 1/2/3/4/5/6 Q1 samples T1 on take rise. /CLR RUN, /PRE high, complement notQ1 · 13/12/11/10/9/8 Q2 samples T2 on take rise. /CLR RUN, /PRE high, complement notQ2 | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 Q3 samples T3 on take rise. /CLR RUN, /PRE high, complement notQ3 · 13/12/11/10/9/8 Q4 samples T4 on take rise. /CLR RUN, /PRE high, complement notQ4 | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 changed samples N36 on take rise. /CLR RUN, /PRE high, complement notchanged | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff35V |
| timetime1 | 13/1/2/3/14/15 wait on N36 rise at B, A low, /CLR RUN, inverse notwait · 5/9/10/11/6/7 STEP on notN41 rise at B, A low, /CLR RUN, inverse notSTEP | — | timetime15V |
