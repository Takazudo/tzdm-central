# P003-Core · Voltage Canon

Pass one 4 V accent along four voices. Ride the first and last weights against each other.

**Physical hold · hardware tests NOT RUN.** Calculated proposal for either panel option. [Engineering limits and sources](engineering.md) · [Expanded list](P003-Core.csv) · [Population table](P003-Core-bom.md)

## Playing states

Read IN and old Q1 through Q3 into M1…M4. Copy each M into its Q after dead time. Weight the four independent Q voltages with their tracks and take the arithmetic mean before LEVEL. Q4 leaves the chain at the following transfer.

| Condition | Response |
| --- | --- |
| Timing | ≤100 Hz. CLK high and low ≥1 ms. Keep IN stable from 50 µs before CLK through 0.4 ms after. Read 262 µs, dead time 7 µs, copy 262 µs nominal. Three rising-edge request registers isolate read, gap and copy from reset release. RUN low or acknowledged copy clears all three. |
| Startup | STOP clears all eight memories, phases and flags. |
| Reset | CLEAR aborts every phase. Hold ≥5 ms. Release with CLK high leaves all memories clear. Require low then a fresh rising CLK after release. |
| Simultaneous | Copy consumes the old Q values sampled together. Ignore clocks inside the transfer envelope. |
| Clipping | Use 0…5 V. Outside that contract the followers can saturate, and negative taps invalidate lamp metering. |
| Inactive | Empty inputs ground through TN. Inactive pulses stay low. Without CLK the analog stores drift. |
| Failure | Discard output during missing rails, reset, invalid timing or short. Watch for this failure. A storage cell reads its just-updated neighbour. |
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
  rack -->|"VCC, VEE, GND, 5V, +REF · supply"| path
  rack -->|"VCC, GND, 5V · supply"| time
  rack -->|"VCC, VEE, GND, 5V, CREF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"CLK, CLEAR · gate 5 V"| time
  hands -->|"TAP1, TAP2, TAP3, TAP4, LEVEL, IN · control or CV"| path
  path -->|"Q1, Q2, Q3, Q4, SUM · analog CV"| send
  path -->|"meanOut · pot drive"| hands
  send -->|"Q1…4 pre-driver branches · tap drive"| hands
  time -->|"read, copy, STOP · 5 V phases"| path
