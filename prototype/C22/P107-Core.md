# P107-Core · Tollgate

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P107-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Turn only LV5 halfway up. Patch the fifth slice to a delay and leave DRY on a clean channel.

**Core population** · Raw followers feed all eight OUT drivers directly. Inactive jacks tend to zero.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · decoded clock"]
  sense["Front · protected inputs"]
  hand["Front · Divide each slice by its own track"]
  route["Front · Keep dry arithmetic upstream of the jacks"]
  out["Front · isolated drivers"]
  rack -->|"5V"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, IN"| route
  sense -->|"protected rails and return, IN"| hand
  sense -->|"CLK, RST"| time
  route -->|"OUT1…8, DRY, POS"| out
  time -->|"L1 … L8 (8 lines)"| hand
  hand -->|"L1…L8, +REF, LV1…LV8"| route
  time -->|"DUMP1 … DUMP8 (8 lines)"| route
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | 10–1000 ms between accepted rises, high and low ≥1 ms | Decoded counter with delayed turn-on |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Divide each slice by its own track | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Keep dry arithmetic upstream of the jacks | Eight live followers feeding a balanced difference |
| out | Front | Isolate cables | OUT1…8, DRY, POS | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | 10–1000 ms between accepted rises, high and low ≥1 ms |
| Startup | READY starts low. Allow 500 ms for startup, present CLK low and reset to one. Step one is active even without a clock. |
| Reset | Hold RST high ≥1 ms to force Q0. Allow ≥1 ms low to arm. First subsequent rise advances to two. |
| Simultaneous | RST dominates. A reset holds the first lane. Manual track changes are continuous, with no clock setup guarantee. |
| Clipping | No limiter in the musical path. Overrange may saturate stages or violate switch and clamp limits. Remove the source. |
| Inactive | Unselected live taps discharge to zero. Only the active jack passes signal. |
| Failure | Ignore outputs on one-rail loss, incomplete start, overload or stuck address. Disconnect power before cable repair. |
| Recovery | Remove faults, restore both rails, wait 500 ms and assert reset with clock low. Check the first complete lap before use. |
| Impedance | Keep high impedance wipers, storage, feedback and sense nodes on Front. Cross only supplies, conditioned logic. |
| Depth with cable | Two boards. Allow about 43.3 mm through the rear plug and 53 mm including bend by 3U precedent. Cable and mating tolerances unverified. |

Drive all eight tracks from the buffered input. At 5 V and 8 kΩ minimum per track the follower supplies 5 mA. Each selected wiper feeds a 1 MΩ discharge and unity tap. At center and +20% track the loading loss is at most 3210/1003210 = 0.32% in the switch scenario. Calculate the remainder directly from the eight live taps before any storage. With R = 51 kΩ and C = 22 pF, H = 1/(1+sRC). The minus node receives eight R feeds with R parallel C feedback. The plus node receives IN through R, eight shunts R to ground and C to ground. Thus V+ = IN/(9+sRC), and DRY = (1+8H)V+ − HΣtap = H(IN − Σtap). The previous two-pole WET cascade is absent from the subtraction. At full send the two paths cancel at any frequency for ideal matching. The loaded corner sweep in [the calculations](analysis_checks.py) gives less than 36 mV peak residue for 4 V peak at the screened frequencies. Test every lane over 20 Hz–20 kHz. Require <80 mV peak residue after settling and no clipping at ±5 V. Check end resistance, op-amp phase, cable and track tolerance separately.

A 1 MΩ bleed alone would leave 97% of a 100 pF raw value after a 3 µs break. Qualify each /L through a separate 1 kΩ / 1 nF delay and two NANDs. After L falls, disconnect the live source and open any hold sampler first. Then DUMP grounds raw through 1 kΩ and a switch. The target delay is 0.35–1.4 µs plus at most 0.2 µs switch latency. At the shortest 3 µs break, 1.4 µs remains for at least 11 time constants at 1220 Ω and 100 pF. Check that hold opens within 0.2 µs and DUMP never starts before 0.35 µs. DUMP drops on reselection. The resistor limits any switching overlap to about 5 mA at 5 V. No live source shares its raw node with another. Verify raw decay below 1 mV before the next lane, peak glitches during discharge and aperture disturbance below 1 mV on the held node. Check decoder wrap as well as adjacent steps.

