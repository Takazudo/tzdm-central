# P014-Core · Gate Tailor

Play 40, 120 and 80 ms gates spaced 300 ms apart. Set FIRST to 60 ms at unity scale.

**Physical hold · hardware tests NOT RUN.** [Electrical assumptions and source review](evidence.md) · [Grouped parts](P014-Core-bom.md) · [Expanded CSV](P014-Core.csv)

## Playing states

Independent change from Core · original control set

| Condition | Response |
| --- | --- |
| Timing | Use ≥5 ms highs and ≥5 ms gaps. After a 1.54 ms loading interval the copied duration starts. CUT flags an interrupted copy. |
| Startup | Until the first completed interval, select FIRST. The first width still passes through SCALE. |
| Reset | RESET clears both ramps and memories. A level already high on release cannot complete a note without a new attack. |
| Simultaneous | Reset wins over attack. Sample old busy before discharging playback. At the exact expiry boundary CUT is indeterminate. |
| Clipping | Record at most CEIL. Playback extends to 300 ms with a minimum comparator floor near 4.3 ms. |
| Inactive | The last LEN remains available between strokes subject to drift. A stuck high reaches the ceiling but does not save. |
| Failure | A short gap can corrupt the held width or miss CUT. Ignore signals under rail loss or overdrive. |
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
  hands -->|"GATE, RESET · 5 V receiver"| time
  hands -->|"CEIL, SCALE, FIRST · buffered settings"| path
  time -->|"COPY, CUT · 5 V logic"| send
  path -->|"LEN · analog voltage"| send
  path -->|"basis · buffered scale endpoint"| hands
  time -->|"STOP, save, attack, busy, valid, charge and zero windows · 5 V gates"| path
  path -->|"within, aboveMin, finished · collector states"| time
