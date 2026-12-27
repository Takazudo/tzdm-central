# P115-Core · Glasshouse

**Proposal on physical hold. Hardware tests NOT RUN.** One population for Compact and Play.

Feed a ramp and give H4 a longer window than its beat. Listen to SHUT while the wheel wraps.

## Playing states

Contrast two neighboring apertures. After clock blanking start the selected aperture. First threshold crossing latches closure until a new beat. A new CLK drops TRACK first, producing one closure even when the deadline was later. SCAN follows the address throughout.

| Event | Response |
| --- | --- |
| Timing | 20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address. Allow 0.5–1 ms blank on every clock and ≥2 ms tracking for a settled DC acquisition. |
| Startup | Disregard outputs during READY ramp. Require stable rails for 250 ms and a low clock for 10 ms. Address 4 parked until 1. Apply reset semantics on power-up. |
| Reset | Hold RST high ≥20 ms, wait ≥10 ms with CLK low after release. Abort both tracking and any delayed start. Clear the close timer and drain all four. No intended reset pulse. |
| Simultaneous | RST above all. Clock breaks tracking before selection. Natural and forced closing share one falling edge. A deadline within ±50 µs of a new clock is a physical race to test. |
| Clipping | 0–5 V operating range. No hard limiter at 5 V. Out-of-range values may propagate and saturate near protected rails. Exclude 12 V gates. After overload disconnect, reset and re-prime. |
| Inactive | Unselected track gates open. Individual taps remain live, selection bus returns through 1 MΩ during break. Hold droop continues after SHUT. |
| Failure | Missing clock stops selection, not analog time. Slow supply dips can miscount or leave retained charge. Ignore outputs on rail loss. |
| Recovery | Restore both rails then reset with clock low. Verify discharged taps and first address before reconnecting destinations. |
| Impedance | Signal source ≤100 Ω into 1 MΩ. Gate shunt 100 kΩ with hysteresis. One load ≥100 kΩ and cable ≤500 pF per jack. |
| Depth with cable | Front controls and high impedance nodes, rear power and timing. 10 + 1.6 + 12 + 1.6 + 18.1 mm mated estimate plus ≈10 mm bend ≈53 mm. Engagement and cable uncertain. |

## Signal flow

```mermaid
flowchart LR
  T["CLK and RST"] --> B["Break and select"] --> M["Read bank"] --> Y["SCAN"]
  O["OPEN1–4"] --> P["Threshold selector"] --> R["RC crossing and done latch"]
  B --> P
  R --> G["TRACK during valid aperture"]
  G --> S["One selected charge gate"]
  I["IN follower"] --> S --> C["Four 100 nF cells and followers"] --> H["H1–4"]
  C --> M
  G -->|fall| Q["Timer and startup mask"] --> Z["SHUT"]
  B -->|after blank| R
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
  sense -->|"protected rails and return, IN, CLK"| route
  sense -->|"protected rails and return"| hand
  sense -->|"CLK, RST"| time
  route -->|"H1–4, SCAN and SHUT"| out
  time -->|"INIT, SEEN"| route
  time -->|"L1, L2, L3, L4"| hand
  hand -->|"L1–4, OPEN1–4"| route
  route -->|"LOWEND and HIGHEND"| hand
```

| Block | Board | Domain | Purpose | Behavior | Topology |
| --- | --- | --- | --- | --- | --- |
| rack | Rear | power | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | mixed | Choose the active lane | 20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address. | Decoded wheel, reset priority and qualified address |
| sense | Front | mixed | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | mixed | Show which lane owns the beat | Contrast two neighboring apertures | Independent red lamps, linear tracks and local control nodes |
| route | Front | mixed | Transfer the active signal | Expose one tap for a bounded time | Latched RC aperture, four track switches and separate read bank |
| out | Front | analog | Isolate cables | H1–4, SCAN and SHUT | Local unity or split feedback, 1.5 kΩ series per jack |

## Front contract

