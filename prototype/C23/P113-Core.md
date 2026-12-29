# P113-Core · Patina

**Proposal on physical hold. Hardware tests NOT RUN.** One population for Compact and Play.

Charge all four taps and stop the clock. Sweep only LOSS4 while a sustained chord is fading.

## Playing states

Change one tail with LOAD patched. LOAD high tracks IN in the current cell after the break. Release isolates the source. Each return resistor continues to drain toward its buffered wiper, even when the wheel stops.

| Event | Response |
| --- | --- |
| Timing | 20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address. Allow 0.5–1 ms blank on every clock and ≥2 ms tracking for a settled DC acquisition. |
| Startup | Disregard outputs during READY ramp. Require stable rails for 250 ms and a low clock for 10 ms. Address 4 parked until 1. Apply reset semantics on power-up. |
| Reset | Hold RST high ≥20 ms, wait ≥10 ms with CLK low after release. Inhibit tracking and discharge all four via separate dump resistors. LOAD may resume after first visit. |
| Simultaneous | RST above all. Clock blanks the charge path while changing lanes. Sample the continuing level after blank. |
| Clipping | 0–5 V operating range. No hard limiter at 5 V. Out-of-range values may propagate and saturate near protected rails. Exclude 12 V gates. After overload disconnect, reset and re-prime. |
| Inactive | Unselected track gates open. Individual taps remain live, selection bus returns through 1 MΩ during break. Loss continues with no clock. |
| Failure | Missing clock stops selection, not analog time. Slow supply dips can miscount or leave retained charge. Ignore outputs on rail loss. |
| Recovery | Restore both rails then reset with clock low. Verify discharged taps and first address before reconnecting destinations. |
| Impedance | Signal source ≤100 Ω into 1 MΩ. Gate shunt 100 kΩ with hysteresis. One load ≥100 kΩ and cable ≤500 pF per jack. |
| Depth with cable | Front controls and high impedance nodes, rear power and timing. 10 + 1.6 + 12 + 1.6 + 18.1 mm mated estimate plus ≈10 mm bend ≈53 mm. Engagement and cable uncertain. |

## Signal flow

```mermaid
flowchart LR
  I["IN buffer"] --> S["Four gated 1.5 kΩ feeds"] --> C["Four 100 nF cells"]
  C --> F["Four local followers"] --> O["CELL1–4"]
  F --> B["LOSS1–4 tracks and followers"] -->|1 MΩ each| C
  F --> M["Read switches"] --> R["READ"]
  T["CLK and RST · wheel"] --> M
  T --> G["One-hot after blank"] --> S
  L["LOAD"] --> G
  T --> Z["Four 10 kΩ dumps"] --> C
```

### Board interfaces

```mermaid
flowchart LR
  rack["Rear · Reject reverse power"]
  time["Rear · Choose the active lane"]
  sense["Front · Condition patch inputs"]
  hand["Front · Show which lane owns the beat"]
  route["Front · Transfer the active signal"]
  out["Front · Isolate cables"]
  rack -->|"5V, GND"| time
  rack -->|"VCC, VEE, GND, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, IN, CLK, LOAD"| route
  sense -->|"protected rails and return"| hand
  sense -->|"CLK, RST"| time
  route -->|"CELL1–4 and READ"| out
  time -->|"INIT, SEEN"| route
  time -->|"L1, L2, L3, L4"| hand
  hand -->|"L1–4, LOSS1–4"| route
  route -->|"CELL1–4"| hand
```

| Block | Board | Domain | Purpose | Behavior | Topology |
| --- | --- | --- | --- | --- | --- |
| rack | Rear | power | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | mixed | Choose the active lane | 20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address. | Decoded wheel, reset priority and qualified address |
| sense | Front | mixed | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | mixed | Show which lane owns the beat | Change one tail with LOAD patched | Independent red lamps, linear tracks and local control nodes |
| route | Front | mixed | Transfer the active signal | Read four continuously fading taps | Switched capacitors with buffered regenerative bleed |
| out | Front | analog | Isolate cables | CELL1–4 and READ | Local unity or split feedback, 1.5 kΩ series per jack |