Eight equal 10 kΩ sections span +REF. Select taps 0–7, so position = 5(i−1)/8 V. At midscale the 20 kΩ Thevenin resistance into 1 MΩ costs 49.5 mV including 210 Ω. With opposing 1% halves add 25 mV. Require an external decoder with thresholds halfway between nominal addresses and delay reading for 1 ms after CLK. No position sample during a break. A shared attenuator after the selection would lose the independent levels.

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | High resets and wins over clock | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iIN | IN | Signal divided between selected destination and dry path | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sLV1 | LV1 | Raise to divert more of slice 1 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| oOUT1 | OUT1 | Drive tap 1 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV2 | LV2 | Raise to divert more of slice 2 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| oOUT2 | OUT2 | Drive tap 2 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV3 | LV3 | Raise to divert more of slice 3 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| oOUT3 | OUT3 | Drive tap 3 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV4 | LV4 | Raise to divert more of slice 4 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| oOUT4 | OUT4 | Drive tap 4 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV5 | LV5 | Raise to divert more of slice 5 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| oOUT5 | OUT5 | Drive tap 5 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV6 | LV6 | Raise to divert more of slice 6 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 6 owns the beat, independent of level |
| oOUT6 | OUT6 | Drive tap 6 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV7 | LV7 | Raise to divert more of slice 7 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 7 owns the beat, independent of level |
| oOUT7 | OUT7 | Drive tap 7 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sLV8 | LV8 | Raise to divert more of slice 8 | up increases send 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 8 owns the beat, independent of level |
| oOUT8 | OUT8 | Drive tap 8 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oDRY | DRY | Filtered IN less filtered live taps | ±5 V | tends to filtered IN during blank | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oPOS | POS | Eight address voltages, first is zero | 0–4.375 V nominal | decays during blank, read after 1 ms | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Timing and conversion

A CD4017BM96 runs on the local 5 V rail. Clock inhibit stays low. Reset is NAND(RUN, /WRAP), with RUN true only after READY rises and RST falls. READY uses 100 kΩ × 1 µF and a discharge diode. Hold an external reset for a slow or interrupted ramp. The first playable position is **already one** during reset. Count Q0 through Q(n−1). Qn charges the 10 kΩ / 1 nF wrap detector, which resets the counter to zero and stretches reset while the capacitor discharges. During wrap Q0 may turn on before reset finishes. The counter remains on one.

Clock qualification and each lane use 10 kΩ × 1 nF. A raw Q must agree with its delayed copy before L rises. Q falling immediately disables L. At the HC132 4.5 V test thresholds 1.55–3.15 V, ideal rise delay is −10 µs ln(1−VT/4.5) = 4.22–12.04 µs. Allow 3–15 µs per stage as a test target. Check CD4017 drive, actual 5 V thresholds, propagation and the **minimum** wrap pulse against 260 ns reset and 400 ns recovery at 5 V. A short wrap can leave the instrument in an unused state. Require a complete wrap within 100 µs, no overlapping enables and a low clock before the next accepted rise. A reset edge within the comparator uncertainty window can truncate an event. Reject false triggers.

One high L drives a lamp through 2.2 kΩ. At 5.25 V and assumed 1.6 V red drop this draws ≤1.68 mA with −1% resistance. Confirm logic high ≥2 V at the TMUX and low ≤0.8 V with switch loading. Test actual brightness, sweep and the physical orientation of both switch throws where fitted.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Half send at loaded jack | 2 × 1M/(1M+2500+210) × 100/101.5 | 1.96512 V | 10 kΩ track at half, 100 kΩ destination |
| Positive rail screen | 6 × 6 + 0 × 8 + 6 × 0.025 + 8 + 16 + 0 + 2 + 1 | 63.15 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 6 × 6 + 0 × 8 + 6 × 0.025 + 8 | 44.15 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 32.85 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Hot positive margin with one short | 96 − 63.150 − 12/1.485 | 24.769 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 44.150 − 12/1.485 | 43.769 mA | 50 °C provisional PTC limit, one saturated output |

