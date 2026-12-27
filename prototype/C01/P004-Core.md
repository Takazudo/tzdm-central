# P004-Core · Interval Stair

Tilt the third interval until successive laps drift upward. Reverse at the ceiling.

**Physical hold · hardware tests NOT RUN.** Calculated proposal for either panel option. [Engineering limits and sources](engineering.md) · [Expanded list](P004-Core.csv) · [Population table](P004-Core-bom.md)

## Playing states

INC tracks run between −SPAN and SPAN. Add selected interval to CV, sample trial, choose the corresponding rail at ≤0 or ≥5 V, otherwise trial. At equality allow comparator uncertainty. EDGE tests each proposal including repeated outward steps. End copy advances CD4017. Q3 triggers a stretched reset to Q0. The next addition uses the actual clamped CV, never a hidden overrun.

| Condition | Response |
| --- | --- |
| Timing | ≤100 Hz, ≥1 ms high and low. Read 262 µs, gap 7 µs, copy 262 µs. EDGE and LAP about 700 µs each. Three rising-edge request registers isolate read, gap and copy from reset release. RUN low or acknowledged copy clears all three. |
| Startup | STOP loads HOME into both stores and holds the first interval selected. |
| Reset | RESET aborts all phases. Hold ≥5 ms to track HOME. Releasing into high CLK leaves HOME and interval one intact. Require low then a fresh CLK rise ≥1 ms after release. |
| Simultaneous | The third interval may fire EDGE and LAP together. Sample all continuous adjustments before copy. |
| Clipping | Trial overrange can saturate before the comparator. Store only the selected endpoint or in-range value. Allow overload recovery before the next read. |
| Inactive | Empty inputs ground through TN. Inactive pulses stay low. Without CLK the previous sum drifts. |
| Failure | Discard output during missing rails, reset, invalid timing or short. Watch for this failure. The stored state retains excess voltage beyond the rail. |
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
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"CLK, RESET · gate 5 V"| time
  hands -->|"HOME, SPAN, INC1, INC2, INC3 · control or CV"| path
  path -->|"CV · analog CV"| send
  time -->|"EDGE, LAP · logic"| send
  path -->|"negSpan · pot drive"| hands
  time -->|"read, copy, STOP · 5 V phases"| path
  path -->|"low, high · 5 V limit flags"| time
  time -->|"window · 5 V limit selection"| path
  time -->|"step1…3 · 5 V one-hot"| path
