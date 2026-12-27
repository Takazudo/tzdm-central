# P126-Core · Pendulum

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P126-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Catch the phrase between 2 and 6. Feed LEFT to a drum, then lower TURN6 to let the row escape.

**Core population** · No kick input. Both lamps remember the last direction.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · decoded clock"]
  sense["Front · protected inputs"]
  hand["Front · Pair each TURN with its note"]
  route["Front · One live wiper bank"]
  out["Front · isolated drivers"]
  rack -->|"5V"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return"| route
  sense -->|"protected rails and return"| hand
  sense -->|"CLK, RST"| time
  hand -->|"V1 … V7 (7 lines)"| route
  time -->|"S1 … S7 (7 lines)"| route
  route -->|"S1 to step 1 … S7 to step 7 (7 lines)"| hand
  route -->|"CV"| out
  time -->|"A … wentR (5 lines)"| hand
  hand -->|"turnSense"| time
  time -->|"LEFT, RIGHT"| out
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | Minimum 20 ms period with both levels ≥8 ms | Direction register, jam counter, two-phase decode |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Pair each TURN with its note | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | One live wiper bank | One-hot SPST selection after individual followers |
| out | Front | Isolate cables | CV, LEFT, RIGHT | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | Minimum 20 ms period with both levels ≥8 ms |
| Startup | Wait 500 ms for rails with CLK low, assert reset through slow ramps. |
| Reset | Park at 1, preset travel right, parity clear. Hold RST at least 10 ms, release with CLK low for 10 ms. |
| Simultaneous | Reset wins, discards events and drives pulses low. Only a landing changes turnaround parity. |
| Clipping | Limit performance inputs to listed ranges. Remove overdrive, which may saturate amplifiers or inject clamp current. |
| Inactive | At 1 facing right, no event. Event outputs return low. Unselected wipers stay buffered and disconnected. |
| Failure | Ignore output on interrupted rails, stuck selector, unstable reference or overload. |
| Recovery | Remove the fault, restart both rails and repeat reset with CLK low. Verify the first visit before patching. |
| Impedance | Keep wipers and feedback on Front. Cross logic, return and power, plus the conditioned paths listed below. Check coupling and skew before adoption. |
| Depth with cable | Provisional two-board depth 1.5 + 10 + 2 × 1.6 + 12 + 16.6 = 43.3 mm including rear plug, about 53 mm allowing bend. Verify engagement, connector count, stack and cable. |

The rising edge captures direction, the delayed edge counts and a later strobe samples only the arrived contact. Wrap is modular, without implicit reversal. Keep contacts stable for 5 ms each side of CLK.

| State | Condition | Transaction | Result |
| --- | --- | --- | --- |
| Position p, direction d | CLK rises | Capture d, blank switches, count p+d | Hold d on direction lamp |
| Count 0 or 8 | Low bits 000 | Reload 7 or 1, no extra clock | No event on reload |
| Valid new note | Land once | XOR turn parity with new lever | Select note, pulse travelled side after settling |
| Between beats | Edit lever | Retain both stored bits | No new pulse |

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Advance on rising edge | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iRST | RST | High parks transport and vetoes events | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| sV1 | V1 | Tune landing 1 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| sV2 | V2 | Tune landing 2 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| sV3 | V3 | Tune landing 3 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| sV4 | V4 | Tune landing 4 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| sV5 | V5 | Tune landing 5 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| sV6 | V6 | Tune landing 6 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 6 owns the beat, independent of level |
| sV7 | V7 | Tune landing 7 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 7 owns the beat, independent of level |
| oCV | CV | Live selected fader, unquantized | 0–5 V | At 1 facing right, no event | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| tTURN1 | TURN1 | Reverse on arrival at 1 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tTURN2 | TURN2 | Reverse on arrival at 2 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tTURN3 | TURN3 | Reverse on arrival at 3 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tTURN4 | TURN4 | Reverse on arrival at 4 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tTURN5 | TURN5 | Reverse on arrival at 5 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tTURN6 | TURN6 | Reverse on arrival at 6 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tTURN7 | TURN7 | Reverse on arrival at 7 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| oLEFT | LEFT | Pulse on move to the left | 0 or 5 V | 0 V | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oRIGHT | RIGHT | Pulse on move to the right | 0 or 5 V | 0 V | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| extra-LEFT | L | Last travel LEFT | red indicator | RIGHT after reset | 2.2 kΩ series | Steady until direction changes |
| extra-RIGHT | R | Last travel RIGHT | red indicator | RIGHT after reset | 2.2 kΩ series | Steady until direction changes |