## Front contract

| Stable ID | Print | Role | Function | Range | Normal or inactive | Load | Up / down or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | input | High resets and wins over clock | 0–5 V, level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iLOAD | LOAD | input | High admits IN for the active stage, including a stopped clock | 0–5 V, level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iIN | IN | input | Common buffered charge source | 0–5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oCELL1 | CELL1 | output | Continuously leaking value 1 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oCELL2 | CELL2 | output | Continuously leaking value 2 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oCELL3 | CELL3 | output | Continuously leaking value 3 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oCELL4 | CELL4 | output | Continuously leaking value 4 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oREAD | READ | output | Follow selected tap through the whole beat | 0–5 V | reset selects discharged tap 4 | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLOSS1 | LOSS1 | unipolar fader | Increase the loss rate of CELL1 | up from residual leak to nominal 100 ms time constant | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| sLOSS2 | LOSS2 | unipolar fader | Increase the loss rate of CELL2 | up from residual leak to nominal 100 ms time constant | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| sLOSS3 | LOSS3 | unipolar fader | Increase the loss rate of CELL3 | up from residual leak to nominal 100 ms time constant | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| sLOSS4 | LOSS4 | unipolar fader | Increase the loss rate of CELL4 | up from residual leak to nominal 100 ms time constant | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |

## Calculated limits

