# P108-Core · Two Rooms

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P108-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Feed A and B from different oscillators. Keep PAN3 low and flip SWP3 to reverse that beat only.

**Core population** · Take target directly as W. Level changes track the selected control during the beat.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · decoded clock"]
  sense["Front · protected inputs"]
  hand["Front · Invert any pan locally"]
  route["Front · Cross-route complementary gains"]
  out["Front · isolated drivers"]
  rack -->|"5V"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, A and B"| route
  sense -->|"protected rails and return"| hand
  sense -->|"CLK, RST"| time
  route -->|"L and R"| out
  time -->|"L1 … L5 (5 lines)"| hand
  hand -->|"L1…L5, ±REF, reversible weights, HALF"| route
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | 10–1000 ms between accepted rises, high and low ≥1 ms | Decoded counter with delayed turn-on |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Invert any pan locally | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Cross-route complementary gains | Two current servos, four audio cells and two sums |
| out | Front | Isolate cables | L and R | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | 10–1000 ms between accepted rises, high and low ≥1 ms |
| Startup | READY starts low. Allow 500 ms for startup, present CLK low and reset to one. Step one is active even without a clock. |
| Reset | Hold RST high ≥1 ms to force Q0. Allow ≥1 ms low to arm. First subsequent rise advances to two. |
| Simultaneous | RST dominates. A reset holds the first lane. Manual track changes are continuous, with no clock setup guarantee. |
| Clipping | No limiter in the musical path. Overrange may saturate stages or violate switch and clamp limits. Remove the source. |
| Inactive | Ignore the other four pan pairs. The selected stereo image continues between clocks. |
| Failure | Ignore outputs on one-rail loss, incomplete start, overload or stuck address. Disconnect power before cable repair. |
| Recovery | Remove faults, restore both rails, wait 500 ms and assert reset with clock low. Check the first complete lap before use. |
| Impedance | Keep high impedance wipers, storage, feedback and sense nodes on Front. Cross only supplies, conditioned logic. |
| Depth with cable | Two boards. Allow about 43.3 mm through the rear plug and 53 mm including bend by 3U precedent. Cable and mating tolerances unverified. |

Generate HALF with equal 51 kΩ legs and a buffer. Each buffered wiper X also drives a unity inverter referred to HALF, hence M = 2 HALF − X. The lever chooses X or M. After selection W is the chosen voltage and D = 2 HALF − W. For the unfiltered path the selected target is W. The open lever and selector break discharge toward direct low. Check contact bounce under audio and reject a reversed throw.

Give each polarity its own reference cell with −5 V through 51 kΩ. The companion demand W or D enters the servo minus node through another 51 kΩ. When reference current exceeds demand the amplifier drives the shared VC upward through a positive diode and 4.7 kΩ. The cell currents fall until gain ≈ demand/5. Clamp the summing node with back-to-back paths through BAV99 and integrate with 100 pF. Three VC inputs at 9 kΩ minimum appear as 3 kΩ. To reach 3.3 V control requires about 3.3 × (1+4.7/3) + 0.8 = 9.27 V. Check output swing, loop stability and recovery from exact zero. Resistor ratios alone contribute up to 0.20% per pair. A simple linear voltage into the exponential gain pins would give a deep hole at center.

With w = W/5, L = (1−w)A + wB and R = wA + (1−w)B. Sum like-side currents from the two packages. Four active audio cells need two extra reference cells. Park the fourth cell of each package. Check mono tracking over temperature and gain error at unity.

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | High resets and wins over clock | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iA | A | Left at low direct weight | ±4 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| iB | B | Right at low direct weight | ±4 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sPAN1 | PAN1 | Raise to exchange A and B when direct | up increases weight 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| tSWP1 | SWP1 | Reflect only weight 1 | maintained ON–ON | DIRECT suggested, physical position retained | contact at signal level | MIRROR / DIRECT |
| sPAN2 | PAN2 | Raise to exchange A and B when direct | up increases weight 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| tSWP2 | SWP2 | Reflect only weight 2 | maintained ON–ON | DIRECT suggested, physical position retained | contact at signal level | MIRROR / DIRECT |
| sPAN3 | PAN3 | Raise to exchange A and B when direct | up increases weight 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| tSWP3 | SWP3 | Reflect only weight 3 | maintained ON–ON | DIRECT suggested, physical position retained | contact at signal level | MIRROR / DIRECT |
| sPAN4 | PAN4 | Raise to exchange A and B when direct | up increases weight 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| tSWP4 | SWP4 | Reflect only weight 4 | maintained ON–ON | DIRECT suggested, physical position retained | contact at signal level | MIRROR / DIRECT |
| sPAN5 | PAN5 | Raise to exchange A and B when direct | up increases weight 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| tSWP5 | SWP5 | Reflect only weight 5 | maintained ON–ON | DIRECT suggested, physical position retained | contact at signal level | MIRROR / DIRECT |
| oL | L | left speaker feed | ±4 V | continues with step one on reset | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oR | R | right speaker feed | ±4 V | continues with step one on reset | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Timing and conversion

