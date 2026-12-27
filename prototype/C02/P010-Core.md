# P010-Core · Grid Intervals

Clock the columns quickly and the rows slowly. Move ROW2 to transpose one whole trip across the grid.

Base instrument. Same population for Compact and Play. Physical hold. Hardware tests NOT RUN.

[Engineering assumptions and evidence](engineering.md) · [Grouped population](P010-Core-bom.md) · [One row per part](P010-Core.csv)

## Event and operating states

X selects COL, Y selects ROW. RANGE sets the common upper rail. Set rows 0,2,4 V and columns 1,3,5 V. The three SUM rows are [0.5,1.5,2.5], [1.5,2.5,3.5], [2.5,3.5,4.5] V.

| Condition | Response |
| --- | --- |
| Timing | Minimum interval 25 ms (40 Hz), logic pulse target 7 ms, qualify 3…12 ms. Request inhibition ends after WINDOW. START freezes requests and blanks both axes. COMMIT clocks each armed counter once. Q3 extends its own reset. OPEN restores the two levels. JUDGE samples both Q0s and any threshold before REPORT. |
| Startup | Apply both rails, leave clocks low and allow 500 ms. POR holds registers clear. Require an explicit reset or clear pulse after uncertain power. |
| Reset | Reset both counters to Q0. Suppress selections until release. Clear requests, reports and any gate. No HOME on reset. Hold reset ≥10 ms. Use low then high after reset. A timing exception requires a new reset. |
| Simultaneous | Reset or clear dominates. Merge axis requests within 5 µs. Later arrivals before START may join. After START no second movement is valid until recovery. |
| Inactive | Empty inputs ground, inactive pulses low. Axes hold address with live voltages. Moving a fader does not count or issue HOME. |
| Clipping | Logic limits the stored state. Nominal levels span 0…5 V, subject to rail, reference and switch errors. Ignore overloaded tips. |
| Failure | Invalid on a missing rail, out-of-window event or short. Beware intermediate sums. |
| Recovery | Remove fault, power down to discharge if rails failed, restore both supplies, reapply reset or clear with clocks low and repeat the patch. |
| Impedance | Keep raw wipers, jack sense and lamp feedback on front. Engine owns storage, comparisons beyond gate conditioning and timing nodes. Verify common return, connector pickup and guarded nodes. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm posts, about 43.3 mm to plug and 53 mm with cable bend. Reserve 5 mm more pending mechanical test. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · Protect both rails and derive timing supplies"]
  hands["front · Read RANGE, ROW1, ROW2, ROW3, COL1, COL2, COL3, XCLK, YCLK, RESET"]
  time["engine · Collect axis edges"]
  path["engine · Transpose a column by a row"]
  send["front · Drive XCV, YCV, SUM, HOME"]
  time -->|"column then row selects · notN30, notN32, notN34, notN39, notN41, notN43"| path
  rack -->|"protected power · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"supply · VCC, VEE, GND"| send
  hands -->|"logic 5 V · XCLK, YCLK, RESET"| time
  hands -->|"buffered volts · ROW1, ROW2, ROW3, COL1, COL2, COL3"| path
  path -->|"analog volts · XCV, YCV, SUM"| send
  time -->|"logic level · HOME"| send
  rack -->|"rails · VCC, VEE, GND, 5V"| path
  rack -->|"power · VCC, 5V, GND"| time
