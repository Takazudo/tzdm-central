# P022-Core · Downbeat Request

Raise ARM between kick pulses, leave it up and listen on PLAY. Patch LATE to a quieter voice so a missed cue becomes audible.

**Physical hold · hardware tests NOT RUN.** One proposed instrument for either Compact or Play. [Calculation basis and exact candidate review](engineering.md) · [Expanded parts](P022-Core.csv) · [Interfaces](interfaces.csv)

## Front and playing states

Stable IDs retain the original role. Switch positions read up then down. Unlisted functions from the other alternative are absent.

| ID | Legend | Action | Range or positions | Idle or default | Load | Lamp |
|---|---|---|---|---|---|---|
| iASK | ASK | Request on rise, no refresh while pending | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iBEAT | BEAT | Sample pending on rising edge | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iCANCEL | CANCEL | High clears pending and stops playback | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| sLENGTH | LENGTH | PLAY duration | 19–349 ms nominal upward, continuous without detent | Physical position, start at minimum | 10 kΩ track with integral lamp | Red intensity follows upward setting, independent of event state |
| sEXPIRE | EXPIRE | First beat deadline | 65–1163 ms nominal upward, continuous without detent | Physical position, start at minimum | 10 kΩ track with integral lamp | Red intensity follows upward setting, independent of event state |
| tARM | ARM | Manual request only on upward transition | ASK / REST | Start down, return down to rearm | 100 kΩ pull to 5 V, RC to Schmitt input | — |
| oPEND | PEND | High while waiting | 0 / 5 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |
| oPLAY | PLAY | Timed gate on an accepted beat | 0 / 5 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |
| oLATE | LATE | Short pulse when an unused request expires | 0 / 5 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |

| Condition | Response |
|---|---|
| Idle to pending | Separate ASK and debounced ARM edge pulses are ORed into request. D high latches PEND. Holding either cannot generate a new edge. Duplicate requests leave the ramp charging. |
| BEAT rising | Capture PEND AND playIdle. A delayed self-clear makes sample a short edge, take starts PLAY and clears PEND. |
| While playing | LENGTHDone clears PLAY. A beat inside PLAY is ignored. A fresh request may pend while playing. |
| No beat | EXPIREDone clears PEND and clocks lateEdge. LATE is masked by run. Wait for full discharge before another ASK. |

| Boundary | Contract |
|---|---|
| Timing | Hold each gate level ≥1 ms. Allow 8 ms recharge margin after a timer clears, and 25 ms between lever moves. LENGTH and EXPIRE are live thresholds. Nominal edge pulse 0.7 × 37.4 kΩ × 10 nF = 262 µs. |
| Startup | Ignore outputs during rail rise. READY rises after nominal 40.5 ms. Set contacts before power. No valid gate until settled. |
| Reset | CANCEL holds run low, asynchronously clearing request, capture and PLAY. Return ARM down to rearm. Leave ≥8 ms after release. |
| Simultaneous | CANCEL overrides. ASK and ARM edges coalesce. Require 1 ms separation from BEAT and expiry including propagation. Inside that aperture PLAY versus LATE is indeterminate, reject double indications on test. |
| Clipping | Only use stated jack ranges. Held highs cannot produce repeated rises. Excess voltage can inject rail current or saturate buffers. Live timing changes may cause immediate crossing. |
| Inactive | Ground-normal inputs, unloaded unused outputs. Inactive outputs target zero. |
| Failure | Loss of either analog rail or logic bias invalidates timers, gate levels and retained decisions. No brownout guarantee. |
| Recovery | Remove the fault, mute downstream, power down until storage is empty, restore both rails with inputs low and check startup. Repeat the test before use. |
| Impedance | Keep wipers, ramps, collector feedback and current inputs on Front. Protected rails and returns cross. Return each link via its own GND contact. |
| Depth with cable | Two boards. Estimate 10 + 1.6 + 12 + 1.6 + 18.1 = 43.3 mm behind panel with mated power. Allow another 10 mm nominal bend. Cable stiffness, post tolerance and actual stack depth unverified. |