The allocations use 6 mA per quad including parked channels, 8 mA per VCA package, 25 µA per switch package per rail, 8 mA for signal, ladder and cable drive, 16 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. The 16 mA logic envelope includes 6 mA regulator overhead, 2 mA lamp, 4 mA comparator pulls, 1 mA divider and 3 mA CMOS margin. Check the dynamic fanout on every edge. REF5050 input, noise and ESR networks follow the reference recipe. Require 1–50 µF effective output C and ≤1.5 Ω total ESR. Allow 1.2 mA quiescent, 0.098 mA inverter and 0.064 mA ladder.

At 12 V input the regulator power bound is 192 mW, about 22.1 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 71.231 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · A high impedance idle tap can prolong the previous send.

Inject 4 V, step past five with all other tracks down and monitor every OUT and DRY into 1 MΩ. Repeat into 100 kΩ against the loaded targets.

**Proposed pass condition** · After 1 ms on five require OUT5 and DRY each within 60 mV of 2 V. On six require DRY within 60 mV of 4 V and OUT5 below 20 mV. For 100 kΩ use 1.970 and 3.941 V targets with the same tolerance.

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
| sense | route | IN | buffered analog | local |
| route | out | OUT1…8, DRY, POS | analog or event | local |
| time | hand | L1 | qualified one-hot | link4 |
| time | hand | L2 | qualified one-hot | link4 |
| time | hand | L3 | qualified one-hot | link5 |
| time | hand | L4 | qualified one-hot | link5 |
| time | hand | L5 | qualified one-hot | link6 |
| time | hand | L6 | qualified one-hot | link6 |
| time | hand | L7 | qualified one-hot | link7 |
| time | hand | L8 | qualified one-hot | link7 |
| hand | route | L1…L8 | switch enables | local |
| hand | route | +REF | POS ladder feed | local |
| sense | hand | IN | buffered track feed | local |
| hand | route | LV1…LV8 | attenuated taps | local |
| time | route | DUMP1 | delayed idle clamp | link8 |
| time | route | DUMP2 | delayed idle clamp | link8 |
| time | route | DUMP3 | delayed idle clamp | link9 |
| time | route | DUMP4 | delayed idle clamp | link9 |
| time | route | DUMP5 | delayed idle clamp | link10 |
| time | route | DUMP6 | delayed idle clamp | link10 |
| time | route | DUMP7 | delayed idle clamp | link11 |
| time | route | DUMP8 | delayed idle clamp | link11 |
| rack | sense | GND | local return | link1 |
| rack | sense | GND | local return | link3 |
| rack | sense | GND | local return | link4 |
| rack | sense | GND | local return | link5 |
| rack | sense | GND | local return | link6 |
| rack | sense | GND | local return | link7 |
| rack | sense | GND | local return | link8 |
| rack | sense | GND | local return | link9 |
| rack | sense | GND | local return | link10 |
| rack | sense | GND | local return | link11 |