| Stable ID | Print | Role | Function | Range | Normal or inactive | Load | Up / down or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | input | High resets and wins over clock | 0–5 V, level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| sOPEN1 | OPEN1 | unipolar fader | Lengthen tracking for H1 | up ≈18–179 ms | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| sOPEN2 | OPEN2 | unipolar fader | Lengthen tracking for H2 | up ≈18–179 ms | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| sOPEN3 | OPEN3 | unipolar fader | Lengthen tracking for H3 | up ≈18–179 ms | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| sOPEN4 | OPEN4 | unipolar fader | Lengthen tracking for H4 | up ≈18–179 ms | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| iIN | IN | input | Common buffered charge source | 0–5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oH1 | H1 | output | Track then retain 1 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oH2 | H2 | output | Track then retain 2 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oH3 | H3 | output | Track then retain 3 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oH4 | H4 | output | Track then retain 4 | 0–5 V | reset discharges to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oSCAN | SCAN | output | Follow selected tap through the whole beat | 0–5 V | reset selects discharged tap 4 | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oSHUT | SHUT | output | One positive pulse on tracking fall | 0 or 5 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Calculated limits

[Circuit derivation and component decisions](evidence.md#glasshouse) · [Common limits](evidence.md#interfaces) · [Timing](evidence.md#analog-time)

| Check | Expression | Calculated | Assumptions |
| --- | --- | --- | --- |
| Worked visit | 10 V/s × 0.050 s at an early cut | 0.5 V | Ideal values for the patch below |
| Positive rail | 6×4 + 0.025×5 + 2 + 20 + 5 | 51.125 mA | Allocated ceilings in evidence.md, no continuous faults |
| Negative magnitude | 6×4 + 0.025×5 + 5 | 29.125 mA | Includes unused sections and load allowance |
| Hot positive reserve | 96 − positive demand − 12/1.485 | 36.794 mA | One grounded short, excludes inrush and capacitive peaks |
| One output fault | 24²/1485 | 0.38788 W | Opposing rail fault, check 0.5 W derating |
| Cable pole | 1515 × 500 pF | 0.7575 µs | Fast path, verify full loop stability separately |
| Break pulse | 0.7 × 100 kΩ × 10 nF | 700 µs | Typical coefficient. Check 500–1000 µs and wrap before release |
| Acquisition | (1515 + 355) × 105 nF | 196.35 µs | 355 Ω provisional switch bound. At least 2 ms on-time |
| Discharge | (10100 + 355) × 105 nF | 1.0978 ms | Worst modeled reset pole. RST high ≥20 ms |
| Aperture limits | −100 ln(1 − 5/6) | 179.18 ms | Upper ideal. Low end 18.23 ms. Each ramp restarts from discharge |
| Close pulse | 0.7 × 37.4 kΩ × 10 nF | 261.8 µs | Expect 210–330 µs, verify loaded |
| Drift over one example beat | 2 nA × 0.25 s / 95 nF | 5.2632 mV | 250 ms example. Longer periods increase droop |

## Falsifying experiment

**Largest risk** · Propagation through wrap briefly opens two cells or produces a second close.

Start a 10 V/s ramp at clock 4. Use maximum OPEN4 and clock again after 50 ms. Sweep through equality of deadline and next clock.

**Pass condition** · H4 freezes at 0.50 V ±25 mV. H1 alone moves after blank. Exactly one SHUT at the cut, none for an already closed cell.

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
| route | out | H1–4, SCAN and SHUT | analog or event | local |
| time | route | INIT | reset discharge | link4 |
| time | route | SEEN | first visit latch | link4 |
| time | hand | L1 | 5 V delayed make | link5 |
| time | hand | L2 | 5 V delayed make | link5 |
| time | hand | L3 | 5 V delayed make | link6 |
| time | hand | L4 | 5 V delayed make | link6 |
| hand | route | L1–4 | stage select | local |
| sense | route | CLK | raw conditioned rise | local |
| route | hand | LOWEND and HIGHEND | buffered aperture rails | local |
| hand | route | OPEN1–4 | threshold wipers | local |
| rack | sense | GND | return | link1 |
| rack | sense | GND | return | link3 |
| rack | sense | GND | return | link4 |
| rack | sense | GND | return | link5 |
| rack | sense | GND | return | link6 |

| Package | Occupied terminals and functions | Parked | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 sense/iIN sense follower, local feedback · 7/6/5 out/oH1 plus CV, split feedback at tip and driver · 8/9/10 out/oH2 plus CV, split feedback at tip and driver · 14/13/12 out/oH3 plus CV, split feedback at tip and driver | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oH4 plus CV, split feedback at tip and driver · 7/6/5 out/oSCAN plus CV, split feedback at tip and driver · 8/9/10 out/oSHUT plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| wheel | 3 lane 4 · 2 lane 1 · 4 lane 2 · 7 lane 3 · 10 wrap | 1 isolated · 5 isolated · 6 isolated · 9 isolated · 11 isolated | wheelBy0 |
| blank | 13/1/2/3/14/15 BLANK / ground / CLK / RUNF / blank timing pair | 5/9/10/11/6/7 A B clear ground, outputs and timing pins open | blankBy0 |
| compare | 1/2/3 crossedOpen / LENGTH / rampOpen | 7/6/5 plus ground, minus LOWEND, collector open | compareBy0 |
| close | 13/1/2/3/14/15 RAW_CLOSE / TRACK falling / 5V / RUNF / close timing pair | 5/9/10/11/6/7 A B clear grounded, timing and outputs open | closeBy0 |
| timenand1 | 1/2/3 RST / RST / /RST · 4/5/6 READY / /RST / INIT · 9/10/8 INIT / INIT / RUN · 12/13/11 WRAP / WRAP / /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN / /WRAP / RESET · 4/5/6 DELAY / DELAY / /DELAY · 9/10/8 CLK / CLK / /CLK · 12/13/11 /CLK / /DELAY / NOTLOW | — | timenand2By0 |
| timenand3 | 1/2/3 NOTLOW / NOTLOW / LOW · 4/5/6 LOW / RUN / /SET · 9/10/8 /SET / /ARM / ARM · 12/13/11 RUN / ARM / /ARM | — | timenand3By0 |
| timenand4 | 1/2/3 /DELAY / /DELAY / RAW · 4/5/6 RAW / ARM / /TICK · 9/10/8 /TICK / /TICK / TICK · 12/13/11 TICK / RUN / /HIT | — | timenand4By0 |
| timenand5 | 1/2/3 /HIT / /SEEN / SEEN · 4/5/6 RUN / SEEN / /SEEN · 9/10/8 Q1 / late1 / /L1 · 12/13/11 /L1 / /L1 / L1 | — | timenand5By0 |
| timenand6 | 1/2/3 Q2 / late2 / /L2 · 4/5/6 /L2 / /L2 / L2 · 9/10/8 Q3 / late3 / /L3 · 12/13/11 /L3 / /L3 / L3 | — | timenand6By0 |
| timenand7 | 1/2/3 Q0 / late4 / /L4 · 4/5/6 /L4 / /L4 / L4 | 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | timenand7By0 |
| routenand1 | 1/2/3 INIT / INIT / RUNF · 4/5/6 RUNF / SEEN / /ACTIVE · 9/10/8 /ACTIVE / /ACTIVE / ACTIVE · 12/13/11 ACTIVE / QUIET / /BEAT | — | routenand1By0 |
| routenand2 | 1/2/3 /BEAT / /BEAT / BEAT · 4/5/6 RUNF / RUNF / DUMP · 9/10/8 BEAT / BEAT / resetOpen · 12/13/11 BEAT / crossedOpen / /setOpen | — | routenand2By0 |
| routenand3 | 1/2/3 /setOpen / /doneOpen / doneOpen · 4/5/6 BEAT / doneOpen / /doneOpen · 9/10/8 BEAT / /doneOpen / /TRACK · 12/13/11 /TRACK / /TRACK / TRACK | — | routenand3By0 |
| routenand4 | 1/2/3 L1 / TRACK / /G1 · 4/5/6 /G1 / /G1 / G1 · 9/10/8 L2 / TRACK / /G2 · 12/13/11 /G2 / /G2 / G2 | — | routenand4By0 |
| routenand5 | 1/2/3 L3 / TRACK / /G3 · 4/5/6 /G3 / /G3 / G3 · 9/10/8 L4 / TRACK / /G4 · 12/13/11 /G4 / /G4 / G4 | — | routenand5By0 |
| routenand6 | 1/2/3 RAW_CLOSE / ACTIVE / /SHUT · 4/5/6 /SHUT / /SHUT / SHUT | 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | routenand6By0 |
| routeC20573271 | 1/2/3 LOWEND unity, minus at output, plus T1 · 7/6/5 HIGHEND unity, minus at output, plus T5 · 8/9/10 H1 unity, minus at output, plus C1 · 14/13/12 H2 unity, minus at output, plus C2 | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 H3 unity, minus at output, plus C3 · 7/6/5 H4 unity, minus at output, plus C4 | 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573272By0, routeC20573272By1 |
| routemux1 | 3/1/2 OPEN1 / L1 / LENGTH · 14/16/15 OPEN2 / L2 / LENGTH · 11/9/10 OPEN3 / L3 / LENGTH · 6/8/7 OPEN4 / L4 / LENGTH | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 rampOpen / resetOpen / footOpen · 14/16/15 feed1 / G1 / C1 · 11/9/10 C1 / DUMP / dump1 · 6/8/7 pick1 / L1 / SCAN | — | routemux2By0, routemux2By1 |
| routemux3 | 3/1/2 feed2 / G2 / C2 · 14/16/15 C2 / DUMP / dump2 · 11/9/10 pick2 / L2 / SCAN · 6/8/7 feed3 / G3 / C3 | — | routemux3By0, routemux3By1 |
| routemux4 | 3/1/2 C3 / DUMP / dump3 · 14/16/15 pick3 / L3 / SCAN · 11/9/10 feed4 / G4 / C4 · 6/8/7 C4 / DUMP / dump4 | — | routemux4By0, routemux4By1 |
| routemux5 | 3/1/2 pick4 / L4 / SCAN | 14/16/15 S, D, SEL grounded · 11/9/10 S, D, SEL grounded · 6/8/7 S, D, SEL grounded | routemux5By0, routemux5By1 |

## Separate hardware

| Category | Item | Qty |
| --- | --- | --- |
| finish | Black jack nut and silver washer | 3 |
| finish | Red jack nut and silver washer | 6 |
| mechanical | Grounded 3U aluminium panel, 1.5 mm | 1 |
| mechanical | 12 mm insulated post | 4 |
| mechanical | Stack screw | 8 |
| mechanical | Rack screw and washer | 2 |
| lead | Keyed 10-contact ribbon | 1 |

## Proposed population

182 physical instances. [Expanded CSV with terminals, order evidence and gaps](P115-Core.csv) · [Full records](records.json). Count each CSV instance once.

## P115-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iCLK.panel, iRST.panel, iIN.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iIN.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iIN.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | iIN.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 6 | oH1.panel, oH2.panel, oH3.panel, oH4.panel, oSCAN.panel, oSHUT.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 6 | oH1.limit, oH2.limit, oH3.limit, oH4.limit, oSCAN.limit, oSHUT.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 5 | oH1.sense, oH2.sense, oH3.sense, oH4.sense, oSCAN.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 5 | oH1.fast, oH2.fast, oH3.fast, oH4.fast, oSCAN.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.cmp.1.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE | assembly |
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
| Front | travel ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | end0 | assembly |
| Front | travel ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | end1 | assembly |
| Front | travel ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | end2 | assembly |
| Front | travel ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | end3 | assembly |
| Front | travel ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | end4 | assembly |
| Front | travel ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | end5 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sOPEN1 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sOPEN1LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sOPEN2 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sOPEN2LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sOPEN3 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sOPEN3LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sOPEN4 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sOPEN4LED | assembly |
| Front | break default | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | lengthIdle | assembly |
| Front | ramp feed | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | OpenR | assembly |
| Front | timing capacitor | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | OpenC | assembly, warm insulation |
| Front | dump current | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | OpenFoot | assembly, application |
| Front | threshold pull | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | OpenPull | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | compareBy0 | assembly |
| Front | compare · route | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | compare | assembly |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | closeBy0 | assembly |
| Front | close · route | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | close | assembly |
| Front | closure pulse | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | closeR | assembly |
| Front | closure pulse | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | closeC | assembly |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand5By0 | assembly |
| Front | routenand5 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand5 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand6By0 | assembly |
| Front | routenand6 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand6 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By1 | assembly |
| Front | routemux3 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux3 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux4By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux4By1 | assembly |
| Front | routemux4 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux4 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux5By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux5By1 | assembly |
| Front | routemux5 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux5 | assembly, application |

Proposed fitted total 182

- Separate finish · 3 × Black jack nut and silver washer
- Separate finish · 6 × Red jack nut and silver washer
- Separate mechanical · 1 × Grounded 3U aluminium panel, 1.5 mm
- Separate mechanical · 4 × 12 mm insulated post
- Separate mechanical · 8 × Stack screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed 10-contact ribbon
