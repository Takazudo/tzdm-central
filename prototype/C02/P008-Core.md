# P008-Core · Fork Map

Turn CUT2 against a sustained PATH while listening to V2. At the next clock choose between V3 and V4 without changing the sounding note early.

Base instrument. Same population for Compact and Play. Physical hold. Hardware tests NOT RUN.

[Engineering assumptions and evidence](engineering.md) · [Grouped population](P008-Core-bom.md) · [One row per part](P008-Core.csv)

## Event and operating states

For zero-based address a, add 1 plus the sampled comparison modulo four. The threshold belongs to the departing stage. With all CUTs at 2.5 V, PATH 1,4,4,1 V selects V2,V4,V2,V3.

| Condition | Response |
| --- | --- |
| Timing | Minimum interval 25 ms (40 Hz), logic pulse target 7 ms, qualify 3…12 ms. Request inhibition ends after WINDOW. Latch the old branch on the conditioned rising CLK. START blanks both banks, COMMIT updates both bits, OPEN releases the selected pair. JUDGE and REPORT delay HIT and qualifiers until decoding settles. |
| Startup | Apply both rails, leave clocks low and allow 500 ms. POR holds registers clear. Require an explicit reset or clear pulse after uncertain power. |
| Reset | Clear requests, jump and both address bits. Mute selectors while reset is high. Reopen at V1 on release without HIT. Hold reset ≥10 ms. Use low then high after reset. A timing exception requires a new reset. |
| Simultaneous | Reset or clear dominates. Require PATH and active CUT stable ±0.5 ms about CLK. Equality intends a single step. Avoid the comparator uncertainty band. |
| Inactive | Empty inputs ground, inactive pulses low. The selected note stays live, the other faders await selection. PATH motion alone cannot move the address. |
| Clipping | Keep unipolar sources within 0…5 V. Signed bias uses ±5 V internally. Overdrive can violate comparator range. |
| Failure | Invalid on a missing rail, out-of-window event or short. Beware branch chatter. |
| Recovery | Remove fault, power down to discharge if rails failed, restore both supplies, reapply reset or clear with clocks low and repeat the patch. |
| Impedance | Keep raw wipers, jack sense and lamp feedback on front. Engine owns storage, comparisons beyond gate conditioning and timing nodes. Verify common return, connector pickup and guarded nodes. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm posts, about 43.3 mm to plug and 53 mm with cable bend. Reserve 5 mm more pending mechanical test. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · Protect both rails and derive timing supplies"]
  hands["front · Read CUT1, CUT2, CUT3, CUT4, V1, V2, V3, V4, CLK, PATH, RESET"]
  time["engine · Commit a branch"]
  path["engine · Choose the departing route"]
  send["front · Drive CV, LEAP, HIT"]
  path -->|"open collector 5 V · above"| time
  time -->|"one-hot selects · notN50, notN52, notN54, notN56"| path
  rack -->|"protected power · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"bias reference · +REF"| path
  hands -->|"supply · VCC, VEE, GND"| send
  hands -->|"logic 5 V · CLK, RESET"| time
  hands -->|"buffered volts · CUT1, CUT2, CUT3, CUT4, V1, V2, V3, V4, PATH"| path
  path -->|"analog volts · CV"| send
  time -->|"logic level · LEAP, HIT"| send
  rack -->|"rails · VCC, VEE, GND, 5V"| path
  rack -->|"power · VCC, 5V, GND"| time
