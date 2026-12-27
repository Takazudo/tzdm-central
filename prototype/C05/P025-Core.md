# P025-Core · Gate Vote

Route four held gates to a chorus and watch COUNT as USE3 drops out. Raise NEED from two to three without changing the four masks.

**Physical hold · hardware tests NOT RUN.** One proposed instrument for either Compact or Play. [Calculation basis and exact candidate review](engineering.md) · [Expanded parts](P025-Core.csv) · [Interfaces](interfaces.csv)

## Front and playing states

Stable IDs retain the original role. Switch positions read up then down. Unlisted functions from the other alternative are absent.

| ID | Legend | Action | Range or positions | Idle or default | Load | Lamp |
|---|---|---|---|---|---|---|
| iG1 | G1 | Vote 1 high level | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iG2 | G2 | Vote 2 high level | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iG3 | G3 | Vote 3 high level | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iG4 | G4 | Vote 4 high level | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| sDWELL | DWELL | Continuous qualification | 19–349 ms nominal upward, continuous without detent | Physical position, start at minimum | 10 kΩ track with integral lamp | Red intensity follows upward setting, independent of event state |
| sHANG | HANG | Hold after a drop | 19–349 ms nominal upward, continuous without detent | Physical position, start at minimum | 10 kΩ track with integral lamp | Red intensity follows upward setting, independent of event state |
| kNEED | NEED | Choose required count, boundaries 20%, 50%, 80% | 1 / 2 / 3 / 4 marked regions clockwise, continuous without detent | Physical position, start at minimum | 100 kΩ buffered track | — |
| tUSE1 | USE1 | Mask voter 1 | IN / OUT | Read stable contact, down selects OUT | 100 kΩ pull to 5 V, RC to Schmitt input | — |
| tUSE2 | USE2 | Mask voter 2 | IN / OUT | Read stable contact, down selects OUT | 100 kΩ pull to 5 V, RC to Schmitt input | — |
| tUSE3 | USE3 | Mask voter 3 | IN / OUT | Read stable contact, down selects OUT | 100 kΩ pull to 5 V, RC to Schmitt input | — |
| tUSE4 | USE4 | Mask voter 4 | IN / OUT | Read stable contact, down selects OUT | 100 kΩ pull to 5 V, RC to Schmitt input | — |
| oCOUNT | COUNT | Average of four enabled logic decisions | 0 to 5 V in nominal 1.25 V steps before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |
| oGROUP | GROUP | Qualified gate with delayed release | 0 / 5 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |
| oJOIN | JOIN | Short pulse only on GROUP rise | 0 / 5 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |

| Condition | Response |
|---|---|
| Count | Average live enabled highs. Qualify when COUNT exceeds the dial threshold. |
| Below quorum | Dump DWELL immediately. If open, charge HANG until expiry drops GROUP. |
| Valid | Charge DWELL from empty. At the crossing set GROUP and pulse JOIN. Recovery during HANG cancels release without a second JOIN. |

| Boundary | Contract |
|---|---|
| Timing | Require ≥8 ms invalid to erase charge and ≥8 ms recovery to reset release. Allow ≥25 ms for a lever. JOIN nominal 262 µs. Keep NEED away from boundaries. |
| Startup | Ignore outputs during rail rise. READY rises after nominal 40.5 ms. Set contacts before power. No valid gate until settled. |
| Reset | Power-on holds GROUP low and discharges both timing nodes. Already-high enabled votes qualify only after readiness. |
| Simultaneous | Masks remain live. Near-simultaneous changes settle as a new level. Check transient losses at the dwell boundary. |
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
  receive["Front · Recognize G1, G2, G3, G4"]
  hand["Front · Set DWELL, HANG, NEED"]
  drive["Front · Drive COUNT, GROUP, JOIN"]
  decision["Front · Require uninterrupted quorum"]
  inputJ["G1, G2, G3, G4"] -->|gate levels| receive
  manual["DWELL, HANG, NEED USE1, USE2, USE3, USE4"] -->|movement| hand
  drive -->|limited outputs| outputJ["COUNT, GROUP, JOIN"]
  power -->|"VCC · protected rail"| receive
  power -->|"VEE · protected rail"| receive
  receive -->|"supplies · VCC, VEE and GND"| hand
  receive -->|"supplies · VCC, VEE and GND"| drive
  receive -->|"supplies · VCC, VEE, GND, 5V, CREF"| decision
  receive -->|"logic · 5V"| hand
  hand -->|"+REF · 5 V timing source"| decision
  receive -->|"G1 · conditioned edge or level, 5 V logic"| decision
  receive -->|"G2 · conditioned edge or level, 5 V logic"| decision
  receive -->|"G3 · conditioned edge or level, 5 V logic"| decision
  receive -->|"G4 · conditioned edge or level, 5 V logic"| decision
  hand -->|"DWELL · buffered 0–5 V"| decision
  hand -->|"HANG · buffered 0–5 V"| decision
  hand -->|"NEED · buffered 0–5 V"| decision
  hand -->|"USE1 · Schmitt high on up"| decision
  hand -->|"USE2 · Schmitt high on up"| decision
  hand -->|"USE3 · Schmitt high on up"| decision
  hand -->|"USE4 · Schmitt high on up"| decision
  decision -->|"COUNT · 0 to 5 V in nominal 1.25 V steps"| drive
  decision -->|"GROUP · 0 / 5 V"| drive
  decision -->|"JOIN · 0 / 5 V"| drive