## Paths and board roles

```mermaid
flowchart LR
  power["Rear · Accept rack power"]
  receive["Front · Recognize ASK, BEAT, CANCEL"]
  hand["Front · Set LENGTH, EXPIRE"]
  drive["Front · Drive PEND, PLAY, LATE"]
  decision["Front · Turn a pending fill into one beat opportunity"]
  inputJ["ASK, BEAT, CANCEL"] -->|gate levels| receive
  manual["LENGTH, EXPIRE ARM"] -->|movement| hand
  drive -->|limited outputs| outputJ["PEND, PLAY, LATE"]
  power -->|"VCC · protected rail"| receive
  power -->|"VEE · protected rail"| receive
  receive -->|"supplies · VCC, VEE and GND"| hand
  receive -->|"supplies · VCC, VEE and GND"| drive
  receive -->|"supplies · VCC, VEE, GND, 5V, CREF"| decision
  receive -->|"logic · 5V"| hand
  hand -->|"+REF · 5 V timing source"| decision
  receive -->|"ASK · conditioned edge or level, 5 V logic"| decision
  receive -->|"BEAT · conditioned edge or level, 5 V logic"| decision
  receive -->|"CANCEL · conditioned edge or level, 5 V logic"| decision
  hand -->|"LENGTH · buffered 0–5 V"| decision
  hand -->|"EXPIRE · buffered 0–5 V"| decision
  hand -->|"ARM · Schmitt high on up"| decision
  decision -->|"PEND · 0 / 5 V"| drive
  decision -->|"PLAY · 0 / 5 V"| drive
  decision -->|"LATE · 0 / 5 V"| drive
```

| Block | Board | Domain | Purpose | Behavior | Implementation |
|---|---|---|---|---|---|
| power | Rear | power | Accept rack power | Separate protected rails with local storage | Keyed 10-pin, two series barriers and two resettable fuses |
| receive | Front | mixed | Recognize ASK, BEAT, CANCEL | Compare against a shared filtered threshold | Ground normal, BAT54S clamp, LM393B positive feedback and local 5 V |
| hand | Front | mixed | Set LENGTH, EXPIRE | Separate manual changes from incoming triggers | Buffered timing tracks, REF5050, integral current feedback lamps and maintained contacts |
| drive | Front | analog | Drive PEND, PLAY, LATE | Isolate each patch lead | OPA4197 local feedback followed by individual 1.5 kΩ limits |
| decision | Front | mixed | Turn a pending fill into one beat opportunity | BEAT samples eligibility before clearing the stored request | HC Schmitt qualification, stored state and two separately discharged timing capacitors |

| Plug | Socket | Signals in contact order |
|---|---|---|
| pair1.plug | pair1.socket | VCC, VEE, GND |

ASKEdge uses ASK at B, A low and clear high. Take true Q. ARMEdge uses ARM at B, A low and clear high. Take true Q. take uses sample at B, A low and clear high. Take true Q. lateEdge uses EXPIREDone at B, A low and clear high. Take true Q.

## Calculated limits

| Quantity | Expression | Result | Basis |
|---|---|---|---|
| Expiry threshold at 500 ms | 5 × (1 − exp(−0.5/1)) | 1.96735 V | 1 MΩ, 1 µF nominal, 5 V source |
| Rising gate | 5 × 10/30 × 1.1 | 1.83333 V | Low collector ideal, source resistance negligible |
| Load ratio | 100 / (100 + 1.5) | 0.98522 V/V | Single 100 kΩ destination |
| Lamp bank | 2 × 5 / 2.2 | 4.54545 mA | All faders up, nominal current resistors |
| Positive rail | 3 × 6 + 4 × 0.8 + 2 × 3 + 20 + 6 + 0 + 0 | 53.2 mA | Quads, dual comparators, lamps with tracks, local 5 V branch, auxiliary, cell, processor |
| Negative rail magnitude | 3 × 6 + 6 + 0 | 24 mA | Quads, auxiliary and cell |
| Remaining positive budget | 96 − 53.2 | 42.8 mA | Provisional hot PTC screen at 50 °C, no fault |
| Small ramp maximum | −300 ln(1 − 1.1 / 1.6) | 348.94524 ms | 300 nF nominal, neglect bias |