## Package allocation

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| ref.ic | 1 reference | — | ref.ic.VCC |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 sense/iIN sense follower, local feedback · 8/9/10 out/oOUT1 plus audio, unity feedback before limit · 14/13/12 out/oOUT2 plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oOUT3 plus audio, unity feedback before limit · 7/6/5 out/oOUT4 plus audio, unity feedback before limit · 8/9/10 out/oOUT5 plus audio, unity feedback before limit · 14/13/12 out/oOUT6 plus audio, unity feedback before limit | — | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.amp.3 | 1/2/3 out/oOUT7 plus audio, unity feedback before limit · 7/6/5 out/oOUT8 plus audio, unity feedback before limit · 8/9/10 out/oDRY plus audio, unity feedback before limit · 14/13/12 out/oPOS plus CV, split feedback at tip and driver | — | pool.Front.amp.3.VCC, pool.Front.amp.3.VEE |
| wheel | 3 lane 1 · 2 lane 2 · 4 lane 3 · 7 lane 4 · 10 lane 5 · 1 lane 6 · 5 lane 7 · 6 lane 8 · 9 wrap reset request | 11 isolated | wheelBy0 |
| timenand1 | 1/2/3 INV RST to /RST · 4/5/6 READY and /RST to INIT high during reset · 9/10/8 INV INIT to RUN · 12/13/11 INV WRAP to /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN and /WRAP to counter reset · 4/5/6 INV DELAY to /TICK · 9/10/8 INV /TICK to TICK · 12/13/11 Q0 and late 1 to /L1 | — | timenand2By0 |
| timenand3 | 1/2/3 INV /L1 to L1 · 4/5/6 Q1 and late 2 to /L2 · 9/10/8 INV /L2 to L2 · 12/13/11 Q2 and late 3 to /L3 | — | timenand3By0 |
| timenand4 | 1/2/3 INV /L3 to L3 · 4/5/6 Q3 and late 4 to /L4 · 9/10/8 INV /L4 to L4 · 12/13/11 Q4 and late 5 to /L5 | — | timenand4By0 |
| timenand5 | 1/2/3 INV /L5 to L5 · 4/5/6 Q5 and late 6 to /L6 · 9/10/8 INV /L6 to L6 · 12/13/11 Q6 and late 7 to /L7 | — | timenand5By0 |
| timenand6 | 1/2/3 INV /L7 to L7 · 4/5/6 Q7 and late 8 to /L8 · 9/10/8 INV /L8 to L8 · 12/13/11 /L1 and release1 to /DUMP1 | — | timenand6By0 |
| timenand7 | 1/2/3 INV /DUMP1 to DUMP1 · 4/5/6 /L2 and release2 to /DUMP2 · 9/10/8 INV /DUMP2 to DUMP2 · 12/13/11 /L3 and release3 to /DUMP3 | — | timenand7By0 |
| timenand8 | 1/2/3 INV /DUMP3 to DUMP3 · 4/5/6 /L4 and release4 to /DUMP4 · 9/10/8 INV /DUMP4 to DUMP4 · 12/13/11 /L5 and release5 to /DUMP5 | — | timenand8By0 |
| timenand9 | 1/2/3 INV /DUMP5 to DUMP5 · 4/5/6 /L6 and release6 to /DUMP6 · 9/10/8 INV /DUMP6 to DUMP6 · 12/13/11 /L7 and release7 to /DUMP7 | — | timenand9By0 |
| timenand10 | 1/2/3 INV /DUMP7 to DUMP7 · 4/5/6 /L8 and release8 to /DUMP8 · 9/10/8 INV /DUMP8 to DUMP8 | 12/13/11 both inputs ground, output isolated | timenand10By0 |
| routemux1 | 3/1/2 LV1 / L1 / raw1 · 14/16/15 clear1 / DUMP1 / ground · 11/9/10 P0 / L1 / position, P0 grounded · 6/8/7 LV2 / L2 / raw2 | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 clear2 / DUMP2 / ground · 14/16/15 P1 / L2 / position, P0 grounded · 11/9/10 LV3 / L3 / raw3 · 6/8/7 clear3 / DUMP3 / ground | — | routemux2By0, routemux2By1 |
| routemux3 | 3/1/2 P2 / L3 / position, P0 grounded · 14/16/15 LV4 / L4 / raw4 · 11/9/10 clear4 / DUMP4 / ground · 6/8/7 P3 / L4 / position, P0 grounded | — | routemux3By0, routemux3By1 |
| routemux4 | 3/1/2 LV5 / L5 / raw5 · 14/16/15 clear5 / DUMP5 / ground · 11/9/10 P4 / L5 / position, P0 grounded · 6/8/7 LV6 / L6 / raw6 | — | routemux4By0, routemux4By1 |
| routemux5 | 3/1/2 clear6 / DUMP6 / ground · 14/16/15 P5 / L6 / position, P0 grounded · 11/9/10 LV7 / L7 / raw7 · 6/8/7 clear7 / DUMP7 / ground | — | routemux5By0, routemux5By1 |
| routemux6 | 3/1/2 P6 / L7 / position, P0 grounded · 14/16/15 LV8 / L8 / raw8 · 11/9/10 clear8 / DUMP8 / ground · 6/8/7 P7 / L8 / position, P0 grounded | — | routemux6By0, routemux6By1 |
| routeC20573271 | 1/2/3 raw1 follower → tap1 · 7/6/5 raw2 follower → tap2 · 8/9/10 raw3 follower → tap3 · 14/13/12 raw4 follower → tap4 | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 raw5 follower → tap5 · 7/6/5 raw6 follower → tap6 · 8/9/10 raw7 follower → tap7 · 14/13/12 raw8 follower → tap8 | — | routeC20573272By0, routeC20573272By1 |
| routeC20573273 | 1/2/3 DRY plus and minus balanced nine-arm difference → DRY | 7/6/5 plus ground, local unity feedback, OUT isolated · 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573273By0, routeC20573273By1 |

