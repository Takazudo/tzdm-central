# P011-Core · Elastic Offbeat

Patch DOWN to a kick and UP to a rim. Sweep LATE with MOVE empty.

**Physical hold · hardware tests NOT RUN.** [Electrical assumptions and source review](evidence.md) · [Grouped parts](P011-Core-bom.md) · [Expanded CSV](P011-Core.csv)

## Playing states

Independent change from Core · original control set

| Condition | Response |
| --- | --- |
| Timing | After a boundary, hold the new target during erase. UP fires once between the floor and ceiling. PAIR combines the two pulses. |
| Startup | POR holds reset. Start with a DOWN after the RUN delay. |
| Reset | RESET parks integrator and latches, mutes both hits and starts a new phrase on release. |
| Simultaneous | Reset wins. Changes inside the aperture can belong to either beat. Set RATE independently of MOVE. |
| Clipping | Limit the held target to 4.49…95.51% using two extra comparators. Excess input can saturate the adder. |
| Inactive | Empty MOVE contributes zero. At rest UP is low. |
| Failure | A live threshold could lose a stroke or retrigger a drum. Ignore signals under rail loss or overdrive. |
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
  hands -->|"MOVE · buffered external voltage"| path
  path -->|"negMove · inverting track drive"| hands
  rack -->|"GND, VCC, VEE, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"RESET · 5 V receiver"| time
  hands -->|"RATE, LATE, DEPTH · buffered settings"| path
  time -->|"DOWN, UP, PAIR · 5 V logic"| send
  path -->|"RAMP · analog voltage"| send
  path -->|"full, passed, lateEnough, latest · pulled collectors"| time
  time -->|"erase, STOP, enabled slope · 5 V gates"| path