A CD4017BM96 runs on the local 5 V rail. Clock inhibit stays low. Reset is NAND(RUN, /WRAP), with RUN true only after READY rises and RST falls. READY uses 100 kΩ × 1 µF and a discharge diode. Hold an external reset for a slow or interrupted ramp. The first playable position is **already one** during reset. Count Q0 through Q(n−1). Qn charges the 10 kΩ / 1 nF wrap detector, which resets the counter to zero and stretches reset while the capacitor discharges. During wrap Q0 may turn on before reset finishes. The counter remains on one.

Clock qualification and each lane use 10 kΩ × 1 nF. A raw Q must agree with its delayed copy before L rises. Q falling immediately disables L. At the HC132 4.5 V test thresholds 1.55–3.15 V, ideal rise delay is −10 µs ln(1−VT/4.5) = 4.22–12.04 µs. Allow 3–15 µs per stage as a test target. Check CD4017 drive, actual 5 V thresholds, propagation and the **minimum** wrap pulse against 260 ns reset and 400 ns recovery at 5 V. A short wrap can leave the instrument in an unused state. Require a complete wrap within 100 µs, no overlapping enables and a low clock before the next accepted rise. A reset edge within the comparator uncertainty window can truncate an event. Reject false triggers.

One high L drives a lamp through 2.2 kΩ. At 5.25 V and assumed 1.6 V red drop this draws ≤1.68 mA with −1% resistance. Confirm logic high ≥2 V at the TMUX and low ≤0.8 V with switch loading. Test actual brightness, sweep and the physical orientation of both switch throws where fitted.

Use SSI2164S-TU in AB mode. Each used current input has a 51 kΩ feed and series 499 Ω / 560 pF shunt to ground. At 5 V, 98.1 µA peak is below the 1 mA input rating. Each transimpedance stage holds the output near virtual ground with 51 kΩ and 22 pF in parallel, nominal pole 142 kHz. Check compliance within ±100 mV through reversals. Follow with inversion for positive polarity. The 150 nA illustrative offset gives 7.65 mV per cell, before cancellation. Check gain, bleed, feedthrough and recovery at both temperature extremes. The ±8 mA per package allowance gives ≤192 mW from 24 V before signal load. Verify temperature in the actual stack. A family listing cannot establish tube packaging.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Mirrored left at quarter travel | (1 − 0.75) × 2 + 0.75 × (−2) | -1 V | A +2 V, B −2 V, SWP up, ideal before cable |
| Positive rail screen | 7 × 6 + 2 × 8 + 2 × 0.025 + 5 + 16 + 0 + 5 + 1 | 85.05 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 7 × 6 + 2 × 8 + 2 × 0.025 + 5 | 63.05 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 10.95 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Hot positive margin with one short | 96 − 85.050 − 12/1.485 | 2.869 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 63.050 − 12/1.485 | 24.869 mA | 50 °C provisional PTC limit, one saturated output |

The allocations use 6 mA per quad including parked channels, 8 mA per VCA package, 25 µA per switch package per rail, 5 mA for signal, ladder and cable drive, 16 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. The 16 mA logic envelope includes 6 mA regulator overhead, 2 mA lamp, 4 mA comparator pulls, 1 mA divider and 3 mA CMOS margin. Check the dynamic fanout on every edge. REF5050 input, noise and ESR networks follow the reference recipe. Require 1–50 µF effective output C and ≤1.5 Ω total ESR. Allow 1.2 mA quiescent, 0.098 mA inverter, 0.05 mA divider and 3.125 mA for five 8 kΩ tracks. The −5 V inverter adds its ratio error of up to 0.20%.

At 12 V input the regulator power bound is 192 mW, about 22.1 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 93.131 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · Gain tracking could pull an identical pair off center.

Drive both inputs at 2 V, sweep every fader through low, middle and high with each lever both ways. Then reverse only the third beat with B grounded.

**Proposed pass condition** · After 2 ms require each identical channel within 0.2 V of 2 V. For A only, the larger signal must trade sides only on three.

## Board interfaces

Each mate includes a return. Unlisted third contacts are isolated. The rail bus distributes power inside each board. Shared amplifiers belong to their first requesting block, with all channel users named below.

