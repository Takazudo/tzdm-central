# P013-Core · Trigger Fan

Place four percussion strokes at 10, 40, 20 and 60 ms and patch END as a cue.

**Physical hold · hardware tests NOT RUN.** [Electrical assumptions and source review](evidence.md) · [Grouped parts](P013-Core-bom.md) · [Expanded CSV](P013-Core.csv)

## Playing states

Independent change from Core · original control set

| Condition | Response |
| --- | --- |
| Timing | Allow 2 ms between strokes and ≥0.5 ms high and low. One 0.7 ms pulse per voice. END starts about 70 µs after the fourth flag. |
| Startup | Keep sweep at zero until a fresh STRIKE rise. |
| Reset | KILL immediately clears voices, timing, sweep and END. Release requires another stroke. |
| Simultaneous | KILL wins. A new STRIKE cancels pending events, ending any pulse still high so the same voice can fire again. Equal delays may start together. |
| Clipping | The sweep stops at +5 V. Endpoint resistors keep all four thresholds inside the ramp. Live moves can advance a pending event. |
| Inactive | No repeated events at the top. Moving a fired control does not rearm it. |
| Failure | An old pending crossing might survive a second strike. Ignore signals under rail loss or overdrive. |
| Recovery | Remove the fault, discharge both supplies, restore both rails and wait 1 s. Repeat reset and the first experiment. |
| Impedance | Keep wipers on front and timing, summing and storage nodes on engine. Check return currents and crossing capacitance. |
| Depth with cable | 10 mm front offset and 12 mm posts. Estimate 53 mm behind panel with bend. Reserve 5 mm extra pending cable and mate trials. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  time["engine · time · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, 5V, GND, +REF, −REF · supply"| path
  rack -->|"VCC, GND, 5V · supply"| time
  rack -->|"GND, VCC, VEE, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"STRIKE, KILL · 5 V receiver"| time
  hands -->|"DLY1, DLY2, DLY3, DLY4, RANGE · buffered settings"| path
  time -->|"ONE, TWO, THREE, FOUR, END · 5 V logic"| send
  time -->|"sweep enable and discharge · 5 V ramp controls"| path
  path -->|"past1…4 and atTop · 5 V crossings"| time
```

| Block | Purpose | Behavior | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect and distribute rack power | Generate logic and bipolar references | Shrouded header, diodes, fuses, filtering, regulator and precision reference | 27 |
| hands | Read DLY1, DLY2, DLY3, DLY4, RANGE, STRIKE, KILL | Condition patch inputs and isolate wipers | Track followers, red level lamps and hysteretic receivers | 41 |
| time | Remember each voice and reduce all four flags to one cue | Allow 2 ms between strokes and ≥0.5 ms high and low. One 0.7 ms pulse per voice. END starts about 70 µs after the fourth flag. | Schmitt qualification, triggered windows and resettable registers | 79 |
| path | Order four independent attacks from a common stroke | The falling edge of a discharge window arms a slope. Four crossing memories reject subsequent recrossings. | Inverted rate control, charging capacitor and biased delay comparators | 45 |
| send | Drive ONE, TWO, THREE, FOUR, END | Isolate each patch load | Dual feedback for CV, local unity feedback for pulses, independent tip limits | 15 |

| Crossing | Plug and socket | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | GND, VCC, VEE |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | STRIKE, KILL, NC |
| mate11 | mate11.plug ↔ mate11.socket | DLY1, DLY2, DLY3 |
| mate14 | mate14.plug ↔ mate14.socket | DLY4, RANGE, NC |
| mate16 | mate16.plug ↔ mate16.socket | ONE, TWO, THREE |
| mate19 | mate19.plug ↔ mate19.socket | FOUR, END, NC |

## Controls and ports

Switch legends run from open to grounded sense. Test lever direction before committing artwork.

| Source | Legend | Role | Priority | Action | Range | Normal | Load | Lamp or throws | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sDLY1 | DLY1 | unipolar fader | live | Delay ONE | 0.98…99.02% of sweep | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDLY1.panel |
| sDLY2 | DLY2 | unipolar fader | live | Delay TWO | 0.98…99.02% of sweep | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDLY2.panel |
| sDLY3 | DLY3 | unipolar fader | live | Delay THREE | 0.98…99.02% of sweep | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDLY3.panel |
| sDLY4 | DLY4 | unipolar fader | live | Delay FOUR | 0.98…99.02% of sweep | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDLY4.panel |
| kRANGE | RANGE | continuous | secondary | Lengthen the full sweep | 9.1…100 ms nominal | As set, clockwise increases | High impedance follower | — | kRANGE.panel |
| iSTRIKE | STRIKE | input | patch | Start four new delays on a rise | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iSTRIKE.panel |
| iKILL | KILL | input | patch | Clear pending events and pulses while high | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iKILL.panel |
| oONE | ONE | output | patch | Trigger after DLY1 | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oONE.panel |
| oTWO | TWO | output | patch | Trigger after DLY2 | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oTWO.panel |
| oTHREE | THREE | output | patch | Trigger after DLY3 | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oTHREE.panel |
| oFOUR | FOUR | output | patch | Trigger after DLY4 | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oFOUR.panel |
| oEND | END | output | patch | Mark the last of four crossings | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oEND.panel |

## Signal path and limiting case

A difference stage forms RANGE − 5 V. Add the −0.5 V equivalent through a 1 MΩ leg before restoring polarity. Through 1 MΩ into 10 nF the negative drive makes a full sweep in 50/(5.5 − RANGE) ms with RANGE in volts. Reload is 0.7 × 22 kΩ × 10 nF ≈ 154 µs. Each 10 kΩ setting arm meets two 1 MΩ legs to reference and ground, giving (p + 0.01)/1.02 of full scale. Set p = 1.02(t − 0.154)/100 − 0.01 for a desired t in ms at the slow end. Use about 9.04%, 39.64%, 19.24% and 60.04%.

On reload clear the four flags and clear active shots to create a low gap on immediate restrikes. Each fresh crossing sets its own flag even if the control moves back. An AND of all four flags passes through 100 kΩ and 1 nF before the END shot. Verify Schmitt delay with the actual thresholds. At minimum sweep a 49 mV margin above zero gives about 89 µs after reload before the first crossing. Independent resistor and capacitor tolerances can move absolute times by over 6% before drive error. Calibrate the timing experiment from the observed slope.

Four crossing flags must all clear before the new sweep. At 30 ms the old ONE and THREE have sounded. The replacement ONE and THREE land near 40 and 50 ms. Probe TWO and FOUR separately to reject false positives at similar times.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| New fourth event | 30 + 60 | 90 ms | Measured from the original strike, settings include reload |
| Lamp allowance | 4 × 2.42 | 9.68 mA | 5.25 V / 2.178 kΩ rounded up, includes tracking indicator |
| Reference load | 4 × 0.625 + 1 × 0.063 + 1.1 | 3.663 mA | All tracks included even when driven by followers, plus inverter and bias reserve |
| Logic feed | 7 + 2 × 1.13 + 5 × 0.54 + 2 | 13.96 mA | Regulator overhead, input collectors, local collector and contact pulls, divider and switching allowance |
| Positive rail | 36.05 + 4 + 13.96 + 3.663 + 9.68 + 0 + 1.2 + 6 | 74.553 mA | Dual-rail ICs including any divider, comparator packages, logic, reference load, lamps, processor input, reference IQ and remaining signal loads |
| Negative rail | 36.05 + 8 | 44.05 mA | Dual-supply packages plus inversion and sinking allowance |

## Rejection experiment

An old pending crossing might survive a second strike.

Tune using a 100 ms sweep and strike once. Strike again 30 ms into a new run.

Proposed pass condition · Hear ONE, THREE, TWO, FOUR within 2 ms of each setting then one END. No old event at 40 or 60 ms in the interrupted run.

## Physical package ledger

207 proposed parts, 161 groups with open assembly, 7 mate pairs. Revisit these codes and open qualification items · C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626. See CSV for exact fields and resolutions.

| Instance | Allocated sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sDLY1 plus wiper, minus E, drive B · 7/6/5 hands/sDLY2 plus wiper, minus E, drive B · 8/9/10 hands/sDLY3 plus wiper, minus E, drive B · 14/13/12 hands/sDLY4 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/kRANGE unity wiper buffer · 7/6/5 send/oONE plus audio, unity feedback before limit · 8/9/10 send/oTWO plus audio, unity feedback before limit · 14/13/12 send/oTHREE plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oFOUR plus audio, unity feedback before limit · 7/6/5 send/oEND plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iSTRIKE plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iKILL plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 DLY1 from + DLY1 wiper and − DLY1 unity feedback · 7/6/5 DLY2 from + DLY2 wiper and − DLY2 unity feedback · 8/9/10 DLY3 from + DLY3 wiper and − DLY3 unity feedback · 14/13/12 DLY4 from + DLY4 wiper and − DLY4 unity feedback | — | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notKILL = NAND(KILL, KILL) · 9/10/8 STOP = NAND(POR, notKILL) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 notreloadAckRC = NAND(reloadAckRC, reloadAckRC) · 4/5/6 reloadAck = NAND(notreloadAckRC, notreloadAckRC) · 9/10/8 notreloadAck = NAND(reloadAck, reloadAck) · 12/13/11 N8 = NAND(RUN, notreloadAck) | — | timenand25V |
| timenand3 | 1/2/3 notN8 = NAND(N8, N8) · 4/5/6 N10 = NAND(active, notreload) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 notatTop = NAND(atTop, atTop) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(notN10, notatTop) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 N15 = NAND(notN10, past1) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 notONEAckRC = NAND(ONEAckRC, ONEAckRC) · 4/5/6 ONEAck = NAND(notONEAckRC, notONEAckRC) · 9/10/8 notONEAck = NAND(ONEAck, ONEAck) · 12/13/11 N20 = NAND(notN10, notONEAck) | — | timenand55V |
| timenand6 | 1/2/3 notN20 = NAND(N20, N20) · 4/5/6 N22 = NAND(notN10, past2) · 9/10/8 notN22 = NAND(N22, N22) · 12/13/11 notTWOAckRC = NAND(TWOAckRC, TWOAckRC) | — | timenand65V |
| timenand7 | 1/2/3 TWOAck = NAND(notTWOAckRC, notTWOAckRC) · 4/5/6 notTWOAck = NAND(TWOAck, TWOAck) · 9/10/8 N27 = NAND(notN10, notTWOAck) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 N29 = NAND(notN10, past3) · 4/5/6 notN29 = NAND(N29, N29) · 9/10/8 notTHREEAckRC = NAND(THREEAckRC, THREEAckRC) · 12/13/11 THREEAck = NAND(notTHREEAckRC, notTHREEAckRC) | — | timenand85V |
| timenand9 | 1/2/3 notTHREEAck = NAND(THREEAck, THREEAck) · 4/5/6 N34 = NAND(notN10, notTHREEAck) · 9/10/8 notN34 = NAND(N34, N34) · 12/13/11 N36 = NAND(notN10, past4) | — | timenand95V |
| timenand10 | 1/2/3 notN36 = NAND(N36, N36) · 4/5/6 notFOURAckRC = NAND(FOURAckRC, FOURAckRC) · 9/10/8 FOURAck = NAND(notFOURAckRC, notFOURAckRC) · 12/13/11 notFOURAck = NAND(FOURAck, FOURAck) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(notN10, notFOURAck) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 N43 = NAND(done1, done2) · 12/13/11 notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | 1/2/3 N45 = NAND(notN43, done3) · 4/5/6 notN45 = NAND(N45, N45) · 9/10/8 N47 = NAND(notN45, done4) · 12/13/11 notN47 = NAND(N47, N47) | — | timenand125V |
| timenand13 | 1/2/3 notfinishRC = NAND(finishRC, finishRC) · 4/5/6 finish = NAND(notfinishRC, notfinishRC) · 9/10/8 N51 = NAND(notN10, finish) · 12/13/11 notN51 = NAND(N51, N51) | — | timenand135V |
| timenand14 | 1/2/3 notENDAckRC = NAND(ENDAckRC, ENDAckRC) · 4/5/6 ENDAck = NAND(notENDAckRC, notENDAckRC) · 9/10/8 notENDAck = NAND(ENDAck, ENDAck) · 12/13/11 N56 = NAND(notN10, notENDAck) | — | timenand145V |
| timenand15 | 1/2/3 notN56 = NAND(N56, N56) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand155V |
| timeff1 | 1/2/3/4/5/6 reloadReq samples 5V on STRIKE rise. /CLR notN8, /PRE high, complement notreloadReq · 13/12/11/10/9/8 active samples 5V on notreload rise. /CLR RUN, /PRE high, complement notactive | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 done1 samples 5V on notN15 rise. /CLR notN10, /PRE high, complement notdone1 · 13/12/11/10/9/8 ONEReq samples 5V on done1 rise. /CLR notN20, /PRE high, complement notONEReq | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 done2 samples 5V on notN22 rise. /CLR notN10, /PRE high, complement notdone2 · 13/12/11/10/9/8 TWOReq samples 5V on done2 rise. /CLR notN27, /PRE high, complement notTWOReq | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 done3 samples 5V on notN29 rise. /CLR notN10, /PRE high, complement notdone3 · 13/12/11/10/9/8 THREEReq samples 5V on done3 rise. /CLR notN34, /PRE high, complement notTHREEReq | — | timeff45V |
| timeff5 | 1/2/3/4/5/6 done4 samples 5V on notN36 rise. /CLR notN10, /PRE high, complement notdone4 · 13/12/11/10/9/8 FOURReq samples 5V on done4 rise. /CLR notN41, /PRE high, complement notFOURReq | — | timeff55V |
| timeff6 | 1/2/3/4/5/6 ENDReq samples 5V on notN51 rise. /CLR notN56, /PRE high, complement notENDReq | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff65V |
| timetime1 | 13/1/2/3/14/15 reload on reloadReq rising at B, A grounded, /CLR RUN, inverse notreload · 5/9/10/11/6/7 ONE on ONEReq rising at B, A grounded, /CLR notN10, inverse notONE | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 TWO on TWOReq rising at B, A grounded, /CLR notN10, inverse notTWO · 5/9/10/11/6/7 THREE on THREEReq rising at B, A grounded, /CLR notN10, inverse notTHREE | — | timetime25V |
| timetime3 | 13/1/2/3/14/15 FOUR on FOURReq rising at B, A grounded, /CLR notN10, inverse notFOUR · 5/9/10/11/6/7 END on ENDReq rising at B, A grounded, /CLR notN10, inverse notEND | — | timetime35V |
| pathamp1 | 1/2/3 reverseRate from + reverseRatehalf and − reverseRate minus · 7/6/5 rateP from + GND and − rateP virtual ground · 8/9/10 rateN from + GND and − rateN virtual ground · 14/13/12 sweep from + ground and − sweep minus | — | pathamp1VCC, pathamp1VEE |
| pathcmp1 | 1/2/3 atTop open collector, + sweep and − +REF · 7/6/5 past1 open collector, + sweep and − trip1 | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 past2 open collector, + sweep and − trip2 · 7/6/5 past3 open collector, + sweep and − trip3 | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 past4 open collector, + sweep and − trip4 | 7/6/5 plus ground, minus +REF, output isolated | pathcmp3VCC |
| pathmux1 | 3/1/2 rateN through switch high on notN13 to sweep feed · 14/16/15 sweep discharge through switch high on N10 to sweep minus | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