ORing sustained ARM with ASK masks later requests. Each source needs its own edge detector.

## Test to reject the proposal

**Principal risk** · Setup or reset time at a beat may admit two fills.

Calibrate EXPIRE to 500 ms and LENGTH to 50 ms. ASK at 0 and 100 ms, beats at 200 and 400. ASK at 600, CANCEL at 650, beat at 800. ASK at 900 and wait 600 ms. Repeat first request with ARM held up.

**Pass condition** · PLAY at 200 only. One LATE near 1400 ms within ±5% after calibration. PEND low at the end.

## Physical packages and local support

Follow each named slot to the package terminals and bypass parts. The CSV also gives every passive terminal pair and the evidence for its selection.

| Package | Capacity | Used | Parked | Bypass |
|---|---|---|---|---|
| reg.ic | 1 | 1 logic | — | reg.ic.input, reg.ic.output |
| ref.ic | 1 | 1 reference | — | ref.ic.VCC |
| pool.Front.amp.1 | 4 | 1/2/3 hand/ref invert +REF to −REF, plus grounded, 7/6/5 hand/sLENGTH plus wiper, minus E, drive B, 8/9/10 hand/sEXPIRE plus wiper, minus E, drive B, 14/13/12 drive/oPEND plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 4 | 1/2/3 drive/oPLAY plus audio, unity feedback before limit, 7/6/5 drive/oLATE plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated, 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.pulse.1 | 2 | 13/1/2/3/14/15 decision/ASKEdge A low, B rising, clear high, true Q, 5/9/10/11/6/7 decision/ARMEdge A low, B rising, clear high, true Q | — | pool.Front.pulse.1.5V |
| pool.Front.pulse.2 | 2 | 13/1/2/3/14/15 decision/take A low, B rising, clear high, true Q, 5/9/10/11/6/7 decision/lateEdge A low, B rising, clear high, true Q | — | pool.Front.pulse.2.5V |
| pool.Front.cmp.1 | 2 | 1/2/3 receive/iASK plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 receive/iBEAT plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.cmp.2 | 2 | 1/2/3 receive/iCANCEL plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.Front.cmp.2.VCC |
| decision_cmp1 | 2 | 1/2/3 warm collector, minus CREF, plus POR, 7/6/5 EXPIREDone collector, minus EXPIRE target, plus EXPIRE ramp | — | decision_cmp1_VCC |
| decision_cmp2 | 2 | 1/2/3 LENGTHDone collector, minus LENGTH target, plus LENGTH ramp | 7/6/5 plus grounded, minus CREF, open collector | decision_cmp2_VCC |
| decision_nand1 | 4 | 1/2/3 cold = NAND(warm, warm), 4/5/6 ready = NAND(cold, cold), 9/10/8 noCancel = NAND(CANCEL, CANCEL), 12/13/11 notrun = NAND(ready, noCancel) | — | decision_nand1_5V |
| decision_nand2 | 4 | 1/2/3 run = NAND(notrun, notrun), 4/5/6 noASK = NAND(ASKEdge, ASKEdge), 9/10/8 noARM = NAND(ARMEdge, ARMEdge), 12/13/11 request = NAND(noASK, noARM) | — | decision_nand2_5V |
| decision_nand3 | 4 | 1/2/3 notallow = NAND(run, EXPIRERunning), 4/5/6 allow = NAND(notallow, notallow), 9/10/8 notpendingClearN = NAND(allow, keep), 12/13/11 pendingClearN = NAND(notpendingClearN, notpendingClearN) | — | decision_nand3_5V |
| decision_nand4 | 4 | 1/2/3 beatLow = NAND(BEAT, BEAT), 4/5/6 beatClock = NAND(beatLow, beatLow), 9/10/8 noteligible = NAND(PEND, playIdle), 12/13/11 eligible = NAND(noteligible, noteligible) | — | decision_nand4_5V |
| decision_nand5 | 4 | 1/2/3 beforeAck = NAND(delayed, delayed), 4/5/6 notsampleClearN = NAND(allow, beforeAck), 9/10/8 sampleClearN = NAND(notsampleClearN, notsampleClearN), 12/13/11 notplayClearN = NAND(run, LENGTHRunning) | — | decision_nand5_5V |
| decision_nand6 | 4 | 1/2/3 playClearN = NAND(notplayClearN, notplayClearN), 4/5/6 keep = NAND(take, take), 9/10/8 EXPIRERunning = NAND(EXPIREDone, EXPIREDone), 12/13/11 LENGTHRunning = NAND(LENGTHDone, LENGTHDone) | — | decision_nand6_5V |
| decision_nand7 | 4 | 1/2/3 notLATE = NAND(run, lateEdge), 4/5/6 LATE = NAND(notLATE, notLATE) | 9/10/8 inputs grounded, output open, 12/13/11 inputs grounded, output open | decision_nand7_5V |
| decision_ff1 | 2 | 1/2/3/4/5/6 pendingClearN, high, request, high, PEND, empty, 13/12/11/10/9/8 sampleClearN, eligible, beatClock, high, sample, isolated | — | decision_ff1_5V |
| decision_ff2 | 2 | 1/2/3/4/5/6 playClearN, high, take, high, PLAY, playIdle | 13/12/11/10/9/8 preset and clear high, D and clock low, outputs open | decision_ff2_5V |
| hand_amp1 | 4 | 1/2/3 EXPIRE wiper unity follower to EXPIRE setting, 7/6/5 LENGTH wiper unity follower to LENGTH setting | 8/9/10 plus grounded, local unity, unloaded, 14/13/12 plus grounded, local unity, unloaded | hand_amp1_VCC, hand_amp1_VEE |
| decision_mux1 | 4 | 3/1/2 EXPIRE dump, empty, GND, 14/16/15 LENGTH dump, playIdle, GND | 11/9/10 ground all three, 6/8/7 ground all three | decision_mux1_VCC, decision_mux1_VEE |
| hand_nand1 | 4 | 1/2/3 ARM = NAND(ARM filter, ARM filter) | 4/5/6 inputs grounded, output open, 9/10/8 inputs grounded, output open, 12/13/11 inputs grounded, output open | hand_nand1_5V |