```

| Block | Purpose | Behavior | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect and distribute rack power | Generate logic and bipolar references | Shrouded header, diodes, fuses, filtering, regulator and precision reference | 27 |
| hands | Read RATE, LATE, DEPTH, MOVE, RESET | Condition patch inputs and isolate wipers | Track followers, red level lamps and hysteretic receivers | 31 |
| time | Start one erase aperture per beat and allow only one displaced hit | After a boundary, hold the new target during erase. UP fires once between the floor and ceiling. PAIR combines the two pulses. | Schmitt qualification, triggered windows and resettable registers | 58 |
| path | Displace the second drum while maintaining the first | Integrate a tempo current, sample a displaced threshold and remember its first crossing. | Rising current ramp, sampled target and three bounded crossing tests | 49 |
| send | Drive DOWN, UP, PAIR, RAMP | Isolate each patch load | Dual feedback for CV, local unity feedback for pulses, independent tip limits | 15 |

| Crossing | Plug and socket | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | MOVE, NC, NC |
| mate3 | mate3.plug ↔ mate3.socket | negMove, NC, NC |
| mate4 | mate4.plug ↔ mate4.socket | GND, VCC, VEE |
| mate7 | mate7.plug ↔ mate7.socket | 5V, CREF, +REF |
| mate11 | mate11.plug ↔ mate11.socket | RESET, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | RATE, LATE, DEPTH |
| mate15 | mate15.plug ↔ mate15.socket | DOWN, UP, PAIR |
| mate18 | mate18.plug ↔ mate18.socket | RAMP, NC, NC |

## Controls and ports

Switch legends run from open to grounded sense. Test lever direction before committing artwork.

| Source | Legend | Role | Priority | Action | Range | Normal | Load | Lamp or throws | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sRATE | RATE | unipolar fader | secondary | Increase ramp slope | ≈0.51…5.61 Hz free | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sRATE.panel |
| sLATE | LATE | unipolar fader | live | Move the second attack later | 0…1 cycle fraction before limiting | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sLATE.panel |
| bDEPTH | DEPTH | centre click | live | Scale MOVE at the centre click, null at zero | −1…0…+1 | As set, clockwise increases | High impedance follower | — | partbDEPTH |
| iMOVE | MOVE | input | patch | Apply signed displacement through DEPTH | −2…+2 V | 0 V | 1 MΩ | — | iMOVE.panel |
| iRESET | RESET | input | patch | Inhibit events and reinitialise while high | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iRESET.panel |
| oDOWN | DOWN | output | patch | Mark the start | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oDOWN.panel |
| oUP | UP | output | patch | Trigger the displaced voice | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oUP.panel |
| oPAIR | PAIR | output | patch | Combine both attacks | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oPAIR.panel |
| oRAMP | RAMP | output | patch | Follow the rising beat phase | 0…5 V | Held at full after a missed clock, zero in reset | ≥100 kΩ, 0…10 nF | — | oRAMP.panel |

## Signal path and limiting case

The RATE voltage adds to 0.5 V through 100 kΩ and 1 MΩ legs with 51 kΩ feedback. The resulting −0.51(RATE + 0.5 V) drives 1 MΩ into the virtual earth of a 100 nF integrator. Slope is 2.55…28.05 V/s, so the full crossing takes 1.961…0.178 s before overhead. The full detector removes drive. A 22 kΩ / 100 nF shot discharges through 1.5 kΩ and a switch while the held target follows the buffered sum. Sample at the end of this aperture. At 2 Hz, set RATE near 1.47 V, then trim by ear or count periods. DOWN fires before erase. UP lasts about 700 µs.

The DEPTH track runs between inverted and direct MOVE, so its wiper nominally gives (2p − 1)MOVE. A 1% travel error at centre adds 40 mV for a 2 V input. The internal sum spans −2…7 V. Add equal +5 V legs to both comparison inputs, keeping them near 1.5…6 V. Independent 100 kΩ / 4.7 kΩ dividers set the earliest and latest crossings. A latched event prevents a second crossing from refiring UP. Hold leakage still moves the crossing, particularly below 1 Hz.

At 2 Hz a 12.43 mV/s storage loss can move UP by 0.62 ms. Discharge, threshold and switch errors add separately. A 1 ms change in DOWN while sweeping LATE points to coupling into RATE.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Midpoint delay | 1.54 + (500 − 1.54) × 0.5 | 250.77 ms | Nominal erase, stopped ramp during erase |
| Lamp allowance | 2 × 2.42 | 4.84 mA | 5.25 V / 2.178 kΩ rounded up, includes tracking indicator |
| Reference load | 2 × 0.625 + 0 × 0.063 + 1.1 | 2.35 mA | All tracks included even when driven by followers, plus inverter and bias reserve |
| Logic feed | 7 + 1 × 1.13 + 4 × 0.54 + 2 | 12.29 mA | Regulator overhead, input collectors, local collector and contact pulls, divider and switching allowance |
| Positive rail | 36.05 + 3 + 12.29 + 2.35 + 4.84 + 0 + 1.2 + 6 | 65.73 mA | Op amps and switches, comparator packages, logic, reference load, lamps, processor input, reference IQ and remaining signal loads |
| Negative rail | 36.05 + 8 | 44.05 mA | Dual-supply packages plus inversion and sinking allowance |

## Rejection experiment

A live threshold could lose a stroke or retrigger a drum.

Tune DOWN to 2 Hz. Hold LATE at a quarter, half and three quarters, then move across the running ramp.

Proposed pass condition · One UP per interval near 125, 250 and 375 ms within 5 ms after calibration. DOWN interval changes by less than 1 ms.

## Physical package ledger

180 proposed parts, 148 groups with open assembly, 8 mate pairs. Revisit these source codes for identity or qualification gaps · C151161, C155248, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626. See CSV for exact fields and resolutions.

| Instance | Allocated sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sRATE plus wiper, minus E, drive B · 7/6/5 hands/sLATE plus wiper, minus E, drive B · 8/9/10 hands/iMOVE sense follower, local feedback · 14/13/12 send/oDOWN plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oUP plus audio, unity feedback before limit · 7/6/5 send/oPAIR plus audio, unity feedback before limit · 8/9/10 send/oRAMP plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 RATE from + RATE wiper and − RATE unity feedback · 7/6/5 LATE from + LATE wiper and − LATE unity feedback · 8/9/10 DEPTH from + DEPTH wiper and − DEPTH unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 negMove from + GND and − negMove virtual ground · 7/6/5 slope from + GND and − slope virtual ground · 8/9/10 RAMP from + ground and − RAMP minus · 14/13/12 sum from + GND and − sum virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 target from + GND and − target virtual ground · 7/6/5 held from + held memory and − held unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notRESET = NAND(RESET, RESET) · 9/10/8 STOP = NAND(POR, notRESET) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 notstartRC = NAND(startRC, startRC) · 4/5/6 start = NAND(notstartRC, notstartRC) · 9/10/8 notinitAckRC = NAND(initAckRC, initAckRC) · 12/13/11 initAck = NAND(notinitAckRC, notinitAckRC) | — | timenand25V |
| timenand3 | 1/2/3 notinitAck = NAND(initAck, initAck) · 4/5/6 N10 = NAND(RUN, notinitAck) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 notcycleAckRC = NAND(cycleAckRC, cycleAckRC) | — | timenand35V |
| timenand4 | 1/2/3 cycleAck = NAND(notcycleAckRC, notcycleAckRC) · 4/5/6 notcycleAck = NAND(cycleAck, cycleAck) · 9/10/8 N15 = NAND(RUN, notcycleAck) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(notcycle, notinit) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 DOWN = NAND(notN17, notN17) · 12/13/11 noteraseAckRC = NAND(eraseAckRC, eraseAckRC) | — | timenand55V |
| timenand6 | 1/2/3 eraseAck = NAND(noteraseAckRC, noteraseAckRC) · 4/5/6 noteraseAck = NAND(eraseAck, eraseAck) · 9/10/8 N23 = NAND(RUN, noteraseAck) · 12/13/11 notN23 = NAND(N23, N23) | — | timenand65V |
| timenand7 | 1/2/3 notDOWN = NAND(DOWN, DOWN) · 4/5/6 N26 = NAND(notDOWN, noterase) · 9/10/8 notN26 = NAND(N26, N26) · 12/13/11 N28 = NAND(RUN, start) | — | timenand75V |
| timenand8 | 1/2/3 notN28 = NAND(N28, N28) · 4/5/6 N30 = NAND(notN28, notN26) · 9/10/8 notN30 = NAND(N30, N30) · 12/13/11 notfull = NAND(full, full) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(notN30, notfull) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 N35 = NAND(RUN, noterase) · 12/13/11 notpassed = NAND(passed, passed) | — | timenand95V |
| timenand10 | 1/2/3 notlatest = NAND(latest, latest) · 4/5/6 N38 = NAND(notpassed, notlatest) · 9/10/8 N39 = NAND(lateEnough, N38) · 12/13/11 notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(notN30, notN39) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 notUPAckRC = NAND(UPAckRC, UPAckRC) · 12/13/11 UPAck = NAND(notUPAckRC, notUPAckRC) | — | timenand115V |
| timenand12 | 1/2/3 notUPAck = NAND(UPAck, UPAck) · 4/5/6 N46 = NAND(RUN, notUPAck) · 9/10/8 notN46 = NAND(N46, N46) · 12/13/11 N48 = NAND(notDOWN, notUP) | — | timenand125V |
| timenand13 | 1/2/3 notN48 = NAND(N48, N48) · 4/5/6 PAIR = NAND(notN48, notN48) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand135V |
| pathcmp1 | 1/2/3 full open collector, + RAMP and − +REF · 7/6/5 passed open collector, + at and − want | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 lateEnough open collector, + RAMP and − floor · 7/6/5 latest open collector, + RAMP and − ceiling | — | pathcmp2VCC |
| timeff1 | 1/2/3/4/5/6 initReq samples 5V on start rise. /CLR notN10, /PRE high, complement notinitReq · 13/12/11/10/9/8 cycleReq samples 5V on full rise. /CLR notN15, /PRE high, complement notcycleReq | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 eraseReq samples 5V on DOWN rise. /CLR notN23, /PRE high, complement noteraseReq · 13/12/11/10/9/8 fired samples 5V on notN41 rise. /CLR notN30, /PRE high, complement notfired | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 UPReq samples 5V on fired rise. /CLR notN46, /PRE high, complement notUPReq | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff35V |
| timetime1 | 13/1/2/3/14/15 init on initReq rising at B, A grounded, /CLR RUN, inverse notinit · 5/9/10/11/6/7 cycle on cycleReq rising at B, A grounded, /CLR RUN, inverse notcycle | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 erase on eraseReq rising at B, A grounded, /CLR RUN, inverse noterase · 5/9/10/11/6/7 UP on UPReq rising at B, A grounded, /CLR RUN, inverse notUP | — | timetime25V |
| pathmux1 | 3/1/2 slope through switch high on notN33 to RAMP feed · 14/16/15 RAMP discharge through switch high on N35 to RAMP minus · 11/9/10 held source through switch high on erase to held memory · 6/8/7 held initial source through switch high on STOP to held memory | — | pathmux1VCC, pathmux1VEE |