```

| Block | Purpose | Behavior | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect and distribute rack power | Generate logic and bipolar references | Shrouded header, diodes, fuses, filtering, regulator and precision reference | 27 |
| hands | Read CEIL, SCALE, FIRST, GATE, RESET | Condition patch inputs and isolate wipers | Track followers, red level lamps and hysteretic receivers | 32 |
| time | Separate measurement, loading and expiry | Use ≥5 ms highs and ≥5 ms gaps. After a 1.54 ms loading interval the copied duration starts. CUT flags an interrupted copy. | Schmitt qualification, triggered windows and resettable registers | 60 |
| path | Copy the last complete width onto a new articulation | Integrate high time up to a ceiling, save on release, then play a separate ramp against a snapshot on the next rise. | Independent recording and playback capacitors, buffered sampled duration and limit comparators | 54 |
| send | Drive COPY, LEN, CUT | Isolate each patch load | Dual feedback for CV, local unity feedback for pulses, independent tip limits | 13 |

| Crossing | Plug and socket | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | GND, VCC, VEE |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | GATE, RESET, NC |
| mate11 | mate11.plug ↔ mate11.socket | CEIL, SCALE, FIRST |
| mate14 | mate14.plug ↔ mate14.socket | COPY, CUT, NC |
| mate16 | mate16.plug ↔ mate16.socket | LEN, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | basis, NC, NC |

## Controls and ports

Switch legends run from open to grounded sense. Test lever direction before committing artwork.

| Source | Legend | Role | Priority | Action | Range | Normal | Load | Lamp or throws | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kCEIL | CEIL | continuous | live | Cap measured duration | 8.98…200 ms | As set, clockwise increases | High impedance follower | — | kCEIL.panel |
| sSCALE | SCALE | unipolar fader | live | Scale the duration selected at the attack | 0.5…1.5× | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open. Full brightness follows basis | partsSCALE |
| sFIRST | FIRST | unipolar fader | secondary | Set substitute width before first release | 0…200 ms before scaling | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sFIRST.panel |
| iGATE | GATE | input | patch | Time the high interval and start a copy on each rise | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iGATE.panel |
| iRESET | RESET | input | patch | Inhibit events and reinitialise while high | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iRESET.panel |
| oCOPY | COPY | output | patch | Play the borrowed time | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oCOPY.panel |
| oLEN | LEN | output | patch | Read completed width at 25 mV/ms | 0…5 V | Hold last capture, zero before one exists | ≥100 kΩ, 0…10 nF | — | oLEN.panel |
| oCUT | CUT | output | patch | Indicate premature interruption | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oCUT.panel |

## Signal path and limiting case

Charge from −5 V through two 1 MΩ resistors into 100 nF. The recording and playback slopes are each 25 V/s nominal. The first falling within edge sets capped, removing charge until opened goes low. Raising CEIL again cannot resume integration. A lower CEIL reached mid-note freezes the existing value without discharging it. CEIL through 4.7 kΩ with 100 kΩ to +5 V gives (100 CEIL + 23.5)/104.7 V. At the next rise, use the chosen basis voltage across SCALE and add half the basis via a buffered divider. Store the result before starting playback. The playback peak is 7.5 V, leaving 3.8 V to the assumed rail. At 7.5 V into 1 kΩ peak dissipation is about 56.3 mW. The minimum of 5 × 2.2/102.2 V gives 4.31 ms. Triggering COPY directly from the live LEN would let the end of a short note change its own playback.

A 100 kΩ / 1 nF extension keeps record erase off across save handoffs. Reject any overlap at the fastest guard corner. The 22 kΩ / 100 nF attack lasts 1.54 ms nominal and also clears playback. Its 1.448 ms short corner exceeds the 1.353 ms required by the 1.5 kΩ playback erase. The 1 kΩ width store needs only 0.980 ms at the same assumed switch corner. An early attack samples busy before the short clear interval and reports CUT. The two independent RC products can scale duration by (1.01 × 1.05)/(0.99 × 0.95) = 1.128 before offsets. Reject a unit missing the width targets and measure both slopes before choosing a tighter capacitor grade. An attack arriving during save is outside the gap limit.

For 120 ms at unity the adverse RC ratio alone permits 135.3 ms. The proposed ±12 ms test can reject a tolerance corner. At high CEIL measure the clipping knee independently from the playback slope.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Second stored voltage | 0.120 × 5 / (2 MΩ × 100 nF) | 3 V | Before comparator and hold errors |
| Lamp allowance | 2 × 2.42 | 4.84 mA | 5.25 V / 2.178 kΩ rounded up, includes tracking indicator |
| Reference load | 2 × 0.625 + 1 × 0.063 + 1.1 | 2.413 mA | All tracks included even when driven by followers, plus inverter and bias reserve |
| Logic feed | 7 + 2 × 1.13 + 3 × 0.54 + 2 | 12.88 mA | Regulator overhead, input collectors, local collector and contact pulls, divider and switching allowance |
| Positive rail | 36.15 + 3 + 12.88 + 2.413 + 4.84 + 0 + 1.2 + 6 | 66.483 mA | Dual-rail ICs including any divider, comparator packages, logic, reference load, lamps, processor input, reference IQ and remaining signal loads |
| Negative rail | 36.15 + 8 | 44.15 mA | Dual-supply packages plus inversion and sinking allowance |

## Rejection experiment

A short gap can corrupt the held width or miss CUT.

Use maximum CEIL. On a separate run shorten the third input to 20 ms at 600 ms, release at 620 and attack again at 630. Also raise CEIL from 40 to 120 ms after 60 ms of a 90 ms gate.

Proposed pass condition · Widths 60, 40 and 120 ms within 12 ms, allowing acquisition latency. The extra attack ends COPY and gives exactly one CUT. The ceiling test must retain 40 ms until release.

## Physical package ledger

186 proposed parts, 156 groups with open assembly, 7 mate pairs. Revisit these codes and open qualification items · C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, warm insulation. See CSV for exact fields and resolutions.

| Instance | Allocated sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kCEIL unity wiper buffer · 7/6/5 hands/sFIRST plus wiper, minus E, drive B · 8/9/10 send/oCOPY plus audio, unity feedback before limit · 14/13/12 send/oLEN plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oCUT plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iGATE plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 SCALE B from + SCALE wiper and − SCALE E · 7/6/5 SCALE from + SCALE wiper and − SCALE unity feedback · 8/9/10 FIRST from + FIRST wiper and − FIRST unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 notRESET = NAND(RESET, RESET) · 9/10/8 STOP = NAND(POR, notRESET) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 notattackAckRC = NAND(attackAckRC, attackAckRC) · 4/5/6 attackAck = NAND(notattackAckRC, notattackAckRC) · 9/10/8 notattackAck = NAND(attackAck, attackAck) · 12/13/11 N8 = NAND(RUN, notattackAck) | — | timenand25V |
| timenand3 | 1/2/3 notN8 = NAND(N8, N8) · 4/5/6 N10 = NAND(seen, GATE) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 notsaveAckRC = NAND(saveAckRC, saveAckRC) | — | timenand35V |
| timenand4 | 1/2/3 saveAck = NAND(notsaveAckRC, notsaveAckRC) · 4/5/6 notsaveAck = NAND(saveAck, saveAck) · 9/10/8 N15 = NAND(RUN, notsaveAck) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(N10, notsave) · 4/5/6 notrecordGuardRC = NAND(recordGuardRC, recordGuardRC) · 9/10/8 recordGuard = NAND(notrecordGuardRC, notrecordGuardRC) · 12/13/11 notN17 = NAND(N17, N17) | — | timenand55V |
| timenand6 | 1/2/3 notrecordGuard = NAND(recordGuard, recordGuard) · 4/5/6 N22 = NAND(notN17, notrecordGuard) · 9/10/8 notwithin = NAND(within, within) · 12/13/11 N24 = NAND(notN10, within) | — | timenand65V |
| timenand7 | 1/2/3 notN24 = NAND(N24, N24) · 4/5/6 N26 = NAND(notN24, notcapped) · 9/10/8 notN26 = NAND(N26, N26) · 12/13/11 notN22 = NAND(N22, N22) | — | timenand75V |
| timenand8 | 1/2/3 N29 = NAND(finished, aboveMin) · 4/5/6 notN29 = NAND(N29, N29) · 9/10/8 notcheckOldRC = NAND(checkOldRC, checkOldRC) · 12/13/11 checkOld = NAND(notcheckOldRC, notcheckOldRC) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(wasBusy, checkOld) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 notCUTAckRC = NAND(CUTAckRC, CUTAckRC) · 12/13/11 CUTAck = NAND(notCUTAckRC, notCUTAckRC) | — | timenand95V |
| timenand10 | 1/2/3 notCUTAck = NAND(CUTAck, CUTAck) · 4/5/6 N38 = NAND(RUN, notCUTAck) · 9/10/8 notN38 = NAND(N38, N38) · 12/13/11 notstopAfterRC = NAND(stopAfterRC, stopAfterRC) | — | timenand105V |
| timenand11 | 1/2/3 stopAfter = NAND(notstopAfterRC, notstopAfterRC) · 4/5/6 notstopAfter = NAND(stopAfter, stopAfter) · 9/10/8 N43 = NAND(attack, notstopAfter) · 12/13/11 notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | 1/2/3 N45 = NAND(RUN, N29) · 4/5/6 notN45 = NAND(N45, N45) · 9/10/8 N47 = NAND(notN45, N43) · 12/13/11 notN47 = NAND(N47, N47) | — | timenand125V |
| timenand13 | 1/2/3 N49 = NAND(RUN, notattack) · 4/5/6 COPY = NAND(notbusy, notbusy) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand135V |
| timeff1 | 1/2/3/4/5/6 attackReq samples 5V on GATE rise. /CLR notN8, /PRE high, complement notattackReq · 13/12/11/10/9/8 seen samples 5V on GATE rise. /CLR RUN, /PRE high, complement notseen | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 saveReq samples 5V on N10 rise. /CLR notN15, /PRE high, complement notsaveReq · 13/12/11/10/9/8 valid samples 5V on notsave rise. /CLR RUN, /PRE high, complement notvalid | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 capped samples 5V on notwithin rise. /CLR notN10, /PRE high, complement notcapped · 13/12/11/10/9/8 wasBusy samples busy on GATE rise. /CLR RUN, /PRE high, complement notwasBusy | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 CUTReq samples 5V on notN33 rise. /CLR notN38, /PRE high, complement notCUTReq · 13/12/11/10/9/8 busy samples 5V on notattack rise. /CLR notN47, /PRE high, complement notbusy | — | timeff45V |
| timetime1 | 13/1/2/3/14/15 attack on attackReq rising at B, A grounded, /CLR RUN, inverse notattack · 5/9/10/11/6/7 save on saveReq rising at B, A grounded, /CLR RUN, inverse notsave | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 CUT on CUTReq rising at B, A grounded, /CLR RUN, inverse notCUT | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathcmp1 | 1/2/3 within open collector, + limit and − record · 7/6/5 finished open collector, + playback and − width | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 aboveMin open collector, + playback and − minimum | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| pathmux1 | 3/1/2 -REF through switch high on notN26 to record feed · 14/16/15 record discharge through switch high on notN22 to record minus · 11/9/10 LEN source through switch high on save to LEN memory · 6/8/7 LEN initial source through switch high on STOP to LEN memory | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 basisH through switch high on valid to basis input · 14/16/15 basisL through switch high on notvalid to basis input · 11/9/10 width source through switch high on attack to width memory · 6/8/7 width initial source through switch high on STOP to width memory | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 -REF through switch high on busy to playback feed · 14/16/15 playback discharge through switch high on N49 to playback minus | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathamp1 | 1/2/3 record from + ground and − record minus · 7/6/5 LEN from + LEN memory and − LEN unity feedback · 8/9/10 basis from + basis input and − basis unity feedback · 14/13/12 baseHalf from + half and − baseHalf unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 negative from + GND and − negative virtual ground · 7/6/5 goal from + GND and − goal virtual ground · 8/9/10 width from + width memory and − width unity feedback · 14/13/12 playback from + ground and − playback minus | — | pathamp2VCC, pathamp2VEE |