```

| Block | Purpose | Topology | Physical obligations |
| --- | --- | --- | --- |
| rack | Protect rack and establish thresholds | Shrouded bus, series diodes and PTCs, linear regulator and filter | 27 |
| hands | Read CLK, RESET, HOME, SPAN, INC1, INC2, INC3 | Switched jacks, lamp feedback, divider tracks and the listed local exceptions | 38 |
| time | Phase the accumulator and wrap the decoder | Schmitt gates, dual monostables and registered state where listed | 40 |
| path | Trial the addition and store only the bounded value | Three decoded selects, analog sum, two stores, biased window and switched endpoints | 51 |
| send | Drive CV, EDGE, LAP | OPA4197 split feedback at each tip | 17 |

| Link | Mate ends | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | CLK, RESET, NC |
| mate11 | mate11.plug ↔ mate11.socket | HOME, SPAN, INC1 |
| mate14 | mate14.plug ↔ mate14.socket | INC2, INC3, NC |
| mate16 | mate16.plug ↔ mate16.socket | CV, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | EDGE, LAP, NC |
| mate19 | mate19.plug ↔ mate19.socket | negSpan, NC, NC |

## Playing surface

Keep every printed legend identical to its editable source label. Toggle meanings below run from open sense to grounded sense. Verify lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | patch | Start one timed advance | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iCLK.panel |
| iRESET | RESET | input | patch | Clear sequence and inhibit clocks while high | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iRESET.panel |
| oCV | CV | output | patch | Committed accumulator | 0…5 V nominal | HOME on reset | ≥100 kΩ, 0…10 nF | — | oCV.panel |
| oEDGE | EDGE | output | patch | Pulse on reaching or crossing a bound | 0/5 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oEDGE.panel |
| oLAP | LAP | output | patch | Pulse when interval three commits | 0/5 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oLAP.panel |
| sHOME | HOME | unipolar fader | live | Set reset level | 0…5 V | As set, upward increases | High impedance wiper follower | Integral red LED follows wiper voltage, dark near zero. L unused | sHOME.panel |
| sSPAN | SPAN | unipolar fader | secondary | Set both ends of the interval pots | 0…5 V | As set, upward increases | High impedance wiper follower | Integral red LED follows wiper voltage, dark near zero. L unused | sSPAN.panel |
| bINC1 | INC1 | centre click | live | Adjust signed increment 1 | −SPAN…+SPAN | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | partbINC1 |
| bINC2 | INC2 | centre click | live | Adjust signed increment 2 | −SPAN…+SPAN | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | partbINC2 |
| bINC3 | INC3 | centre click | live | Adjust signed increment 3 | −SPAN…+SPAN | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | partbINC3 |

## Calculated limits

[Fresh-edge sequence and recovery](engineering.md#fresh-edge-sequence)

[Trial reversal, peak power and pulse limits](engineering.md#trial-stress)

A virtual-ground summer uses 100 kΩ input legs and 51 kΩ feedback. The next stage multiplies by −100/51. Four independent 0.1% resistors can give (1.001/0.999)²−1 ≈ 0.401% gain error, about 20 mV per pass at 5 V before offsets. Saturation is deliberately tested on the trial store, never integrated into a hidden state. A 10 nF hold at 1 nA drifts 2 mV per 20 ms. Even a 10 mV detent error can accumulate 100 mV over ten updates. Test slow clocks separately. The stretched Q3 reset avoids relying on a short decode glitch. Verify the minimum reset width at 5 V and the first Q0 setup interval.

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| After four | 2 + 0.5 − 0.25 + 0 + 0.5 | 2.75 V | 50 Hz and calibrated increments |
| Trial and reset resistor peak screen | 24² / 1485 | 0.388 W | Full rail reversal envelope, zero switch resistance. Pulse qualification open |
| Trial 0.1% acquisition | ln(1000) × (1515 + 350) × 10.5 nF | 135.3 µs | Upper RC estimate rounded up before amplifier recovery |
| Lamp ceiling | 2 × 2.31 | 4.62 mA | 5.01 V across 2.178 kΩ per LED, rounded up |
| Reference load | 2 × 0.625 + 0 × 0.063 + 0.1 + 0 + 1 | 2.35 mA | Worst tracks plus inverter and 1 mA network reserve. Include continuous knobs even if driven elsewhere |
| Regulator feed | 7 + 2 × 1.13 + 1.62 + 2 | 12.88 mA | Regulator overhead, gate and local pulls, 2 mA for CREF and switching |
| Positive rail | 42.15 + 4.62 + 2.35 + 1.2 + 12.88 + 0 + 0 + 2 + 6 | 71.2 mA | Amplifiers and switches, lamps, reference load and IQ, logic, CPU input, OTA, comparators, other loads. Continuous design allowances |
| Negative rail | 42.15 + 0 + 8 | 50.15 mA | Amplifiers and switches, OTA and return allowance |

## First experiment

The stored state retains excess voltage beyond the rail.

Reset to 2 V with +0.5, −0.25, 0 V. Clock four times, then force high followed by −0.25 V. Assert reset during each phase, drive CLK low then high under reset and release into high. Repeat with CLK held high from before reset.

Proposed pass condition. 2.50, 2.25, 2.25, 2.75 V within 50 mV. LAP on three. First reverse gives 4.75 V within 50 mV. No read, transfer, address change or output pulse until a fresh rising CLK. Then one complete cycle.

## Package audit

173 fitted instances across 134 groups. Assembly confirmation remains open on every group. Exact primary documentation remains open for 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for each consequence and test.

| Package | Used sections | Parked sections | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.amp.1 | 1/2/3 send/oCV plus CV, split feedback at tip and driver · 7/6/5 send/oEDGE plus CV, split feedback at tip and driver · 8/9/10 send/oLAP plus CV, split feedback at tip and driver · 14/13/12 hands/sHOME plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sSPAN plus wiper, minus E, drive B | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 HOME from + HOME wiper and − HOME unity feedback · 7/6/5 SPAN from + SPAN wiper and − SPAN unity feedback · 8/9/10 INC1 from + INC1 wiper and − INC1 unity feedback · 14/13/12 INC2 from + INC2 wiper and − INC2 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 INC3 from + INC3 wiper and − INC3 unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notRESET = NAND(RESET, RESET) · 9/10/8 STOP = NAND(POR, notRESET) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 clkLow = NAND(CLK, CLK) · 4/5/6 freshCLK = NAND(clkLow, clkLow) · 9/10/8 notackRC = NAND(ackRC, ackRC) · 12/13/11 blockRequests = NAND(RUN, notackRC) | — | timenand25V |
| timenand3 | 1/2/3 arm = NAND(blockRequests, blockRequests) · 4/5/6 notlow = NAND(low, low) · 9/10/8 nothigh = NAND(high, high) · 12/13/11 N12 = NAND(notlow, nothigh) | — | timenand35V |
| timenand4 | 1/2/3 notN12 = NAND(N12, N12) · 4/5/6 N14 = NAND(N12, copy) · 9/10/8 notN14 = NAND(N14, N14) · 12/13/11 N16 = NAND(copy, step3) | — | timenand45V |
| timenand5 | 1/2/3 notN16 = NAND(N16, N16) · 4/5/6 N18 = NAND(RUN, notroll) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand55V |
| timeff1 | 1/2/3/4/5/6 readRequest samples 5V on freshCLK rise. /CLR arm, /PRE high, complement notreadRequest · 13/12/11/10/9/8 gapRequest samples 5V on notread rise. /CLR arm, /PRE high, complement notgapRequest | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 copyRequest samples 5V on notgap rise. /CLR arm, /PRE high, complement notcopyRequest | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff25V |
| timetime1 | 13/1/2/3/14/15 read on readRequest rise at B, A low, /CLR RUN, inverse notread · 5/9/10/11/6/7 gap on gapRequest rise at B, A low, /CLR RUN, inverse notgap | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 copy on copyRequest rise at B, A low, /CLR RUN, inverse notcopy · 5/9/10/11/6/7 EDGE on notN14 rise at B, A low, /CLR RUN, inverse notEDGE | — | timetime25V |
| timetime3 | 13/1/2/3/14/15 LAP on notN16 rise at B, A low, /CLR RUN, inverse notLAP · 5/9/10/11/6/7 roll on Q3 rise at B, A low, /CLR RUN, inverse notroll | — | timetime35V |
| pathamp1 | 1/2/3 negSpan from + GND and − negSpan virtual ground · 7/6/5 delta from + interval and − delta unity feedback · 8/9/10 negHalf from + GND and − negHalf virtual ground · 14/13/12 next from + GND and − next virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 trial from + trial memory and − trial unity feedback · 7/6/5 CV from + CV memory and − CV unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| pathmux1 | 3/1/2 INC1 through switch high on step1 to interval · 14/16/15 INC2 through switch high on step2 to interval · 11/9/10 INC3 through switch high on step3 to interval · 6/8/7 trial source through switch high on read to trial memory | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 trial initial source through switch high on STOP to trial memory · 14/16/15 protected candidate through switch high on notN12 to bounded · 11/9/10 low source through switch high on low to bounded · 6/8/7 high source through switch high on high to bounded | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 CV source through switch high on copy to CV memory · 14/16/15 CV initial source through switch high on STOP to CV memory | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathcmp1 | 1/2/3 low open collector, + bottomBias and − rawBias · 7/6/5 high open collector, + rawBias and − topBias | — | pathcmp1VCC |
| timecount1 | 14/13/15/3/2/4 Clock notcopy, inhibit GND, reset N18. Q0/Q1/Q2 = step1/2/3. Q3 pin 7 triggers roll. Q4…9 and carry open | — | timecount15V |