## P022-Core · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rear | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | rack.bus | assembly, manufacturer evidence, key |
| Rear | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | rack.VCCD, rack.VEED | assembly |
| Rear | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | rack.VCCF, rack.VEEF | assembly, manufacturer evidence |
| Rear | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | rack.VCCC, rack.VEEC | assembly |
| Front | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | reg.filter | assembly |
| Front | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | reg.ic | assembly |
| Front | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reg.ic.input | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | reg.ic.output, ref.ic.VCC | assembly |
| Front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | trip.top | assembly |
| Front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | trip.foot | assembly |
| Front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | trip.filter | assembly |
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| Front | pulse timing R | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 4 | ASKEdge.timing, ARMEdge.timing, take.timing, lateEdge.timing | assembly |
| Front | pulse timing C | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 4 | ASKEdge.timecap, ARMEdge.timecap, take.timecap, lateEdge.timecap | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iASK.panel, iBEAT.panel, iCANCEL.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 3 | iASK.load, iBEAT.load, iCANCEL.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 3 | iASK.series, iBEAT.series, iCANCEL.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 3 | iASK.clamp, iBEAT.clamp, iCANCEL.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iASK.hyst, iBEAT.hyst, iCANCEL.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iASK.pull, iBEAT.pull, iCANCEL.pull | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 2 | sLENGTH.panel, sEXPIRE.panel | assembly, lamp |
| Front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 2 | sLENGTH.sense, sEXPIRE.sense | assembly |
| Front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 2 | sLENGTH.reverse, sEXPIRE.reverse | assembly, manufacturer evidence |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oPEND.panel, oPLAY.panel, oLATE.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oPEND.limit, oPLAY.limit, oLATE.limit | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | pair1.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 1 | pair1.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 8 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.pulse.1.5V, pool.Front.pulse.2.5V, pool.Front.cmp.1.VCC, pool.Front.cmp.2.VCC | assembly |
| Front | pulse | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 2 | pool.Front.pulse.1, pool.Front.pulse.2 | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 2 | pool.Front.cmp.1, pool.Front.cmp.2 | assembly |
| Front | startup delay | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | readyR | assembly |
| Front | startup delay | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | readyC | assembly |
| Front | restart discharge | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | readyD | assembly, suffix |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | warmBias | assembly |
| Front | sample hold | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | captureR | assembly |
| Front | sample hold | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | captureC | assembly |
| Front | threshold shaping | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | EXPIRESet | assembly |
| Front | threshold shaping | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | EXPIREFloor | assembly |
| Front | threshold shaping | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | EXPIRECeiling | assembly |
| Front | timebase | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | EXPIREFeed | assembly |
| Front | elapsed charge | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | EXPIRETime0 | assembly |
| Front | discharge limit | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | EXPIREDump | assembly, application |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | EXPIREDoneBias | assembly |
| Front | threshold shaping | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LENGTHSet | assembly |
| Front | threshold shaping | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | LENGTHFloor | assembly |
| Front | threshold shaping | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | LENGTHCeiling | assembly |
| Front | timebase | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | LENGTHFeed | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | LENGTHTime0 | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | LENGTHTime1 | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | LENGTHTime2 | assembly |
| Front | discharge limit | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | LENGTHDump | assembly, application |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LENGTHDoneBias | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tARM | assembly, manufacturer evidence, contacts |
| Front | switch surge limit | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ARMContact | assembly |
| Front | switch idle | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | ARMPull | assembly |
| Front | contact filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | ARMCap | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_cmp1_VCC | assembly |
| Front | decision cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | decision_cmp1 | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_cmp2_VCC | assembly |
| Front | decision cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | decision_cmp2 | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand1_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand1 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand2_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand2 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand3_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand3 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand4_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand4 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand5_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand5 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand6_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand6 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_nand7_5V | assembly |
| Front | decision nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | decision_nand7 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_ff1_5V | assembly |
| Front | decision ff | dual rising-edge D register with asynchronous preset and clear | parameter limits at specified supply and temperature | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | decision_ff1 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_ff2_5V | assembly |
| Front | decision ff | dual rising-edge D register with asynchronous preset and clear | parameter limits at specified supply and temperature | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | decision_ff2 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_amp1_VCC | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_amp1_VEE | assembly |
| Front | hand amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | hand_amp1 | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_mux1_VCC | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_mux1_VEE | assembly |
| Front | decision mux | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | decision_mux1 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_nand1_5V | assembly |
| Front | hand nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | hand_nand1 | assembly, application |

Proposed fitted total 132

- Separate finish · 3 × Black nut and silver 6 × 9 × 0.5 washer
- Separate finish · 3 × Red nut and silver 6 × 9 × 0.5 washer
- Separate finish · 1 × Lever washer, nut and 1.4 mm spacer set
- Separate mechanical · 1 × Grounded 1.5 mm black 3U panel
- Separate mechanical · 4 × 12 mm removable insulating standoff
- Separate mechanical · 8 × Stack screw
- Separate mechanical · 2 × Rack screw and washer set
- Separate lead · 1 × Shrouded rack ribbon