## Timing and conversion

Use active-high 5 V logic. The travel register samples wantR on the squared rising edge and holds wentR throughout the move. Entering reset presets that register and clears parity. A 100 kΩ × 1 µF ready filter inhibits operation during a clean ramp. The Schottky discharges toward the falling rail. Hold external RST during a slow or interrupted rise. With CLK low no movement is possible.

1. Immediately blank the display decoder with rise AND NOT land. The 10 kΩ × 1 nF step delay gives direction setup before the CD4029B rises. Its 5 V U/D setup requirement is 340 ns. Binary positions are 1–7. The separate always-on decoder sees low bits zero after either 7→8 or 1→0. A 4.7 kΩ × 1 nF Schmitt delay filters address skew, then PE loads 1 when going right and 7 when going left. The opposite transition back through that filter stretches preset. Reset forces 1 regardless of the clock.
2. A 22 kΩ × 10 nF delay from rise strobes land once. The 4051 reads one maintained TURN at the new low bits. Its 22 kΩ discharge and 1 kΩ return give <12 µs to settle to 1% for a provisional 500 Ω switch and 100 pF. Only land clocks the parity update. The display decoder now enables one fader and light. The bus can droop during blanking. No sample-and-hold is claimed.
3. Delay land by (100 + 100) kΩ × 10 nF before send. The earliest screened pulse is 752 µs after reopening. Verify the CV is within 25 mV of target before it rises. Qualify the selected direction with run AND send AND NOT end. End follows send through 100 kΩ × 10 nF. Require 0.35–1.4 ms high at the jack and one clean edge. Both lamps show held travel regardless of pulse width. Verify the cable response against the receiving gate.

Using the 4.5 V Schmitt threshold examples 1.55–3.15 V, −ln(1−VT/VCC) spans 0.422–1.204. Screen 0.40–1.25 times RC with factors 0.94–1.07 for component spread. Count starts 3.76–13.38 µs after capture. Require blank by 2 µs, skew below 0.5 µs, PE width ≥1 µs versus 130 ns at 5 V, and jam settled by 40 µs including the round trip. Earliest land is 82.72 µs. The two cascaded discharge delays can total about 5.4 ms. Verify 8 ms low is enough to rearm. Check actual thresholds at 4.75–5.25 V, slow crossings, feedback hold times, start races and every wrap. These are design screens.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Shortest landing delay scenario | 220 × 0.94 × 0.40 | 82.72 µs | −6% RC, Schmitt fraction estimate |
| Positive rail screen | 3 × 6 + 2 × 0.025 + 4 + 18 + 0 + 5.88 + 1 | 46.93 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 3 × 6 + 2 × 0.025 + 4 | 22.05 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 49.07 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Hot positive margin with one short | 96 − 46.930 − 12/1.485 | 40.989 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 22.050 − 12/1.485 | 65.869 mA | 50 °C provisional PTC limit, one saturated output |

At V7 set to 4 V, the active follower drives S7 through 1 kΩ. With a provisional 210 Ω switch and 1 MΩ return, 4 × 10⁶ / 1001210 = 3.9952 V at the CV driver. Tip feedback corrects the 1.5 kΩ cable drop. Require ±25 mV from the measured wiper after 2 ms at 100 kΩ and 500 pF. See [error and fault budgets](evidence.md) for the temperature and switch assumptions.

The allocations use 6 mA per quad including parked channels, 25 µA per switch package per rail, 4 mA for signal, ladder and cable drive, 18 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. The reference allocation is 5.88 mA including 1.4 mA overhead, 0.64 mA per worst-case track and 0.065 mA per knob. Within the logic budget allow 6 mA regulator overhead, 4 mA lamps, 4 mA comparator pulls, 1.7 mA for seven raised TURN inputs (7 × 5.25 / 21.78 kΩ), 0.2 mA divider and 2.1 mA CMOS margin. Verify transient RC charging and fanout.