```

| Block | Board | Domain | Purpose | Behavior | Implementation |
|---|---|---|---|---|---|
| power | Rear | power | Accept rack power | Separate protected rails with local storage | Keyed 10-pin, two series barriers and two resettable fuses |
| receive | Front | mixed | Recognize G1, G2, G3, G4 | Compare against a shared filtered threshold | Ground normal, BAT54S clamp, LM393B positive feedback and local 5 V |
| hand | Front | mixed | Set DWELL, HANG, NEED | Separate manual changes from incoming triggers | Buffered timing tracks, REF5050, integral current feedback lamps and maintained contacts |
| drive | Front | analog | Drive COUNT, GROUP, JOIN | Isolate each patch lead | OPA4197 local feedback followed by individual 1.5 kΩ limits |
| decision | Front | mixed | Require uninterrupted quorum | Four masked levels feed an equal-weight analog mean and separate attack and release timers | HC Schmitt qualification, stored state and two separately discharged timing capacitors |

| Plug | Socket | Signals in contact order |
|---|---|---|
| pair1.plug | pair1.socket | VCC, VEE, GND |

arrival uses GROUP at B, A low and clear high. Take true Q.

## Calculated limits

| Quantity | Expression | Result | Basis |
|---|---|---|---|
| First permitted opening | 90 + 20 + 100 | 210 ms | Fully reset dwell timer |
| Rising gate | 5 × 10/30 × 1.1 | 1.83333 V | Low collector ideal, source resistance negligible |
| Load ratio | 100 / (100 + 1.5) | 0.98522 V/V | Single 100 kΩ destination |
| Lamp bank | 2 × 5 / 2.2 | 4.54545 mA | All faders up, nominal current resistors |
| Positive rail | 4 × 6 + 4 × 0.8 + 2 × 3 + 20 + 6 + 0 + 0 | 59.2 mA | Quads, dual comparators, lamps with tracks, local 5 V branch, auxiliary, cell, processor |
| Negative rail magnitude | 4 × 6 + 6 + 0 | 30 mA | Quads, auxiliary and cell |
| Remaining positive budget | 96 − 59.2 | 36.8 mA | Provisional hot PTC screen at 50 °C, no fault |
| Small ramp maximum | −300 ln(1 − 1.1 / 1.6) | 348.94524 ms | 300 nF nominal, neglect bias |
| Three votes | 3 × 5 / 4 × 100 / 101.5 | 3.69458 V | Loaded COUNT at 5 V logic |

A single smoothed count can retain the first 90 ms and qualify too soon.

## Test to reject the proposal

**Principal risk** · Residual charge could shorten the second dwell.

Use all voters, NEED 3, DWELL calibrated to 100 ms, HANG 50 ms. Three highs 0–90 ms, two to 110, three to 300. Drop to two at 300.

**Pass condition** · No early GROUP. JOIN once and GROUP high at 210 ms, off at 350 ms within ±5% of calibrated intervals. Toggling USE3 changes COUNT by one vote.

## Physical packages and local support

Follow each named slot to the package terminals and bypass parts. The CSV also gives every passive terminal pair and the evidence for its selection.

| Package | Capacity | Used | Parked | Bypass |
|---|---|---|---|---|
| reg.ic | 1 | 1 logic | — | reg.ic.input, reg.ic.output |
| ref.ic | 1 | 1 reference | — | ref.ic.VCC |
| pool.Front.amp.1 | 4 | 1/2/3 hand/ref invert +REF to −REF, plus grounded, 7/6/5 hand/sDWELL plus wiper, minus E, drive B, 8/9/10 hand/sHANG plus wiper, minus E, drive B, 14/13/12 drive/oCOUNT plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 4 | 1/2/3 drive/oGROUP plus audio, unity feedback before limit, 7/6/5 drive/oJOIN plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated, 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.pulse.1 | 2 | 13/1/2/3/14/15 decision/arrival A low, B rising, clear high, true Q | 5/9/10/11/6/7 A, B and clear low, Q and /Q open, timing terminals isolated | pool.Front.pulse.1.5V |
| pool.Front.cmp.1 | 2 | 1/2/3 receive/iG1 plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 receive/iG2 plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.cmp.2 | 2 | 1/2/3 receive/iG3 plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 receive/iG4 plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.2.VCC |
| decision_cmp1 | 2 | 1/2/3 warm collector, minus CREF, plus POR, 7/6/5 enough collector, minus threshold, plus quorumSense | — | decision_cmp1_VCC |
| decision_cmp2 | 2 | 1/2/3 DWELLDone collector, minus DWELL target, plus DWELL ramp, 7/6/5 HANGDone collector, minus HANG target, plus HANG ramp | — | decision_cmp2_VCC |
| decision_nand1 | 4 | 1/2/3 cold = NAND(warm, warm), 4/5/6 ready = NAND(cold, cold), 9/10/8 notvote1 = NAND(G1, USE1), 12/13/11 vote1 = NAND(notvote1, notvote1) | — | decision_nand1_5V |
| decision_nand2 | 4 | 1/2/3 notvote2 = NAND(G2, USE2), 4/5/6 vote2 = NAND(notvote2, notvote2), 9/10/8 notvote3 = NAND(G3, USE3), 12/13/11 vote3 = NAND(notvote3, notvote3) | — | decision_nand2_5V |
| decision_nand3 | 4 | 1/2/3 notvote4 = NAND(G4, USE4), 4/5/6 vote4 = NAND(notvote4, notvote4), 9/10/8 notvalid = NAND(enough, ready), 12/13/11 valid = NAND(notvalid, notvalid) | — | decision_nand3_5V |
| decision_nand4 | 4 | 1/2/3 drop = NAND(valid, valid), 4/5/6 dumpDwell = NAND(ready, valid), 9/10/8 notfall = NAND(drop, GROUP), 12/13/11 fall = NAND(notfall, notfall) | — | decision_nand4_5V |
| decision_nand5 | 4 | 1/2/3 dumpHang = NAND(fall, fall), 4/5/6 HANGRunning = NAND(HANGDone, HANGDone), 9/10/8 notmaintain = NAND(ready, HANGRunning), 12/13/11 maintain = NAND(notmaintain, notmaintain) | — | decision_nand5_5V |
| decision_nand6 | 4 | 1/2/3 notcanSet = NAND(maintain, valid), 4/5/6 canSet = NAND(notcanSet, notcanSet), 9/10/8 setN = NAND(canSet, DWELLDone), 12/13/11 notJOIN = NAND(ready, arrival) | — | decision_nand6_5V |
| decision_nand7 | 4 | 1/2/3 JOIN = NAND(notJOIN, notJOIN) | 4/5/6 inputs grounded, output open, 9/10/8 inputs grounded, output open, 12/13/11 inputs grounded, output open | decision_nand7_5V |
| decision_amp1 | 4 | 1/2/3 mean unity follower to COUNT, 7/6/5 needTarget unity follower to threshold | 8/9/10 plus grounded, local unity, unloaded, 14/13/12 plus grounded, local unity, unloaded | decision_amp1_VCC, decision_amp1_VEE |
| hand_amp1 | 4 | 1/2/3 DWELL wiper unity follower to DWELL setting, 7/6/5 HANG wiper unity follower to HANG setting, 8/9/10 NEED wiper unity follower to dial | 14/13/12 plus grounded, local unity, unloaded | hand_amp1_VCC, hand_amp1_VEE |
| decision_mux1 | 4 | 3/1/2 DWELL dump, dumpDwell, GND, 14/16/15 HANG dump, dumpHang, GND | 11/9/10 ground all three, 6/8/7 ground all three | decision_mux1_VCC, decision_mux1_VEE |
| decision_ff1 | 2 | 1/2/3/4/5/6 maintain, low, low, setN, GROUP, isolated | 13/12/11/10/9/8 preset and clear high, D and clock low, outputs open | decision_ff1_5V |
| hand_nand1 | 4 | 1/2/3 USE1 = NAND(USE1 filter, USE1 filter), 4/5/6 USE2 = NAND(USE2 filter, USE2 filter), 9/10/8 USE3 = NAND(USE3 filter, USE3 filter), 12/13/11 USE4 = NAND(USE4 filter, USE4 filter) | — | hand_nand1_5V |

## P025-Core · proposed population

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
| Front | pulse timing R | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | arrival.timing | assembly |
| Front | pulse timing C | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | arrival.timecap | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | iG1.panel, iG2.panel, iG3.panel, iG4.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 4 | iG1.load, iG2.load, iG3.load, iG4.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 4 | iG1.series, iG2.series, iG3.series, iG4.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 4 | iG1.clamp, iG2.clamp, iG3.clamp, iG4.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 4 | iG1.hyst, iG2.hyst, iG3.hyst, iG4.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 4 | iG1.pull, iG2.pull, iG3.pull, iG4.pull | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 2 | sDWELL.panel, sHANG.panel | assembly, lamp |
| Front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 2 | sDWELL.sense, sHANG.sense | assembly |
| Front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 2 | sDWELL.reverse, sHANG.reverse | assembly, manufacturer evidence |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oCOUNT.panel, oGROUP.panel, oJOIN.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oCOUNT.limit, oGROUP.limit, oJOIN.limit | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | pair1.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 1 | pair1.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.pulse.1.5V, pool.Front.cmp.1.VCC, pool.Front.cmp.2.VCC | assembly |
| Front | pulse | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | pool.Front.pulse.1 | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 2 | pool.Front.cmp.1, pool.Front.cmp.2 | assembly |
| Front | startup delay | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | readyR | assembly |
| Front | startup delay | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | readyC | assembly |
| Front | restart discharge | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | readyD | assembly, suffix |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | warmBias | assembly |
| Front | equal contribution | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | weight1 | assembly |
| Front | equal contribution | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | weight2 | assembly |
| Front | equal contribution | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | weight3 | assembly |
| Front | equal contribution | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | weight4 | assembly |
| Front | guard extreme positions | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | needUpper | assembly |
| Front | guard extreme positions | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | needLower | assembly |
| Front | guard extreme positions | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | needDial | assembly |
| Front | threshold isolation | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | voteSense | assembly |
| Front | quorum hysteresis | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | voteHyst | assembly |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | enoughBias | assembly |
| Front | threshold shaping | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | DWELLSet | assembly |
| Front | threshold shaping | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | DWELLFloor | assembly |
| Front | threshold shaping | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | DWELLCeiling | assembly |
| Front | timebase | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | DWELLFeed | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | DWELLTime0 | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | DWELLTime1 | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | DWELLTime2 | assembly |
| Front | discharge limit | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | DWELLDump | assembly, application |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | DWELLDoneBias | assembly |
| Front | threshold shaping | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | HANGSet | assembly |
| Front | threshold shaping | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | HANGFloor | assembly |
| Front | threshold shaping | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | HANGCeiling | assembly |
| Front | timebase | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | HANGFeed | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HANGTime0 | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HANGTime1 | assembly |
| Front | elapsed charge | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HANGTime2 | assembly |
| Front | discharge limit | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | HANGDump | assembly, application |
| Front | collector bias | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | HANGDoneBias | assembly |
| Front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kNEED | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tUSE1 | assembly, manufacturer evidence, contacts |
| Front | switch surge limit | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | USE1Contact | assembly |
| Front | switch idle | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | USE1Pull | assembly |
| Front | contact filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | USE1Cap | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tUSE2 | assembly, manufacturer evidence, contacts |
| Front | switch surge limit | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | USE2Contact | assembly |
| Front | switch idle | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | USE2Pull | assembly |
| Front | contact filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | USE2Cap | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tUSE3 | assembly, manufacturer evidence, contacts |
| Front | switch surge limit | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | USE3Contact | assembly |
| Front | switch idle | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | USE3Pull | assembly |
| Front | contact filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | USE3Cap | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tUSE4 | assembly, manufacturer evidence, contacts |
| Front | switch surge limit | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | USE4Contact | assembly |
| Front | switch idle | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | USE4Pull | assembly |
| Front | contact filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | USE4Cap | assembly |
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
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_amp1_VCC | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_amp1_VEE | assembly |
| Front | decision amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | decision_amp1 | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_amp1_VCC | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_amp1_VEE | assembly |
| Front | hand amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | hand_amp1 | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_mux1_VCC | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_mux1_VEE | assembly |
| Front | decision mux | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | decision_mux1 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | decision_ff1_5V | assembly |
| Front | decision ff | dual rising-edge D register with asynchronous preset and clear | parameter limits at specified supply and temperature | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | decision_ff1 | assembly, application |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_nand1_5V | assembly |
| Front | hand nand | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | hand_nand1 | assembly, application |

Proposed fitted total 154

- Separate finish · 4 × Black nut and silver 6 × 9 × 0.5 washer
- Separate finish · 3 × Red nut and silver 6 × 9 × 0.5 washer
- Separate finish · 4 × Lever washer, nut and 1.4 mm spacer set
- Separate finish · 1 × Jtung LS10125ZW D insert with line opposite flat
- Separate mechanical · 1 × Grounded 1.5 mm black 3U panel
- Separate mechanical · 4 × 12 mm removable insulating standoff
- Separate mechanical · 8 × Stack screw
- Separate mechanical · 2 × Rack screw and washer set
- Separate lead · 1 × Shrouded rack ribbon