```

| Block | Board | Domain | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect both rails and derive timing supplies | Shroud, series protection, PTCs, reservoirs, regulator and filtered divider | 16 |
| hands | front | mixed | Read RANGE, ROW1, ROW2, ROW3, COL1, COL2, COL3, XCLK, YCLK, RESET | Gate comparators, track followers and isolated LED feedback | 66 |
| time | engine | logic | Collect axis edges | Schmitt edge conditioning, request registers and delayed strobe. Dual modulo-three counters | 60 |
| path | engine | analog | Transpose a column by a row | Protected one-of-three selectors, two followers and a half-sum buffer. | 22 |
| send | front | analog | Drive XCV, YCV, SUM, HOME | One split-feedback amplifier per output | 21 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate1 | mate1.plug ↔ mate1.socket | VCC, VEE, GND |
| mate4 | mate4.plug ↔ mate4.socket | 5V, CREF, NC |
| mate7 | mate7.plug ↔ mate7.socket | XCLK, YCLK, RESET |
| mate10 | mate10.plug ↔ mate10.socket | ROW1, ROW2, ROW3 |
| mate13 | mate13.plug ↔ mate13.socket | COL1, COL2, COL3 |
| mate16 | mate16.plug ↔ mate16.socket | XCV, YCV, SUM |
| mate19 | mate19.plug ↔ mate19.socket | HOME, NC, NC |

## Player interface

Switch meanings follow open then grounded sense. Verify actual lever travel. Continuous knobs have no detent. Printed labels retain their source names.

| ID | Legend | Role | Action | Priority | Range | Normal | Load | Throws or lamp | Part ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kRANGE | RANGE | continuous | Set ceiling for both banks | secondary | 0…5 V | As set, clockwise increases | Wiper follower | — | kRANGE.panel |
| sROW1 | ROW1 | unipolar fader | Set Y offset 1 | live | 0…RANGE (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsROW1 |
| sROW2 | ROW2 | unipolar fader | Set Y offset 2 | live | 0…RANGE (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsROW2 |
| sROW3 | ROW3 | unipolar fader | Set Y offset 3 | live | 0…RANGE (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsROW3 |
| sCOL1 | COL1 | unipolar fader | Set X melody 1 | live | 0…RANGE (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsCOL1 |
| sCOL2 | COL2 | unipolar fader | Set X melody 2 | live | 0…RANGE (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsCOL2 |
| sCOL3 | COL3 | unipolar fader | Set X melody 3 | live | 0…RANGE (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsCOL3 |
| iXCLK | XCLK | input | Advance column | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iXCLK.panel |
| iYCLK | YCLK | input | Advance row | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iYCLK.panel |
| iRESET | RESET | input | Priority reset while high | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iRESET.panel |
| oXCV | XCV | output | Selected column | patch | 0…5 V | First position live after reset | ≥100 kΩ, 0…10 nF | — | oXCV.panel |
| oYCV | YCV | output | Selected row | patch | 0…5 V | First position live after reset | ≥100 kΩ, 0…10 nF | — | oYCV.panel |
| oSUM | SUM | output | Half of XCV plus YCV | patch | 0…5 V | First position live after reset | ≥100 kΩ, 0…10 nF | — | oSUM.panel |
| oHOME | HOME | output | Pulse on arrival at row 1 and column 1 together | patch | 0/5 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | oHOME.panel |

## Calculated path and limits

| Quantity | Calculation | Result | Basis |
| --- | --- | --- | --- |
| Maximum cell | (4 + 5)/2 | 4.5 V | Ideal patch at the stated settings before errors unless noted |
| Window nominal | 0.7 × 100 kΩ × 100 nF | 7 ms | 4.5 V approximation transferred to 5 V, verify under bias |
| Closed level error | 5 × 1865 / (990000 + 1865) | 9.40148 mV | High series resistance, low bleed, conditional Ron |
| Counter reset target | 0.7 × 10 kΩ × 1 nF | 7 µs | Must clear Q3 and recover before OPEN |
| Half-sum resistor error | 5 × (0.5005 − 0.5) | 2.5 mV | Opposite ±0.1% errors with a 5 V spread |
| Track and reference network | 6 × 0.627 + 1 × 0.063 + 0 × 1.26 + 0.1 | 3.925 mA | Includes any bank followers, inverter and bias networks. Peak Loop memory-driven tracks use the signal reserve. |
| Integral LEDs | 6 × 2.31 | 13.86 mA | 5.01 V across 2178 Ω, verify actual wiper maxima |
| Logic regulator feed | 7 + 2 + 3 × 1.13 + 0 × 0.54 | 12.39 mA | Overhead, dynamic and threshold allowance, receiver and local pulls |
| Positive rail | 36.1 + 3.925 + 13.86 + 12.39 + 8.20 | 74.475 mA | Quads and switches, tracks, LEDs, logic, then comparator, CPU, reference IQ and signal allowance |
| Negative rail | 36.1 + 8 | 44.1 mA | Quads and switches plus sink allowance including signed loads |

## Experiment

Decoded rollover can momentarily report the origin between two address changes.

Starting at reset, play two X rises then simultaneous X and Y, repeated three times. Log both axis jacks, SUM and HOME.

Proposed acceptance — All nine cells within 40 mV of the table after 4 ms. Exactly one HOME when both axes wrap together at the end.

## Physical obligations

185 instances in 141 groups. 32 packages with 91 active and 11 parked sections. 7 connector pairs. 185 instances await assembly confirmation. Open exact manufacturer evidence for 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for further role, pin and qualification gaps.

| Package | Used terminal groups | Unused state | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/kRANGE unity wiper buffer · 8/9/10 send/oXCV plus CV, split feedback at tip and driver · 14/13/12 send/oYCV plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oSUM plus CV, split feedback at tip and driver · 7/6/5 send/oHOME plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iXCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iYCLK plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.cmp.2 | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.2.VCC |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notRESET = NAND(RESET, RESET) · 9/10/8 STOP = NAND(POR, notRESET) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notWINDOW) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 notXCLK = NAND(XCLK, XCLK) · 12/13/11 XCLKClean = NAND(notXCLK, notXCLK) | — | timenand25V |
| timenand3 | 1/2/3 notYCLK = NAND(YCLK, YCLK) · 4/5/6 YCLKClean = NAND(notYCLK, notYCLK) · 9/10/8 N11 = NAND(notXCLKreq, notYCLKreq) · 12/13/11 notSTARTRC = NAND(STARTRC, STARTRC) | — | timenand35V |
| timenand4 | 1/2/3 START = NAND(notSTARTRC, notSTARTRC) · 4/5/6 notCOMMITRC = NAND(COMMITRC, COMMITRC) · 9/10/8 COMMIT = NAND(notCOMMITRC, notCOMMITRC) · 12/13/11 notOPENRC = NAND(OPENRC, OPENRC) | — | timenand45V |
| timenand5 | 1/2/3 OPEN = NAND(notOPENRC, notOPENRC) · 4/5/6 notJUDGERC = NAND(JUDGERC, JUDGERC) · 9/10/8 JUDGE = NAND(notJUDGERC, notJUDGERC) · 12/13/11 notREPORTRC = NAND(REPORTRC, REPORTRC) | — | timenand55V |
| timenand6 | 1/2/3 REPORT = NAND(notREPORTRC, notREPORTRC) · 4/5/6 notSTART = NAND(START, START) · 9/10/8 notOPEN = NAND(OPEN, OPEN) · 12/13/11 N24 = NAND(START, notOPEN) | — | timenand65V |
| timenand7 | 1/2/3 N25 = NAND(RUN, N24) · 4/5/6 notN25 = NAND(N25, N25) · 9/10/8 N27 = NAND(Xarmed, COMMIT) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 N29 = NAND(RUN, notXwrap) · 4/5/6 N30 = NAND(notN25, XQ0) · 9/10/8 notN30 = NAND(N30, N30) · 12/13/11 N32 = NAND(notN25, XQ1) | — | timenand85V |
| timenand9 | 1/2/3 notN32 = NAND(N32, N32) · 4/5/6 N34 = NAND(notN25, XQ2) · 9/10/8 notN34 = NAND(N34, N34) · 12/13/11 N36 = NAND(Yarmed, COMMIT) | — | timenand95V |
| timenand10 | 1/2/3 notN36 = NAND(N36, N36) · 4/5/6 N38 = NAND(RUN, notYwrap) · 9/10/8 N39 = NAND(notN25, YQ0) · 12/13/11 notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(notN25, YQ1) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 N43 = NAND(notN25, YQ2) · 12/13/11 notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | 1/2/3 N45 = NAND(XQ0, YQ0) · 4/5/6 notN45 = NAND(N45, N45) · 9/10/8 N47 = NAND(WINDOW, origin) · 12/13/11 notN47 = NAND(N47, N47) | — | timenand125V |
| timenand13 | 1/2/3 HOME = NAND(N47, N47) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand135V |
| timeff1 | 1/2/3/4/5/6 XCLKreq samples 5V on XCLKClean rise. /CLR notN5, /PRE high, complement notXCLKreq · 13/12/11/10/9/8 YCLKreq samples 5V on YCLKClean rise. /CLR notN5, /PRE high, complement notYCLKreq | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 Xarmed samples XCLKreq on START rise. /CLR RUN, /PRE high, complement notXarmed · 13/12/11/10/9/8 Yarmed samples YCLKreq on START rise. /CLR RUN, /PRE high, complement notYarmed | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 origin samples notN45 on JUDGE rise. /CLR RUN, /PRE high, complement notorigin | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff35V |
| timetime1 | 13/1/2/3/14/15 WINDOW on REPORT rise at B, A low, /CLR RUN, inverse notWINDOW · 5/9/10/11/6/7 Xwrap on XQ3 rise at B, A low, /CLR RUN, inverse notXwrap | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 Ywrap on YQ3 rise at B, A low, /CLR RUN, inverse notYwrap | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| timecount1 | 14/13/15/3/2/4 Clock notN27, inhibit GND, reset N29. Q0…2 are XQ0…2. Pin 7 XQ3 triggers wrap, Q4…9 and carry open | — | timecount15V |
| timecount2 | 14/13/15/3/2/4 Clock notN36, inhibit GND, reset N38. Q0…2 are YQ0…2. Pin 7 YQ3 triggers wrap, Q4…9 and carry open | — | timecount25V |
| pathmux1 | 3/1/2 XCVleg0 protected source through switch high on notN30 to XCV bus · 14/16/15 XCVleg1 protected source through switch high on notN32 to XCV bus · 11/9/10 XCVleg2 protected source through switch high on notN34 to XCV bus · 6/8/7 YCVleg0 protected source through switch high on notN39 to YCV bus | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 YCVleg1 protected source through switch high on notN41 to YCV bus · 14/16/15 YCVleg2 protected source through switch high on notN43 to YCV bus | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathamp1 | 1/2/3 XCV from + XCV bus and − XCV unity feedback · 7/6/5 YCV from + YCV bus and − YCV unity feedback · 8/9/10 SUM from + SUM node and − SUM unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| handsamp1 | 1/2/3 ROW1 B from + ROW1 wiper and − ROW1 E · 7/6/5 ROW1 from + ROW1 wiper and − ROW1 unity feedback · 8/9/10 ROW2 B from + ROW2 wiper and − ROW2 E · 14/13/12 ROW2 from + ROW2 wiper and − ROW2 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 ROW3 B from + ROW3 wiper and − ROW3 E · 7/6/5 ROW3 from + ROW3 wiper and − ROW3 unity feedback · 8/9/10 COL1 B from + COL1 wiper and − COL1 E · 14/13/12 COL1 from + COL1 wiper and − COL1 unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 COL2 B from + COL2 wiper and − COL2 E · 7/6/5 COL2 from + COL2 wiper and − COL2 unity feedback · 8/9/10 COL3 B from + COL3 wiper and − COL3 E · 14/13/12 COL3 from + COL3 wiper and − COL3 unity feedback | — | handsamp3VCC, handsamp3VEE |