[Circuit derivation and component decisions](evidence.md#patina) · [Common limits](evidence.md#interfaces) · [Timing](evidence.md#analog-time)

| Check | Expression | Calculated | Assumptions |
| --- | --- | --- | --- |
| Worked visit | 4 exp(−0.1 × 1/0.1) at full loss | 1.4715 V | Ideal values for the patch below |
| Positive rail | 6×4 + 0.025×3 + 2 + 20 + 5 | 51.075 mA | Allocated ceilings in evidence.md, no continuous faults |
| Negative magnitude | 6×4 + 0.025×3 + 5 | 29.075 mA | Includes unused sections and load allowance |
| Hot positive reserve | 96 − positive demand − 12/1.485 | 36.844 mA | One grounded short, excludes inrush and capacitive peaks |
| One output fault | 24²/1485 | 0.38788 W | Opposing rail fault, check 0.5 W derating |
| Cable pole | 1515 × 500 pF | 0.7575 µs | Fast path, verify full loop stability separately |
| Break pulse | 0.7 × 100 kΩ × 10 nF | 700 µs | Typical coefficient. Check 500–1000 µs and wrap before release |
| Acquisition | (1515 + 355) × 105 nF | 196.35 µs | 355 Ω provisional switch bound. At least 2 ms on-time |
| Discharge | (10100 + 355) × 105 nF | 1.0978 ms | Worst modeled reset pole. RST high ≥20 ms |
| Half loss | 1 MΩ × 100 nF / 0.5 | 200 ms | Ideal exponential. End resistance and leakage limit minimum loss |
| Long tail error | 2 nA / 95 nF | 21.053 mV/s | Leakage scenario, separate from intended bleed |

## Falsifying experiment

**Largest risk** · Dirt or follower bias dominates the longest tail.

Charge at 4 V for 20 ms per lane. Use LOSS fractions 1, 0.5, 0.25 and 0. Measure from each local release and scan again without LOAD.

**Pass condition** · At 100 ms, ratios to initial tap ≈0.368/0.607/0.779/1 within 0.05. READ matches its tap within 25 mV after 2 ms.

## Interconnect and allocation

| From | To | Signal | Type | Pair |
| --- | --- | --- | --- | --- |
| rack | time | 5V | power | local |
| rack | time | GND | return | local |
| rack | sense | VCC | supply or return | link1 |
| rack | sense | VEE | supply or return | link1 |
| rack | sense | GND | supply or return | link2 |
| rack | sense | 5V | supply or return | link2 |
| sense | out | protected rails and return | power distribution | local |
| sense | route | protected rails and return | power distribution | local |
| sense | hand | protected rails and return | power distribution | local |
| sense | time | CLK | conditioned logic | link3 |
| sense | time | RST | conditioned logic | link3 |
| sense | route | IN | buffered analog | local |
| route | out | CELL1–4 and READ | analog or event | local |
| time | route | INIT | reset discharge | link4 |
| time | route | SEEN | first visit latch | link4 |
| time | hand | L1 | 5 V delayed make | link5 |
| time | hand | L2 | 5 V delayed make | link5 |
| time | hand | L3 | 5 V delayed make | link6 |
| time | hand | L4 | 5 V delayed make | link6 |
| hand | route | L1–4 | stage select | local |
| sense | route | CLK | raw conditioned rise | local |
| sense | route | LOAD | conditioned logic | local |
| route | hand | CELL1–4 | buffered taps | local |
| hand | route | LOSS1–4 | local bleed targets | local |
| rack | sense | GND | return | link1 |
| rack | sense | GND | return | link3 |
| rack | sense | GND | return | link4 |
| rack | sense | GND | return | link5 |
| rack | sense | GND | return | link6 |

| Package | Occupied terminals and functions | Parked | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.cmp.2 | 1/2/3 sense/iLOAD plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.Front.cmp.2.VCC |
| pool.Front.amp.1 | 1/2/3 sense/iIN sense follower, local feedback · 7/6/5 out/oCELL1 plus CV, split feedback at tip and driver · 8/9/10 out/oCELL2 plus CV, split feedback at tip and driver · 14/13/12 out/oCELL3 plus CV, split feedback at tip and driver | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oCELL4 plus CV, split feedback at tip and driver · 7/6/5 out/oREAD plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| wheel | 3 lane 4 · 2 lane 1 · 4 lane 2 · 7 lane 3 · 10 wrap | 1 isolated · 5 isolated · 6 isolated · 9 isolated · 11 isolated | wheelBy0 |
| blank | 13/1/2/3/14/15 BLANK / ground / CLK / RUNF / blank timing pair | 5/9/10/11/6/7 A B clear ground, outputs and timing pins open | blankBy0 |
| timenand1 | 1/2/3 RST / RST / /RST · 4/5/6 READY / /RST / INIT · 9/10/8 INIT / INIT / RUN · 12/13/11 WRAP / WRAP / /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN / /WRAP / RESET · 4/5/6 DELAY / DELAY / /DELAY · 9/10/8 CLK / CLK / /CLK · 12/13/11 /CLK / /DELAY / NOTLOW | — | timenand2By0 |
| timenand3 | 1/2/3 NOTLOW / NOTLOW / LOW · 4/5/6 LOW / RUN / /SET · 9/10/8 /SET / /ARM / ARM · 12/13/11 RUN / ARM / /ARM | — | timenand3By0 |
| timenand4 | 1/2/3 /DELAY / /DELAY / RAW · 4/5/6 RAW / ARM / /TICK · 9/10/8 /TICK / /TICK / TICK · 12/13/11 TICK / RUN / /HIT | — | timenand4By0 |
| timenand5 | 1/2/3 /HIT / /SEEN / SEEN · 4/5/6 RUN / SEEN / /SEEN · 9/10/8 Q1 / late1 / /L1 · 12/13/11 /L1 / /L1 / L1 | — | timenand5By0 |
| timenand6 | 1/2/3 Q2 / late2 / /L2 · 4/5/6 /L2 / /L2 / L2 · 9/10/8 Q3 / late3 / /L3 · 12/13/11 /L3 / /L3 / L3 | — | timenand6By0 |
| timenand7 | 1/2/3 Q0 / late4 / /L4 · 4/5/6 /L4 / /L4 / L4 | 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | timenand7By0 |
| routenand1 | 1/2/3 INIT / INIT / RUNF · 4/5/6 RUNF / SEEN / /ACTIVE · 9/10/8 /ACTIVE / /ACTIVE / ACTIVE · 12/13/11 ACTIVE / QUIET / /BEAT | — | routenand1By0 |
| routenand2 | 1/2/3 /BEAT / /BEAT / BEAT · 4/5/6 RUNF / RUNF / DUMP · 9/10/8 BEAT / LOAD / /TRACK · 12/13/11 /TRACK / /TRACK / TRACK | — | routenand2By0 |
| routenand3 | 1/2/3 L1 / TRACK / /G1 · 4/5/6 /G1 / /G1 / G1 · 9/10/8 L2 / TRACK / /G2 · 12/13/11 /G2 / /G2 / G2 | — | routenand3By0 |
| routenand4 | 1/2/3 L3 / TRACK / /G3 · 4/5/6 /G3 / /G3 / G3 · 9/10/8 L4 / TRACK / /G4 · 12/13/11 /G4 / /G4 / G4 | — | routenand4By0 |
| routemux1 | 3/1/2 feed1 / G1 / C1 · 14/16/15 C1 / DUMP / dump1 · 11/9/10 pick1 / L1 / READ · 6/8/7 feed2 / G2 / C2 | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 C2 / DUMP / dump2 · 14/16/15 pick2 / L2 / READ · 11/9/10 feed3 / G3 / C3 · 6/8/7 C3 / DUMP / dump3 | — | routemux2By0, routemux2By1 |
| routemux3 | 3/1/2 pick3 / L3 / READ · 14/16/15 feed4 / G4 / C4 · 11/9/10 C4 / DUMP / dump4 · 6/8/7 pick4 / L4 / READ | — | routemux3By0, routemux3By1 |
| routeC20573271 | 1/2/3 CELL1 unity, minus at output, plus C1 · 7/6/5 CELL2 unity, minus at output, plus C2 · 8/9/10 CELL3 unity, minus at output, plus C3 · 14/13/12 CELL4 unity, minus at output, plus C4 | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 bleed1 unity, minus at output, plus LOSS1 wiper · 7/6/5 bleed2 unity, minus at output, plus LOSS2 wiper · 8/9/10 bleed3 unity, minus at output, plus LOSS3 wiper · 14/13/12 bleed4 unity, minus at output, plus LOSS4 wiper | — | routeC20573272By0, routeC20573272By1 |

## Separate hardware

| Category | Item | Qty |
| --- | --- | --- |
| finish | Black jack nut and silver washer | 4 |
| finish | Red jack nut and silver washer | 5 |
| mechanical | Grounded 3U aluminium panel, 1.5 mm | 1 |
| mechanical | 12 mm insulated post | 4 |
| mechanical | Stack screw | 8 |
| mechanical | Rack screw and washer | 2 |
| lead | Keyed 10-contact ribbon | 1 |

## Proposed population

165 physical instances. [Expanded CSV with terminals, order evidence and gaps](P113-Core.csv) · [Full records](records.json). Count each CSV instance once.

## P113-Core · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rear | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | bus.bus | assembly, manufacturer evidence, key |
| Rear | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | bus.VCCD, bus.VEED | assembly |
| Rear | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | bus.VCCF, bus.VEEF | assembly, manufacturer evidence |
| Rear | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | bus.VCCC, bus.VEEC | assembly |
| Rear | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | logic.filter | assembly |
| Rear | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | logic.ic | assembly |
| Rear | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | logic.ic.input | assembly |
| Rear | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | logic.ic.output | assembly |
| Front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | threshold.top | assembly |
| Front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | threshold.foot | assembly |
| Front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | threshold.filter | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | iCLK.panel, iRST.panel, iLOAD.panel, iIN.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 3 | iCLK.load, iRST.load, iLOAD.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 3 | iCLK.series, iRST.series, iLOAD.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 3 | iCLK.clamp, iRST.clamp, iLOAD.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iCLK.hyst, iRST.hyst, iLOAD.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iCLK.pull, iRST.pull, iLOAD.pull | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iIN.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iIN.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | iIN.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 5 | oCELL1.panel, oCELL2.panel, oCELL3.panel, oCELL4.panel, oREAD.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 5 | oCELL1.limit, oCELL2.limit, oCELL3.limit, oCELL4.limit, oREAD.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 5 | oCELL1.sense, oCELL2.sense, oCELL3.sense, oCELL4.sense, oREAD.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 5 | oCELL1.fast, oCELL2.fast, oCELL3.fast, oCELL4.fast, oREAD.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 2 | pool.Front.cmp.1, pool.Front.cmp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 6 | pool.Front.cmp.1.VCC, pool.Front.cmp.2.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE | assembly |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | wheelBy0 | assembly |
| Rear | wheel · time | decoded decade counter | See limits at operating supply and temperature | 3–18 V | Texas Instruments | CD4017BM96 | SOIC-16 | C11349 | unresolved | 1 | wheel | assembly, application |
| Rear | timing feed | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | READYR | assembly |
| Rear | timing reservoir | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | READYC | assembly |
| Rear | timing feed | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | DELAYR | assembly |
| Rear | timing reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DELAYC | assembly |
| Rear | timing feed | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WRAPR | assembly |
| Rear | timing reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | WRAPC | assembly |
| Rear | restart | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | restart | assembly, application |
| Rear | break delay | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR1 | assembly |
| Rear | break delay | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC1 | assembly |
| Rear | break delay | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR2 | assembly |
| Rear | break delay | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC2 | assembly |
| Rear | break delay | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR3 | assembly |
| Rear | break delay | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC3 | assembly |
| Rear | break delay | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR4 | assembly |
| Rear | break delay | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC4 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | blankBy0 | assembly |
| Front | blank · route | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | blank | assembly |
| Front | inhibit width | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | blankR | assembly |
| Front | inhibit width | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | blankC | assembly |
| Front | charge current | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | limit1 | assembly |
| Front | independent memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | store1 | assembly, warm insulation |
| Front | discharge | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | reset1 | assembly |
| Front | selector collision limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | select1 | assembly |
| Front | charge current | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | limit2 | assembly |
| Front | independent memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | store2 | assembly, warm insulation |
| Front | discharge | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | reset2 | assembly |
| Front | selector collision limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | select2 | assembly |
| Front | charge current | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | limit3 | assembly |
| Front | independent memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | store3 | assembly, warm insulation |
| Front | discharge | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | reset3 | assembly |
| Front | selector collision limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | select3 | assembly |
| Front | charge current | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | limit4 | assembly |
| Front | independent memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | store4 | assembly, warm insulation |
| Front | discharge | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | reset4 | assembly |
| Front | selector collision limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | select4 | assembly |
| Front | break bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | quiet | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLOSS1 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLOSS1LED | assembly |
| Front | continuous return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | leak1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLOSS2 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLOSS2LED | assembly |
| Front | continuous return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | leak2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLOSS3 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLOSS3LED | assembly |
| Front | continuous return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | leak3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLOSS4 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLOSS4LED | assembly |
| Front | continuous return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | leak4 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand1By0 | assembly |
| Rear | timenand1 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand2By0 | assembly |
| Rear | timenand2 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand3By0 | assembly |
| Rear | timenand3 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand3 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand4By0 | assembly |
| Rear | timenand4 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand4 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand5By0 | assembly |
| Rear | timenand5 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand5 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand6By0 | assembly |
| Rear | timenand6 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand6 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand7By0 | assembly |
| Rear | timenand7 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand7 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand1By0 | assembly |
| Front | routenand1 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand2By0 | assembly |
| Front | routenand2 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand3By0 | assembly |
| Front | routenand3 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand3 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand4By0 | assembly |
| Front | routenand4 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand4 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By1 | assembly |
| Front | routemux3 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux3 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |

Proposed fitted total 165

- Separate finish · 4 × Black jack nut and silver washer
- Separate finish · 5 × Red jack nut and silver washer
- Separate mechanical · 1 × Grounded 3U aluminium panel, 1.5 mm
- Separate mechanical · 4 × 12 mm insulated post
- Separate mechanical · 8 × Stack screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed 10-contact ribbon
