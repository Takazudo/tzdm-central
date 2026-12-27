# P009-Core · Gate Fingerprint

Dial 1101 from NOW toward AGE3. Feed four gates and ride AGE2 to hear which stored beat actually owns that slider.

Base instrument. Same population for Compact and Play. Physical hold. Hardware tests NOT RUN.

[Engineering assumptions and evidence](engineering.md) · [Grouped population](P009-Core-bom.md) · [One row per part](P009-Core.csv)

## Event and operating states

After CLEAR the shifts for 1,0,1,1 produce 1000,0100,1010,1101. Compare every shifted word, including leading zeros. Changing a target between clocks cannot itself issue MATCH.

| Condition | Response |
| --- | --- |
| Timing | Minimum interval 25 ms (40 Hz), logic pulse target 7 ms, qualify 3…10 ms. Request inhibition ends after WINDOW. Shift on the conditioned rising CLK. JUDGE clocks agreement after propagation through four comparisons. REPORT starts SETTLE. Only its natural expiry clocks ready and opens WINDOW for MATCH. Qualify each shot at 3…10 ms and keep the weights steady through the leading edge. |
| Startup | Apply both rails, leave clocks low and allow 500 ms. POR holds registers clear. Require an explicit reset or clear pulse after uncertain power. |
| Reset | CLEAR drops requests, four bits and registered results. Compare the next shift even if fewer than four samples have arrived. Hold CLEAR ≥15 ms so any independent SETTLE expires with ready cleared. Use low then high after reset. A timing exception requires a new reset. |
| Simultaneous | Reset or clear dominates. Require DATA stable ±100 µs at CLK and levers settled 50 ms beforehand. In the aperture allow an indeterminate bit and repeat from CLEAR. |
| Inactive | Empty inputs ground, inactive pulses low. Weights stay live on set bits. A zero bit disconnects its source. Switch edits do not shift history. |
| Clipping | Logic limits the stored state. Nominal levels span 0…5 V, subject to rail, reference and switch errors. Ignore overloaded tips. |
| Failure | Invalid on a missing rail, out-of-window event or short. Beware false matches. |
| Recovery | Remove fault, power down to discharge if rails failed, restore both supplies, reapply reset or clear with clocks low and repeat the patch. |
| Impedance | Keep raw wipers, jack sense and lamp feedback on front. Engine owns storage, comparisons beyond gate conditioning and timing nodes. Verify common return, connector pickup and guarded nodes. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm posts, about 43.3 mm to plug and 53 mm with cable bend. Reserve 5 mm more pending mechanical test. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · Protect both rails and derive timing supplies"]
  hands["front · Read NOW, AGE1, AGE2, AGE3, BIT0, BIT1, BIT2, BIT3, DATA, CLK, CLEAR"]
  time["engine · Shift and compare"]
  path["engine · Add selected weights"]
  send["front · Drive CV, MATCH"]
  time -->|"weight enables · Q0…3"| path
  rack -->|"protected power · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"supply · VCC, VEE, GND"| send
  hands -->|"logic 5 V · DATA, CLK, CLEAR"| time
  hands -->|"contact · BIT0 contact, BIT1 contact, BIT2 contact, BIT3 contact"| time
  hands -->|"buffered volts · NOW, AGE1, AGE2, AGE3"| path
  path -->|"analog volts · CV"| send
  time -->|"logic level · MATCH"| send
  rack -->|"rails · VCC, VEE, GND, 5V"| path
  rack -->|"power · VCC, 5V, GND"| time