| From | To | Signal | Domain | Mate |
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
| sense | route | A and B | buffered analog | local |
| route | out | L and R | analog or event | local |
| time | hand | L1 | qualified one-hot | link4 |
| time | hand | L2 | qualified one-hot | link4 |
| time | hand | L3 | qualified one-hot | link5 |
| time | hand | L4 | qualified one-hot | link5 |
| time | hand | L5 | qualified one-hot | link6 |
| hand | route | L1…L5 | switch enables | local |
| hand | route | ±REF | complement and servo reference | local |
| hand | route | reversible weights | five switch commons | local |
| hand | route | HALF | mirror midpoint | local |
| rack | sense | GND | local return | link1 |
| rack | sense | GND | local return | link3 |
| rack | sense | GND | local return | link4 |
| rack | sense | GND | local return | link5 |
| rack | sense | GND | local return | link6 |

## Package allocation

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| ref.ic | 1 reference | — | ref.ic.VCC |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 sense/iA sense follower, local feedback · 8/9/10 sense/iB sense follower, local feedback · 14/13/12 out/oL plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oR plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| wheel | 3 lane 1 · 2 lane 2 · 4 lane 3 · 7 lane 4 · 10 lane 5 · 1 wrap reset request | 5 isolated · 6 isolated · 9 isolated · 11 isolated | wheelBy0 |
| stay | 2/3/4 −REF/VC/servo node · 7/6/5 A/VC/left current · 10/11/12 B/VC/right current | 15/14/13 IIN, VC and IOUT grounded | stayBy0, stayBy1 |
| swap | 2/3/4 −REF/VC/servo node · 7/6/5 B/VC/left current · 10/11/12 A/VC/right current | 15/14/13 IIN, VC and IOUT grounded | swapBy0, swapBy1 |
| timenand1 | 1/2/3 INV RST to /RST · 4/5/6 READY and /RST to INIT high during reset · 9/10/8 INV INIT to RUN · 12/13/11 INV WRAP to /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN and /WRAP to counter reset · 4/5/6 INV DELAY to /TICK · 9/10/8 INV /TICK to TICK · 12/13/11 Q0 and late 1 to /L1 | — | timenand2By0 |
| timenand3 | 1/2/3 INV /L1 to L1 · 4/5/6 Q1 and late 2 to /L2 · 9/10/8 INV /L2 to L2 · 12/13/11 Q2 and late 3 to /L3 | — | timenand3By0 |
| timenand4 | 1/2/3 INV /L3 to L3 · 4/5/6 Q3 and late 4 to /L4 · 9/10/8 INV /L4 to L4 · 12/13/11 Q4 and late 5 to /L5 | — | timenand4By0 |
| timenand5 | 1/2/3 INV /L5 to L5 | 4/5/6 both inputs ground, output isolated · 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | timenand5By0 |
| handC20573271 | 1/2/3 center follower → HALF, isolated from five inputs · 7/6/5 PAN1 follower → X1 · 8/9/10 plus HALF, mirror minus 1 → M1 = 5 − X1 · 14/13/12 PAN2 follower → X2 | — | handC20573271By0, handC20573271By1 |
| handC20573272 | 1/2/3 plus HALF, mirror minus 2 → M2 = 5 − X2 · 7/6/5 PAN3 follower → X3 · 8/9/10 plus HALF, mirror minus 3 → M3 = 5 − X3 · 14/13/12 PAN4 follower → X4 | — | handC20573272By0, handC20573272By1 |
| handC20573273 | 1/2/3 plus HALF, mirror minus 4 → M4 = 5 − X4 · 7/6/5 PAN5 follower → X5 · 8/9/10 plus HALF, mirror minus 5 → M5 = 5 − X5 | 14/13/12 plus ground, local unity feedback, OUT isolated | handC20573273By0, handC20573273By1 |
| routemux1 | 3/1/2 select 1 / L1 / selected weight · 14/16/15 select 2 / L2 / selected weight · 11/9/10 select 3 / L3 / selected weight · 6/8/7 select 4 / L4 / selected weight | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 select 5 / L5 / selected weight | 14/16/15 S, D, SEL grounded · 11/9/10 S, D, SEL grounded · 6/8/7 S, D, SEL grounded | routemux2By0, routemux2By1 |
| routeC20573271 | 1/2/3 selected weight follower → target · 7/6/5 complement minus, plus HALF → D · 8/9/10 stay inverting servo node, plus ground → drive · 14/13/12 swap inverting servo node, plus ground → drive | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 left current at minus, plus ground → negL · 7/6/5 phaseL minus, plus ground → L · 8/9/10 right current at minus, plus ground → negR · 14/13/12 phaseR minus, plus ground → R | — | routeC20573272By0, routeC20573272By1 |