At 12 V input the regulator power bound is 216 mW, about 24.8 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 55.011 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · One stop toggles direction twice while the clock is paused.

Start on 3 heading right. Keep TURN2 and TURN6 raised for all eight visits, pausing CLK low for 30 s after landing on 6. Resume with both still raised. Separately reset with no turns and clock seven times. Then reset with only TURN2 raised, clock to 2, lower TURN2 after the landing and clock twice more.

**Proposed pass condition** · Visit 4,5,6,5,4,3,2,3 with RIGHT,RIGHT,RIGHT,LEFT,LEFT,LEFT,LEFT,RIGHT and no extra event during the pause. The separate forward run visits 2,3,4,5,6,7,1 on RIGHT. The reverse run visits 2,1,7 on RIGHT,LEFT,LEFT. Neither free wrap reverses travel.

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
| hand | route | V1 | buffered 0–5 V | local |
| time | route | S1 | active high one-hot | link4 |
| route | hand | S1 to step 1 | lamp shares address | local |
| hand | route | V2 | buffered 0–5 V | local |
| time | route | S2 | active high one-hot | link4 |
| route | hand | S2 to step 2 | lamp shares address | local |
| hand | route | V3 | buffered 0–5 V | local |
| time | route | S3 | active high one-hot | link5 |
| route | hand | S3 to step 3 | lamp shares address | local |
| hand | route | V4 | buffered 0–5 V | local |
| time | route | S4 | active high one-hot | link5 |
| route | hand | S4 to step 4 | lamp shares address | local |
| hand | route | V5 | buffered 0–5 V | local |
| time | route | S5 | active high one-hot | link6 |
| route | hand | S5 to step 5 | lamp shares address | local |
| hand | route | V6 | buffered 0–5 V | local |
| time | route | S6 | active high one-hot | link6 |
| route | hand | S6 to step 6 | lamp shares address | local |
| hand | route | V7 | buffered 0–5 V | local |
| time | route | S7 | active high one-hot | link7 |
| route | hand | S7 to step 7 | lamp shares address | local |
| route | out | CV | selected voltage to tip feedback driver | local |
| time | hand | A | counter bit to TURN scanner | link7 |
| time | hand | B | counter bit to TURN scanner | link8 |
| time | hand | C | counter bit to TURN scanner | link8 |
| hand | time | turnSense | selected 5 V contact | link9 |
| time | out | LEFT | positive logic pulse | link9 |
| time | hand | wentL | held direction to lamp | link10 |
| time | out | RIGHT | positive logic pulse | link10 |
| time | hand | wentR | held direction to lamp | link11 |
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
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 out/oCV plus CV, split feedback at tip and driver · 8/9/10 out/oLEFT plus audio, unity feedback before limit · 14/13/12 out/oRIGHT plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| motion | 1/2/3/4/5/6 5V / wantR / rise / run / wentR / wentL · 13/12/11/10/9/8 run / nextTurn / land / 5V / turnParity / noTurn | — | motionBy0 |
| position | 1 binary 1–7, jam 001 or 111 | — | positionBy0 |
| wrap | 15 nZero for 000 or 1000 | 14 output isolated · 13 output isolated · 12 output isolated · 11 output isolated · 10 output isolated · 9 output isolated · 7 output isolated | wrapBy0 |
| show | 14 nS1 · 13 nS2 · 12 nS3 · 11 nS4 · 10 nS5 · 9 nS6 · 7 nS7 | 15 Y0 open at transient zero | showBy0 |
| turns | 14 TURN1 · 15 TURN2 · 12 TURN3 · 1 TURN4 · 5 TURN5 · 2 TURN6 · 4 TURN7 | 13 Y0 ground | turnsBy0 |
| handC20573271 | 1/2/3 V1 wiper follower, OUT to minus · 7/6/5 V2 wiper follower, OUT to minus · 8/9/10 V3 wiper follower, OUT to minus · 14/13/12 V4 wiper follower, OUT to minus | — | handC20573271By0, handC20573271By1 |
| handC20573272 | 1/2/3 V5 wiper follower, OUT to minus · 7/6/5 V6 wiper follower, OUT to minus · 8/9/10 V7 wiper follower, OUT to minus | 14/13/12 plus ground, local unity feedback, OUT isolated | handC20573272By0, handC20573272By1 |
| routemux1 | 3/1/2 isolated V1 / S1 / CV · 14/16/15 isolated V2 / S2 / CV · 11/9/10 isolated V3 / S3 / CV · 6/8/7 isolated V4 / S4 / CV | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 isolated V5 / S5 / CV · 14/16/15 isolated V6 / S6 / CV · 11/9/10 isolated V7 / S7 / CV | 6/8/7 S, D, SEL grounded | routemux2By0, routemux2By1 |
| timenand1 | 1/2/3 readyRC / readyRC → nready · 4/5/6 nready / nready → ready · 9/10/8 RST / RST → nReset · 12/13/11 ready / nReset → nrun | — | timenand1By0 |
| timenand2 | 1/2/3 nrun / nrun → run · 4/5/6 CLK / CLK → nClock · 9/10/8 nClock / nClock → rise · 12/13/11 stepRC / stepRC → nstep | — | timenand2By0 |
| timenand3 | 1/2/3 nstep / nstep → step · 4/5/6 landRC / landRC → nland · 9/10/8 nland / nland → land · 12/13/11 sendRC / sendRC → nsend | — | timenand3By0 |
| timenand4 | 1/2/3 nsend / nsend → send · 4/5/6 endRC / endRC → nend · 9/10/8 nend / nend → end · 12/13/11 rise / nland → nblank | — | timenand4By0 |
| timenand5 | 1/2/3 nblank / nblank → blank · 4/5/6 send / nend → nwindow · 9/10/8 nwindow / nwindow → window · 12/13/11 window / run → nvalid | — | timenand5By0 |
| timenand6 | 1/2/3 nvalid / nvalid → valid · 4/5/6 turnParity / turnParity → wantR · 9/10/8 notZeroRC / notZeroRC → nnotZero · 12/13/11 nnotZero / nnotZero → notZero | — | timenand6By0 |
| timenand7 | 1/2/3 run / notZero → PE · 4/5/6 nS1 / nS1 → S1 · 9/10/8 nS2 / nS2 → S2 · 12/13/11 nS3 / nS3 → S3 | — | timenand7By0 |
| timenand8 | 1/2/3 nS4 / nS4 → S4 · 4/5/6 nS5 / nS5 → S5 · 9/10/8 nS6 / nS6 → S6 · 12/13/11 nS7 / nS7 → S7 | — | timenand8By0 |
| timenand9 | 1/2/3 turnSense / turnSense → nHit · 4/5/6 nHit / nHit → hit · 9/10/8 hit / noTurn → nSet · 12/13/11 nHit / turnParity → nKeep | — | timenand9By0 |
| timenand10 | 1/2/3 nSet / nKeep → nextTurn · 4/5/6 wentL / valid → nLEFT · 9/10/8 nLEFT / nLEFT → LEFT · 12/13/11 wentR / valid → nRIGHT | — | timenand10By0 |
| timenand11 | 1/2/3 nRIGHT / nRIGHT → RIGHT | 4/5/6 both inputs ground, output isolated · 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | timenand11By0 |