```

| Block | Board | Domain | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect both rails and derive timing supplies | Shroud, series protection, PTCs, reservoirs, regulator and filtered divider | 16 |
| hands | front | mixed | Read CUT1, CUT2, CUT3, CUT4, V1, V2, V3, V4, CLK, PATH, RESET | Gate comparators, track followers and isolated LED feedback | 61 |
| time | engine | logic | Commit a branch | Schmitt edge conditioning, request registers and delayed strobe. Two-bit next-state NAND network | 56 |
| path | engine | analog | Choose the departing route | Parallel level and threshold selectors with a sampled LM393B decision. | 27 |
| send | front | analog | Drive CV, LEAP, HIT | One split-feedback amplifier per output | 17 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate7 | mate7.plug ↔ mate7.socket | +REF, NC, NC |
| mate9 | mate9.plug ↔ mate9.socket | CLK, RESET, NC |
| mate11 | mate11.plug ↔ mate11.socket | CUT1, CUT2, CUT3 |
| mate14 | mate14.plug ↔ mate14.socket | CUT4, V1, V2 |
| mate17 | mate17.plug ↔ mate17.socket | V3, V4, PATH |
| mate20 | mate20.plug ↔ mate20.socket | CV, NC, NC |
| mate21 | mate21.plug ↔ mate21.socket | LEAP, HIT, NC |

## Player interface

Switch meanings follow open then grounded sense. Verify actual lever travel. Continuous knobs have no detent. Printed labels retain their source names.

| ID | Legend | Role | Action | Priority | Range | Normal | Load | Throws or lamp | Part ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kCUT1 | CUT1 | continuous | Decision threshold while departing stage 1 | live | 0…5 V | As set, clockwise increases | Wiper follower | — | kCUT1.panel |
| kCUT2 | CUT2 | continuous | Decision threshold while departing stage 2 | live | 0…5 V | As set, clockwise increases | Wiper follower | — | kCUT2.panel |
| kCUT3 | CUT3 | continuous | Decision threshold while departing stage 3 | live | 0…5 V | As set, clockwise increases | Wiper follower | — | kCUT3.panel |
| kCUT4 | CUT4 | continuous | Decision threshold while departing stage 4 | live | 0…5 V | As set, clockwise increases | Wiper follower | — | kCUT4.panel |
| sV1 | V1 | unipolar fader | Level for stage 1 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sV1.panel |
| sV2 | V2 | unipolar fader | Level for stage 2 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sV2.panel |
| sV3 | V3 | unipolar fader | Level for stage 3 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sV3.panel |
| sV4 | V4 | unipolar fader | Level for stage 4 | live | 0…5 V | Up increases, bottom zero | 10 kΩ track, LED servo plus independent wiper follower | Red tracks local wiper volts, dark near zero | sV4.panel |
| iCLK | CLK | input | Judge the present route | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iCLK.panel |
| iPATH | PATH | input | Route request compared with active CUT | patch | 0…5 V | 0 V | 1 MΩ, source ≤100 Ω | — | iPATH.panel |
| iRESET | RESET | input | Priority reset while high | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iRESET.panel |
| oCV | CV | output | Live destination voltage | patch | 0…5 V | First position live after reset | ≥100 kΩ, 0…10 nF | — | oCV.panel |
| oLEAP | LEAP | output | Pulse on two-stage advance | patch | 0/5 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | oLEAP.panel |
| oHIT | HIT | output | Pulse per accepted move including forced return | patch | 0/5 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | oHIT.panel |

## Calculated path and limits

| Quantity | Calculation | Result | Basis |
| --- | --- | --- | --- |
| Second destination, one based | 1 + ((1 + 2) mod 4) | 4 stage | Ideal patch at the stated settings before errors unless noted |
| Window nominal | 0.7 × 100 kΩ × 100 nF | 7 ms | 4.5 V approximation transferred to 5 V, verify under bias |
| Closed level error | 5 × 1865 / (990000 + 1865) | 9.40148 mV | High series resistance, low bleed, conditional Ron |
| Input equivalent offset | 1 × 2.5 mV | 2.5 mV | Room comparator term alone before switch and divider errors |
| Track and reference network | 4 × 0.627 + 4 × 0.063 + 0 × 1.26 + 0.1 | 2.86 mA | Includes any bank followers, inverter and bias networks. Peak Loop memory-driven tracks use the signal reserve. |
| Integral LEDs | 4 × 2.31 | 9.24 mA | 5.01 V across 2178 Ω, verify actual wiper maxima |
| Logic regulator feed | 7 + 2 + 2 × 1.13 + 1 × 0.54 | 11.8 mA | Overhead, dynamic and threshold allowance, receiver and local pulls |
| Positive rail | 36.1 + 2.860 + 9.24 + 11.80 + 8.20 | 68.2 mA | Quads and switches, tracks, LEDs, logic, then comparator, CPU, reference IQ and signal allowance |
| Negative rail | 36.1 + 8 | 44.1 mA | Quads and switches plus sink allowance including signed loads |

## Experiment

A new threshold can corrupt the decision that selected it.

Set stages to 1,2,3,4 V. Run the route above at 10 Hz, then put CUT4 at 5 V during a leap out of V2.

Proposed acceptance — Four HITs, LEAP on edges two and three of the initial run. After the change still land on V4 from V2. Selected voltage within 30 mV after 4 ms.

## Physical obligations

177 instances in 122 groups. 32 packages with 99 active and 11 parked sections. 9 connector pairs. 177 instances await assembly confirmation. Open exact manufacturer evidence for 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for further role, pin and qualification gaps.

| Package | Used terminal groups | Unused state | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/kCUT1 unity wiper buffer · 8/9/10 hands/kCUT2 unity wiper buffer · 14/13/12 hands/kCUT3 unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/kCUT4 unity wiper buffer · 7/6/5 hands/sV1 plus wiper, minus E, drive B · 8/9/10 hands/sV2 plus wiper, minus E, drive B · 14/13/12 hands/sV3 plus wiper, minus E, drive B | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/sV4 plus wiper, minus E, drive B · 7/6/5 hands/iPATH sense follower, local feedback · 8/9/10 send/oCV plus CV, split feedback at tip and driver · 14/13/12 send/oLEAP plus CV, split feedback at tip and driver | — | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.amp.4 | 1/2/3 send/oHIT plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.4.VCC, pool.front.amp.4.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notRESET = NAND(RESET, RESET) · 9/10/8 STOP = NAND(POR, notRESET) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notWINDOW) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 notCLK = NAND(CLK, CLK) · 12/13/11 CLKClean = NAND(notCLK, notCLK) | — | timenand25V |
| timenand3 | 1/2/3 notSTARTRC = NAND(STARTRC, STARTRC) · 4/5/6 START = NAND(notSTARTRC, notSTARTRC) · 9/10/8 notCOMMITRC = NAND(COMMITRC, COMMITRC) · 12/13/11 COMMIT = NAND(notCOMMITRC, notCOMMITRC) | — | timenand35V |
| timenand4 | 1/2/3 notOPENRC = NAND(OPENRC, OPENRC) · 4/5/6 OPEN = NAND(notOPENRC, notOPENRC) · 9/10/8 notJUDGERC = NAND(JUDGERC, JUDGERC) · 12/13/11 JUDGE = NAND(notJUDGERC, notJUDGERC) | — | timenand45V |
| timenand5 | 1/2/3 notREPORTRC = NAND(REPORTRC, REPORTRC) · 4/5/6 REPORT = NAND(notREPORTRC, notREPORTRC) · 9/10/8 notabove = NAND(above, above) · 12/13/11 aboveClean = NAND(notabove, notabove) | — | timenand55V |
| timenand6 | 1/2/3 notGND = NAND(GND, GND) · 4/5/6 N22 = NAND(decision, notGND) · 9/10/8 notN22 = NAND(N22, N22) · 12/13/11 N24 = NAND(lo, N22) | — | timenand65V |
| timenand7 | 1/2/3 N25 = NAND(lo, N24) · 4/5/6 N26 = NAND(N22, N24) · 9/10/8 N27 = NAND(N25, N26) · 12/13/11 N28 = NAND(notGND, N27) | — | timenand75V |
| timenand8 | 1/2/3 notN28 = NAND(N28, N28) · 4/5/6 N30 = NAND(notlo, N22) · 9/10/8 N31 = NAND(hi, N30) · 12/13/11 N32 = NAND(hi, N31) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(N30, N31) · 4/5/6 N34 = NAND(N32, N33) · 9/10/8 N35 = NAND(notGND, N34) · 12/13/11 notN35 = NAND(N35, N35) | — | timenand95V |
| timenand10 | 1/2/3 N37 = NAND(nothi, notlo) · 4/5/6 notN37 = NAND(N37, N37) · 9/10/8 N39 = NAND(nothi, lo) · 12/13/11 notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(hi, notlo) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 N43 = NAND(hi, lo) · 12/13/11 notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | 1/2/3 notSTART = NAND(START, START) · 4/5/6 notOPEN = NAND(OPEN, OPEN) · 9/10/8 N47 = NAND(START, notOPEN) · 12/13/11 N48 = NAND(RUN, N47) | — | timenand125V |
| timenand13 | 1/2/3 notN48 = NAND(N48, N48) · 4/5/6 N50 = NAND(notN37, notN48) · 9/10/8 notN50 = NAND(N50, N50) · 12/13/11 N52 = NAND(notN39, notN48) | — | timenand135V |
| timenand14 | 1/2/3 notN52 = NAND(N52, N52) · 4/5/6 N54 = NAND(notN41, notN48) · 9/10/8 notN54 = NAND(N54, N54) · 12/13/11 N56 = NAND(notN43, notN48) | — | timenand145V |
| timenand15 | 1/2/3 notN56 = NAND(N56, N56) · 4/5/6 HIT = NAND(notWINDOW, notWINDOW) · 9/10/8 N59 = NAND(jump, WINDOW) · 12/13/11 notN59 = NAND(N59, N59) | — | timenand155V |
| timenand16 | 1/2/3 LEAP = NAND(N59, N59) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand165V |
| timeff1 | 1/2/3/4/5/6 CLKreq samples 5V on CLKClean rise. /CLR notN5, /PRE high, complement notCLKreq · 13/12/11/10/9/8 decision samples aboveClean on CLKClean rise. /CLR RUN, /PRE high, complement notdecision | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 jump samples notN22 on COMMIT rise. /CLR RUN, /PRE high, complement notjump · 13/12/11/10/9/8 lo samples notN28 on COMMIT rise. /CLR RUN, /PRE high, complement notlo | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 hi samples notN35 on COMMIT rise. /CLR RUN, /PRE high, complement nothi | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff35V |
| timetime1 | 13/1/2/3/14/15 WINDOW on REPORT rise at B, A low, /CLR RUN, inverse notWINDOW | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathmux1 | 3/1/2 CVleg0 protected source through switch high on notN50 to CV bus · 14/16/15 CVleg1 protected source through switch high on notN52 to CV bus · 11/9/10 CVleg2 protected source through switch high on notN54 to CV bus · 6/8/7 CVleg3 protected source through switch high on notN56 to CV bus | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 thresholdleg0 protected source through switch high on notN50 to threshold bus · 14/16/15 thresholdleg1 protected source through switch high on notN52 to threshold bus · 11/9/10 thresholdleg2 protected source through switch high on notN54 to threshold bus · 6/8/7 thresholdleg3 protected source through switch high on notN56 to threshold bus | — | pathmux2VCC, pathmux2VEE |
| pathamp1 | 1/2/3 CV from + CV bus and − CV unity feedback · 7/6/5 threshold from + threshold bus and − threshold unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| pathcmp1 | 1/2/3 above open collector, + PATH and − threshold | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| handsamp1 | 1/2/3 V1 from + V1 wiper and − V1 unity feedback · 7/6/5 V2 from + V2 wiper and − V2 unity feedback · 8/9/10 V3 from + V3 wiper and − V3 unity feedback · 14/13/12 V4 from + V4 wiper and − V4 unity feedback | — | handsamp1VCC, handsamp1VEE |