```

| Block | Board | Domain | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect both rails and derive timing supplies | Shroud, series protection, PTCs, reservoirs, regulator and filtered divider | 16 |
| hands | front | mixed | Read NOW, AGE1, AGE2, AGE3, BIT0, BIT1, BIT2, BIT3, DATA, CLK, CLEAR | Gate comparators, track followers and isolated LED feedback | 66 |
| time | engine | logic | Shift and compare | Schmitt edge conditioning, request registers and delayed strobe. Four history registers, XOR comparison, independent settling shot and rising-edge ready register | 60 |
| path | engine | analog | Add selected weights | Four independently gated and buffered weights into a resistive mean. | 24 |
| send | front | analog | Drive CV, MATCH | One split-feedback amplifier per output | 13 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate1 | mate1.plug ↔ mate1.socket | VCC, VEE, GND |
| mate4 | mate4.plug ↔ mate4.socket | 5V, CREF, NC |
| mate7 | mate7.plug ↔ mate7.socket | DATA, CLK, CLEAR |
| mate10 | mate10.plug ↔ mate10.socket | BIT0 contact, BIT1 contact, BIT2 contact |
| mate13 | mate13.plug ↔ mate13.socket | BIT3 contact, NC, NC |
| mate14 | mate14.plug ↔ mate14.socket | NOW, AGE1, AGE2 |
| mate17 | mate17.plug ↔ mate17.socket | AGE3, NC, NC |
| mate18 | mate18.plug ↔ mate18.socket | CV, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | MATCH, NC, NC |

## Player interface

Switch meanings follow open then grounded sense. Verify actual lever travel. Continuous knobs have no detent. Printed labels retain their source names.

| ID | Legend | Role | Action | Priority | Range | Normal | Load | Throws or lamp | Part ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sNOW | NOW | unipolar fader | Weight newest sample | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sNOW.panel |
| sAGE1 | AGE1 | unipolar fader | Weight sample of age 1 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sAGE1.panel |
| sAGE2 | AGE2 | unipolar fader | Weight sample of age 2 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sAGE2.panel |
| sAGE3 | AGE3 | unipolar fader | Weight sample of age 3 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sAGE3.panel |
| tBIT0 | BIT0 | two-state toggle | Target absent / present for age 0 | live | Open / grounded sense | Mechanical position | 10 kΩ pull-up | LO / HI | parttBIT0 |
| tBIT1 | BIT1 | two-state toggle | Target absent / present for age 1 | live | Open / grounded sense | Mechanical position | 10 kΩ pull-up | LO / HI | parttBIT1 |
| tBIT2 | BIT2 | two-state toggle | Target absent / present for age 2 | live | Open / grounded sense | Mechanical position | 10 kΩ pull-up | LO / HI | parttBIT2 |
| tBIT3 | BIT3 | two-state toggle | Target absent / present for age 3 | live | Open / grounded sense | Mechanical position | 10 kΩ pull-up | LO / HI | parttBIT3 |
| iDATA | DATA | input | Bit captured at the CLK rise | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iDATA.panel |
| iCLK | CLK | input | Shift in DATA | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iCLK.panel |
| iCLEAR | CLEAR | input | Asynchronous history and result clear | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iCLEAR.panel |
| oCV | CV | output | Quarter sum of active weights | patch | 0…5 V | Zero through reset | ≥100 kΩ, 0…10 nF | — | partoCV |
| oMATCH | MATCH | output | Pulse for all four agreements | patch | 0/5 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | partoMATCH |

## Calculated path and limits

| Quantity | Calculation | Result | Basis |
| --- | --- | --- | --- |
| Weighted history | (5 + 5 + 0 + 5)/4 | 3.75 V | Ideal patch at the stated settings before errors unless noted |
| Window nominal | 0.7 × 100 kΩ × 100 nF | 7 ms | 4.5 V approximation transferred to 5 V, verify under bias |
| Closed level error | 5 × 1865 / (990000 + 1865) | 9.40148 mV | High series resistance, low bleed, conditional Ron |
| Premature report error | 2500 × exp(−150 / 100) | 557.8254 mV | 1010 to 0101, two full weights turning off at 1 MΩ and 100 pF |
| Discharge to 40 mV | 100 × ln(2500 / 40) | 413.51666 µs | Nominal two-weight lower bound before output settling |
| Earliest MATCH | 5 × 30 + 3000 | 3150 µs | Qualified minimum phases and independent SETTLE shot |
| CV timing reserve | 3150 − 50 − 126.25 × ln(5.01 / 0.005) − 2000 | 227.64365 µs | All-off bound at 1.01 MΩ and ≤125 pF, 50 µs switching, 5 mV tail then 2 ms tip settling |
| Longest busy time | 5 × 0.2 + 10 + 10 | 21 ms | Request fall must reach REPORT low in under 2 ms inside WINDOW. Verify rearm before 25 ms. |
| Single high bit | 5 × 1.001 / (1.001 + 3 × 0.999) | 1.25188 V | Maximum weight from 0.1% resistor ratios alone |
| Track and reference network | 4 × 0.627 + 0 × 0.063 + 0 × 1.26 + 0.1 | 2.608 mA | Includes any bank followers, inverter and bias networks. Peak Loop memory-driven tracks use the signal reserve. |
| Integral LEDs | 4 × 2.31 | 9.24 mA | 5.01 V across 2178 Ω, verify actual wiper maxima |
| Logic regulator feed | 7 + 2 + 3 × 1.13 + 4 × 0.54 + 16 × 0.16 | 17.11 mA | Overhead, dynamic and threshold allowance, receiver pulls, local pulls and fixed logic IC reserves |
| Positive rail | 36.05 + 2.608 + 9.24 + 17.11 + 8.20 | 73.208 mA | Quads and switches, tracks, LEDs, logic, then comparator, CPU, reference IQ and signal allowance |
| Negative rail | 36.05 + 8 | 44.05 mA | Quads and switches plus sink allowance including signed loads |

## Experiment

A ripple through the comparison tree can invent a match.

Use the stated data, all weights at 5 V. Then alternate 1010 and 0101 with target 1111 and monitor transient comparisons. Set NOW and AGE2 to 5 V and the others to zero. With target 0101, clock 0 into 1010. Scope the CV tip and MATCH simultaneously at 0, 1 and 10 nF. Clear during SETTLE and repeat with clock held high through release.

Proposed acceptance — One delayed MATCH for edge four of the first run. CV within 40 mV of 3.75 V by its leading edge. No MATCH on the alternating pair. For this transition CV must be within 40 mV of zero by the first MATCH rise. Assert once after the settling interval. CLEAR cancels the pending report without replay on release.

## Physical obligations

179 instances in 134 groups. 27 packages with 77 active and 11 parked sections. 9 connector pairs. 179 instances await assembly confirmation. Open exact manufacturer evidence for 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for further role, pin and qualification gaps.

| Package | Used terminal groups | Unused state | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sNOW plus wiper, minus E, drive B · 8/9/10 hands/sAGE1 plus wiper, minus E, drive B · 14/13/12 hands/sAGE2 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sAGE3 plus wiper, minus E, drive B | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iDATA plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.cmp.2 | 1/2/3 hands/iCLEAR plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.2.VCC |
| xor1 | 1/2/3 miss0 = Q0 XOR BIT0 · 4/5/6 miss1 = Q1 XOR BIT1 · 9/10/8 miss2 = Q2 XOR BIT2 · 12/13/11 miss3 = Q3 XOR BIT3 | — | xor1C |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notCLEAR = NAND(CLEAR, CLEAR) · 9/10/8 STOP = NAND(POR, notCLEAR) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notWINDOW) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 notCLK = NAND(CLK, CLK) · 12/13/11 CLKClean = NAND(notCLK, notCLK) | — | timenand25V |
| timenand3 | 1/2/3 notSTARTRC = NAND(STARTRC, STARTRC) · 4/5/6 START = NAND(notSTARTRC, notSTARTRC) · 9/10/8 notCOMMITRC = NAND(COMMITRC, COMMITRC) · 12/13/11 COMMIT = NAND(notCOMMITRC, notCOMMITRC) | — | timenand35V |
| timenand4 | 1/2/3 notOPENRC = NAND(OPENRC, OPENRC) · 4/5/6 OPEN = NAND(notOPENRC, notOPENRC) · 9/10/8 notJUDGERC = NAND(JUDGERC, JUDGERC) · 12/13/11 JUDGE = NAND(notJUDGERC, notJUDGERC) | — | timenand45V |
| timenand5 | 1/2/3 notREPORTRC = NAND(REPORTRC, REPORTRC) · 4/5/6 REPORT = NAND(notREPORTRC, notREPORTRC) · 9/10/8 N19 = NAND(RUN, REPORT) · 12/13/11 notN19 = NAND(N19, N19) | — | timenand55V |
| timenand6 | 1/2/3 notDATA = NAND(DATA, DATA) · 4/5/6 DATAClean = NAND(notDATA, notDATA) · 9/10/8 notmiss0 = NAND(miss0, miss0) · 12/13/11 notmiss1 = NAND(miss1, miss1) | — | timenand65V |
| timenand7 | 1/2/3 notmiss2 = NAND(miss2, miss2) · 4/5/6 notmiss3 = NAND(miss3, miss3) · 9/10/8 N27 = NAND(notmiss0, notmiss1) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 N29 = NAND(notN27, notmiss2) · 4/5/6 notN29 = NAND(N29, N29) · 9/10/8 N31 = NAND(notN29, notmiss3) · 12/13/11 notN31 = NAND(N31, N31) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(agreed, WINDOW) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 MATCH = NAND(N33, N33) · 12/13/11 BIT0 = NAND(BIT0RC, BIT0RC) | — | timenand95V |
| timenand10 | 1/2/3 BIT1 = NAND(BIT1RC, BIT1RC) · 4/5/6 BIT2 = NAND(BIT2RC, BIT2RC) · 9/10/8 BIT3 = NAND(BIT3RC, BIT3RC) | 12/13/11 Both inputs grounded, Y open | timenand105V |
| timeff1 | 1/2/3/4/5/6 CLKreq samples 5V on CLKClean rise. /CLR notN5, /PRE high, complement notCLKreq · 13/12/11/10/9/8 ready samples 5V on notSETTLE rise. /CLR notN19, /PRE high, complement notready | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 Q0 samples DATAClean on CLKClean rise. /CLR RUN, /PRE high, complement notQ0 · 13/12/11/10/9/8 Q1 samples Q0 on CLKClean rise. /CLR RUN, /PRE high, complement notQ1 | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 Q2 samples Q1 on CLKClean rise. /CLR RUN, /PRE high, complement notQ2 · 13/12/11/10/9/8 Q3 samples Q2 on CLKClean rise. /CLR RUN, /PRE high, complement notQ3 | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 agreed samples notN31 on JUDGE rise. /CLR RUN, /PRE high, complement notagreed | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff45V |
| timetime1 | 13/1/2/3/14/15 SETTLE on REPORT rise at B, A low, /CLR 5V, inverse notSETTLE · 5/9/10/11/6/7 WINDOW on ready rise at B, A low, /CLR RUN, inverse notWINDOW | — | timetime15V |
| pathmux1 | 3/1/2 weight0leg0 protected source through switch high on Q0 to weight0 bus · 14/16/15 weight1leg0 protected source through switch high on Q1 to weight1 bus · 11/9/10 weight2leg0 protected source through switch high on Q2 to weight2 bus · 6/8/7 weight3leg0 protected source through switch high on Q3 to weight3 bus | — | pathmux1VCC, pathmux1VEE |
| pathamp1 | 1/2/3 weight0 from + weight0 bus and − weight0 unity feedback · 7/6/5 weight1 from + weight1 bus and − weight1 unity feedback · 8/9/10 weight2 from + weight2 bus and − weight2 unity feedback · 14/13/12 weight3 from + weight3 bus and − weight3 unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 CV from + CV node and − CV unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| handsamp1 | 1/2/3 NOW from + NOW wiper and − NOW unity feedback · 7/6/5 AGE1 from + AGE1 wiper and − AGE1 unity feedback · 8/9/10 AGE2 from + AGE2 wiper and − AGE2 unity feedback · 14/13/12 AGE3 from + AGE3 wiper and − AGE3 unity feedback | — | handsamp1VCC, handsamp1VEE |
| sendamp1 | 1/2/3 drive oCV from + CV and − oCVFB · 7/6/5 drive oMATCH from + MATCH and − oMATCHFB | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | sendamp1VCC, sendamp1VEE |