## P126-Core · proposed population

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
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iCLK.panel, iRST.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oCV.panel, oLEFT.panel, oRIGHT.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oCV.limit, oLEFT.limit, oRIGHT.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oCV.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oCV.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 11 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 11 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.Front.amp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 3 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.cmp.1.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV1LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S1Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S1Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV2LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S2Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S2Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV3LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S3Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S3Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV4LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S4Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S4Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV5 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV5LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S5Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S5Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV6 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV6LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S6Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S6Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV7 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sV7LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S7Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S7Off | assembly |
| Front | bank discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | CVRest | assembly |
| Rear | Schmitt delay | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | readyR | assembly |
| Rear | Schmitt delay | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | readyC | assembly |
| Rear | POR discharge | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | bleed | assembly, suffix |
| Rear | Schmitt delay | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | stepR | assembly |
| Rear | Schmitt delay | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | stepC | assembly |
| Rear | Schmitt delay | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | landR | assembly |
| Rear | Schmitt delay | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | landC | assembly |
| Rear | settling allowance | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | settle | assembly |
| Rear | Schmitt delay | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | sendR | assembly |
| Rear | Schmitt delay | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | sendC | assembly |
| Rear | Schmitt delay | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | endR | assembly |
| Rear | Schmitt delay | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | endC | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | motionBy0 | assembly |
| Rear | motion · time | dual positive edge D register | logic levels per 4.5 V table | 2–6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | motion | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | positionBy0 | assembly |
| Rear | position · time | presettable binary up/down counter | Timing and levels depend on supply and load | 3–18 V | Texas Instruments | CD4029BM96 | SOIC-16 | 296-38054-1-ND | unresolved | 1 | position | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | wrapBy0 | assembly |
| Rear | wrap · time | 3-to-8 active-low decode | Timing and levels depend on supply and load | 2–6 V | Texas Instruments | SN74HC138PWR | TSSOP-16 (PW) | 296-8228-1-ND | unresolved | 1 | wrap | assembly, application |
| Rear | Schmitt delay | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | notZeroR | assembly |
| Rear | Schmitt delay | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | notZeroC | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | showBy0 | assembly |
| Rear | show · time | 3-to-8 active-low decode | Timing and levels depend on supply and load | 2–6 V | Texas Instruments | SN74HC138PWR | TSSOP-16 (PW) | 296-8228-1-ND | unresolved | 1 | show | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | turnsBy0 | assembly |
| Front | turns · hand | 8:1 CMOS scanner | on resistance depends on signal | 2–10 V, signals within rails | Nexperia | 74HC4051PW,118 | TSSOP-16 | C5645 | unresolved | 1 | turns | assembly, suffix, application |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN1 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw1 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN2 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw2 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN3 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw3 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN4 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw4 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN5 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw5 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN6 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw6 | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tTURN7 | assembly, manufacturer evidence, contacts |
| Front | down and break bias | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | throw7 | assembly |
| Front | return isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | senseSeries | assembly |
| Front | event default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | LEFTOff | assembly |
| Front | indicator | red 0402 | See limits, no nominal passive tolerance | 25 mA, 60 mW absolute at 25 C, brightness at low current open | Kingbright | APG1005SEC/E-T | 0402 (1.0 x 0.5 mm) SMD LED | C5360599 | unresolved | 1 | extra-LEFT | assembly, brightness |
| Front | direction current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | LEFTLamp | assembly |
| Front | event default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | RIGHTOff | assembly |
| Front | indicator | red 0402 | See limits, no nominal passive tolerance | 25 mA, 60 mW absolute at 25 C, brightness at low current open | Kingbright | APG1005SEC/E-T | 0402 (1.0 x 0.5 mm) SMD LED | C5360599 | unresolved | 1 | extra-RIGHT | assembly, brightness |
| Front | direction current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | RIGHTLamp | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By1 | assembly |
| Front | handC20573271 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By1 | assembly |
| Front | handC20573272 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | quad normally open switch | leakage max 20 pA off at 25 °C, ±15 V | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | quad normally open switch | leakage max 20 pA off at 25 °C, ±15 V | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand1By0 | assembly |
| Rear | timenand1 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand2By0 | assembly |
| Rear | timenand2 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand3By0 | assembly |
| Rear | timenand3 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand3 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand4By0 | assembly |
| Rear | timenand4 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand4 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand5By0 | assembly |
| Rear | timenand5 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand5 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand6By0 | assembly |
| Rear | timenand6 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand6 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand7By0 | assembly |
| Rear | timenand7 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand7 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand8By0 | assembly |
| Rear | timenand8 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand8 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand9By0 | assembly |
| Rear | timenand9 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand9 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand10By0 | assembly |
| Rear | timenand10 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand10 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand11By0 | assembly |
| Rear | timenand11 · time | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand11 | assembly |

Proposed fitted total 177

- Separate finish · 2 × black jack nut and silver washer
- Separate finish · 3 × red jack nut and silver washer
- Separate finish · 7 × toggle nut, washer and 1.4 mm spacer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate mechanical · 2 × Red direction light guide