```

| Block | Purpose | Topology | Physical obligations |
| --- | --- | --- | --- |
| rack | Protect rack and establish thresholds | Shrouded bus, series diodes and PTCs, linear regulator and filter | 27 |
| hands | Read TAP1, TAP2, TAP3, TAP4, LEVEL, IN, CLK, CLEAR | Switched jacks, lamp feedback, divider tracks and the listed local exceptions | 49 |
| time | Make disjoint read and transfer windows | Schmitt gates, dual monostables and registered state where listed | 25 |
| path | Snapshot all four sources before replacing any destination | Guarded master and copy stores, equal conductance mix and variable master divider | 54 |
| send | Drive Q1, Q2, Q3, Q4, SUM | OPA4197 split feedback at each tip | 25 |

| Link | Mate ends | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate8 | mate8.plug ↔ mate8.socket | CLK, CLEAR, NC |
| mate10 | mate10.plug ↔ mate10.socket | TAP1, TAP2, TAP3 |
| mate13 | mate13.plug ↔ mate13.socket | TAP4, LEVEL, IN |
| mate16 | mate16.plug ↔ mate16.socket | Q1, Q2, Q3 |
| mate19 | mate19.plug ↔ mate19.socket | Q4, SUM, NC |
| mate21 | mate21.plug ↔ mate21.socket | meanOut, NC, NC |

## Playing surface

Keep every printed legend identical to its editable source label. Toggle meanings below run from open sense to grounded sense. Verify lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sTAP1 | TAP1 | unipolar fader | live | Weight the copy at Q1 | 0…1 | As set, upward increases | High impedance wiper follower | Integral red LED follows wiper voltage, dark near zero. L unused | partsTAP1 |
| sTAP2 | TAP2 | unipolar fader | live | Weight the copy at Q2 | 0…1 | As set, upward increases | High impedance wiper follower | Integral red LED follows wiper voltage, dark near zero. L unused | partsTAP2 |
| sTAP3 | TAP3 | unipolar fader | live | Weight the copy at Q3 | 0…1 | As set, upward increases | High impedance wiper follower | Integral red LED follows wiper voltage, dark near zero. L unused | partsTAP3 |
| sTAP4 | TAP4 | unipolar fader | live | Weight the copy at Q4 | 0…1 | As set, upward increases | High impedance wiper follower | Integral red LED follows wiper voltage, dark near zero. L unused | partsTAP4 |
| kLEVEL | LEVEL | continuous | secondary | Scale the four-way mean | 0…1 | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | partkLEVEL |
| iIN | IN | input | patch | Source for the first memory | 0…5 V | 0 V | 1 MΩ nominal | — | iIN.panel |
| iCLK | CLK | input | patch | Start one timed advance | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iCLK.panel |
| iCLEAR | CLEAR | input | patch | Discharge both banks, even during freeze | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iCLEAR.panel |
| oQ1 | Q1 | output | patch | Buffered memory 1 | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oQ1.panel |
| oQ2 | Q2 | output | patch | Buffered memory 2 | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oQ2.panel |
| oQ3 | Q3 | output | patch | Buffered memory 3 | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oQ3.panel |
| oQ4 | Q4 | output | patch | Buffered memory 4 | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oQ4.panel |
| oSUM | SUM | output | patch | Mean after tap weights and master level | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oSUM.panel |

## Calculated limits

[Fresh-edge sequence and recovery](engineering.md#fresh-edge-sequence)

Each basic 10 nF store is driven through 1 kΩ plus a switch, with the capacitor at D. For R≤1.36 kΩ and C≤10.5 nF, 0.1% acquisition needs 99 µs. Two phases with separate followers prevent charge division. The 7 µs nominal gap must exceed switch turn-off and logic skew. A 1 pC disturbance gives 0.1 mV. A 1 nA example gives 105.3 mV/s at 9.5 nF. Four 50 ms periods can cost 21.1 mV. This example excludes warm bias. Verify hold time again under freeze. Four 100 kΩ 0.1% paths into a follower have equal nominal weight and ≤0.16% relative weight error from resistors alone. LEVEL divides the buffered mean. Each Q drives one 10 kΩ track independently of its jack driver.

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Full-level sum | (4 + 0 + 0 + 0)/4 | 1 V | Lossless holds |
| Lamp ceiling | 4 × 2.31 | 9.24 mA | 5.01 V across 2.178 kΩ per LED, rounded up |
| Reference load | 0 × 0.625 + 1 × 0.063 + 0.1 + 0 + 1 | 1.163 mA | Worst tracks plus inverter and 1 mA network reserve. Include continuous knobs even if driven elsewhere |
| Regulator feed | 7 + 2 × 1.13 + 0.54 + 2 | 11.8 mA | Regulator overhead, gate and local pulls, 2 mA for CREF and switching |
| Positive rail | 54.2 + 9.24 + 1.163 + 1.2 + 11.8 + 0 + 0 + 1 + 6 | 84.603 mA | Amplifiers and switches, lamps, reference load and IQ, logic, CPU input, OTA, comparators, other loads. Continuous design allowances |
| Negative rail | 54.2 + 0 + 8 | 62.2 mA | Amplifiers and switches, OTA and return allowance |

## First experiment

A storage cell reads its just-updated neighbour.

Clear for 5 ms. At 20 Hz clock 4, 0, 0, 0 V with every weight and level high. Assert reset during each phase, drive CLK low then high under reset and release into high. Repeat with CLK held high from before reset.

Proposed pass condition. One occupied Q per edge in order. SUM 1 V ±50 mV after 3 ms. Check droop over the pause. No read, transfer, address change or output pulse until a fresh rising CLK. Then one complete cycle.

## Package audit

180 fitted instances across 135 groups. Assembly confirmation remains open on every group. Exact primary documentation remains open for 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for each consequence and test.

| Package | Used sections | Parked sections | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iIN sense follower, local feedback · 7/6/5 send/oQ1 plus CV, split feedback at tip and driver · 8/9/10 send/oQ2 plus CV, split feedback at tip and driver · 14/13/12 send/oQ3 plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oQ4 plus CV, split feedback at tip and driver · 7/6/5 send/oSUM plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iCLEAR plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 TAP1 B from + TAP1 wiper and − TAP1 E · 7/6/5 TAP1 from + TAP1 wiper and − TAP1 unity feedback · 8/9/10 TAP2 B from + TAP2 wiper and − TAP2 E · 14/13/12 TAP2 from + TAP2 wiper and − TAP2 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 TAP3 B from + TAP3 wiper and − TAP3 E · 7/6/5 TAP3 from + TAP3 wiper and − TAP3 unity feedback · 8/9/10 TAP4 B from + TAP4 wiper and − TAP4 E · 14/13/12 TAP4 from + TAP4 wiper and − TAP4 unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 LEVEL from + LEVEL wiper and − LEVEL unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp3VCC, handsamp3VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notCLEAR = NAND(CLEAR, CLEAR) · 9/10/8 STOP = NAND(POR, notCLEAR) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 clkLow = NAND(CLK, CLK) · 4/5/6 freshCLK = NAND(clkLow, clkLow) · 9/10/8 notackRC = NAND(ackRC, ackRC) · 12/13/11 blockRequests = NAND(RUN, notackRC) | — | timenand25V |
| timenand3 | 1/2/3 arm = NAND(blockRequests, blockRequests) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| timeff1 | 1/2/3/4/5/6 readRequest samples 5V on freshCLK rise. /CLR arm, /PRE high, complement notreadRequest · 13/12/11/10/9/8 gapRequest samples 5V on notread rise. /CLR arm, /PRE high, complement notgapRequest | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 copyRequest samples 5V on notgap rise. /CLR arm, /PRE high, complement notcopyRequest | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff25V |
| timetime1 | 13/1/2/3/14/15 read on readRequest rise at B, A low, /CLR RUN, inverse notread · 5/9/10/11/6/7 gap on gapRequest rise at B, A low, /CLR RUN, inverse notgap | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 copy on copyRequest rise at B, A low, /CLR RUN, inverse notcopy | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathmux1 | 3/1/2 M1 source through switch high on read to M1 memory · 14/16/15 M1 initial source through switch high on STOP to M1 memory · 11/9/10 Q1 source through switch high on copy to Q1 memory · 6/8/7 Q1 initial source through switch high on STOP to Q1 memory | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 M2 source through switch high on read to M2 memory · 14/16/15 M2 initial source through switch high on STOP to M2 memory · 11/9/10 Q2 source through switch high on copy to Q2 memory · 6/8/7 Q2 initial source through switch high on STOP to Q2 memory | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 M3 source through switch high on read to M3 memory · 14/16/15 M3 initial source through switch high on STOP to M3 memory · 11/9/10 Q3 source through switch high on copy to Q3 memory · 6/8/7 Q3 initial source through switch high on STOP to Q3 memory | — | pathmux3VCC, pathmux3VEE |
| pathmux4 | 3/1/2 M4 source through switch high on read to M4 memory · 14/16/15 M4 initial source through switch high on STOP to M4 memory · 11/9/10 Q4 source through switch high on copy to Q4 memory · 6/8/7 Q4 initial source through switch high on STOP to Q4 memory | — | pathmux4VCC, pathmux4VEE |
| pathamp1 | 1/2/3 M1 from + M1 memory and − M1 unity feedback · 7/6/5 Q1 from + Q1 memory and − Q1 unity feedback · 8/9/10 M2 from + M2 memory and − M2 unity feedback · 14/13/12 Q2 from + Q2 memory and − Q2 unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 M3 from + M3 memory and − M3 unity feedback · 7/6/5 Q3 from + Q3 memory and − Q3 unity feedback · 8/9/10 M4 from + M4 memory and − M4 unity feedback · 14/13/12 Q4 from + Q4 memory and − Q4 unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 meanOut from + mean and − meanOut unity feedback · 7/6/5 SUM from + LEVEL and − SUM unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