## P107-Core · proposed population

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
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iIN.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iIN.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | iIN.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 10 | oOUT1.panel, oOUT2.panel, oOUT3.panel, oOUT4.panel, oOUT5.panel, oOUT6.panel, oOUT7.panel, oOUT8.panel, oDRY.panel, oPOS.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 10 | oOUT1.limit, oOUT2.limit, oOUT3.limit, oOUT4.limit, oOUT5.limit, oOUT6.limit, oOUT7.limit, oOUT8.limit, oDRY.limit, oPOS.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oPOS.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oPOS.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 11 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 11 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.Front.cmp.1.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.amp.3.VCC, pool.Front.amp.3.VEE | assembly |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.Front.amp.1, pool.Front.amp.2, pool.Front.amp.3 | assembly |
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
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR6 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC6 | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR7 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC7 | assembly |
| Rear | nonoverlap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR8 | assembly |
| Rear | nonoverlap | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC8 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV1 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV1LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed1 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix1 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match1 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR1 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC1 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit1 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV2 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV2LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed2 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix2 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match2 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR2 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC2 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit2 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV3 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV3LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed3 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix3 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match3 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR3 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC3 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit3 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV4 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV4LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed4 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix4 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match4 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR4 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC4 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit4 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder4 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV5 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV5LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed5 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix5 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match5 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR5 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC5 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit5 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder5 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV6 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV6LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed6 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix6 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match6 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR6 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC6 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit6 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder6 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV7 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV7LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed7 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix7 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match7 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR7 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC7 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit7 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder7 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sLV8 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sLV8LED | assembly |
| Front | idle discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed8 | assembly |
| Front | dry subtraction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | mix8 | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | match8 | assembly |
| Rear | delayed clear | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpR8 | assembly |
| Rear | delayed clear | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | dumpC8 | assembly |
| Front | discharge limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | dumpLimit8 | assembly |
| Front | address ladder | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ladder8 | assembly |
| Front | address discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | posIdle | assembly |
| Front | dry balance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | dryIn | assembly |
| Front | dry feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | dryFb | assembly |
| Front | dry compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | dryCf | assembly |
| Front | dry balance | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | dryMatch | assembly |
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
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand8By0 | assembly |
| Rear | timenand8 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand8 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand9By0 | assembly |
| Rear | timenand9 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand9 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand10By0 | assembly |
| Rear | timenand10 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand10 | assembly, application |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux6By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux6By1 | assembly |
| Front | routemux6 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux6 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573273By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573273By1 | assembly |
| Front | routeC20573273 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573273 | assembly |

Proposed fitted total 242

- Separate finish · 3 × black jack nut and silver washer
- Separate finish · 10 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