## P108-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | iCLK.panel, iRST.panel, iA.panel, iB.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iA.load, iB.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iA.series, iB.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 2 | iA.clamp, iB.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oL.panel, oR.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oL.limit, oR.limit | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.cmp.1.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE | assembly |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | wheelBy0 | assembly |
| Rear | wheel · time | decoded decade counter | See limits at operating supply and temperature | 3–18 V | Texas Instruments | CD4017BM96 | SOIC-16 | C11349 | unresolved | 1 | wheel | assembly, application |
| Rear | startup delay | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | rise | assembly |
| Rear | startup delay | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | stable | assembly |
| Rear | restart | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | discharge | assembly, application |
| Rear | reset stretch | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | wrapR | assembly |
| Rear | reset stretch | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | wrapC | assembly |
| Rear | reset priority | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | clockR | assembly |
| Rear | reset priority | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | clockC | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR1 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC1 | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR2 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC2 | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR3 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC3 | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR4 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC4 | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR5 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC5 | assembly |
| Front | mirror midpoint | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | centerU | assembly |
| Front | mirror midpoint | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | centerD | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sPAN1 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sPAN1LED | assembly |
| Front | mirror input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | direct1 | assembly |
| Front | mirror feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mirror1 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSWP1 | assembly, manufacturer evidence, contacts |
| Front | switch isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | protect1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sPAN2 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sPAN2LED | assembly |
| Front | mirror input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | direct2 | assembly |
| Front | mirror feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mirror2 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSWP2 | assembly, manufacturer evidence, contacts |
| Front | switch isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | protect2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sPAN3 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sPAN3LED | assembly |
| Front | mirror input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | direct3 | assembly |
| Front | mirror feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mirror3 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSWP3 | assembly, manufacturer evidence, contacts |
| Front | switch isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | protect3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sPAN4 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sPAN4LED | assembly |
| Front | mirror input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | direct4 | assembly |
| Front | mirror feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mirror4 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSWP4 | assembly, manufacturer evidence, contacts |
| Front | switch isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | protect4 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sPAN5 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sPAN5LED | assembly |
| Front | mirror input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | direct5 | assembly |
| Front | mirror feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mirror5 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSWP5 | assembly, manufacturer evidence, contacts |
| Front | switch isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | protect5 | assembly |
| Front | break default | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | defaultW | assembly |
| Front | inverting input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | complementIn | assembly |
| Front | closed loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | complementFb | assembly |
| Front | HF feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | complementCf | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | stayBy0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | stayBy1 | assembly |
| Front | stay · route | quad exponential VCA | gain and tracking per operating point | ±4 to ±18 V, 1 mA peak input | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | stay | assembly, order_code, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | stay1In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | stay1Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | stay1C | assembly, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | stay2In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | stay2Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | stay2C | assembly, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | stay3In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | stay3Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | stay3C | assembly, application |
| Front | servo demand | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | staySet | assembly |
| Front | servo compensation | 100 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN101 | 0603 | C14665 | unresolved | 1 | stayInt | assembly, application |
| Front | control current limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | stayCtl | assembly |
| Front | positive servo | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | stayUp | assembly, application |
| Front | servo clamp | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | stayClamp | assembly, manufacturer evidence |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | swapBy0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | swapBy1 | assembly |
| Front | swap · route | quad exponential VCA | gain and tracking per operating point | ±4 to ±18 V, 1 mA peak input | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | swap | assembly, order_code, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | swap1In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | swap1Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | swap1C | assembly, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | swap2In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | swap2Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | swap2C | assembly, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | swap3In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | swap3Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | swap3C | assembly, application |
| Front | servo demand | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | swapSet | assembly |
| Front | servo compensation | 100 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN101 | 0603 | C14665 | unresolved | 1 | swapInt | assembly, application |
| Front | control current limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | swapCtl | assembly |
| Front | positive servo | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | swapUp | assembly, application |
| Front | servo clamp | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | swapClamp | assembly, manufacturer evidence |
| Front | transimpedance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | negLR | assembly |
| Front | transimpedance | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negLC | assembly |
| Front | inverting input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | phaseLIn | assembly |
| Front | closed loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | phaseLFb | assembly |
| Front | HF feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | phaseLCf | assembly |
| Front | transimpedance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | negRR | assembly |
| Front | transimpedance | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negRC | assembly |
| Front | inverting input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | phaseRIn | assembly |
| Front | closed loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | phaseRFb | assembly |
| Front | HF feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | phaseRCf | assembly |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By1 | assembly |
| Front | handC20573271 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By1 | assembly |
| Front | handC20573272 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573273By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573273By1 | assembly |
| Front | handC20573273 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573273 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |

Proposed fitted total 196

- Separate finish · 4 × black jack nut and silver washer
- Separate finish · 2 × red jack nut and silver washer
- Separate finish · 5 × toggle nut, washer and 1.4 mm spacer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
