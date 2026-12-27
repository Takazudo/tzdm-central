# P109-Core · Return Trip

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P109-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Loop each send into its return. Set the third mix halfway and unplug only R3 during playback.

**Core population** · BLEND feeds OUT directly. Empty active R uses the local dry normal.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · decoded clock"]
  sense["Front · protected inputs"]
  hand["Front · Mix each dry and returned pair at the track"]
  route["Front · Switch the active send and pre-blended wiper together"]
  out["Front · isolated drivers"]
  rack -->|"5V"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, IN and R1…4"| route
  sense -->|"protected rails and return, dry and returns"| hand
  sense -->|"CLK, RST"| time
  route -->|"S1…4 and OUT"| out
  time -->|"L1, L2, L3, L4"| hand
  hand -->|"L1…L4, mix1…4"| route
  out -->|"send normals 1…4"| sense
  time -->|"HIT"| out
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | 10–1000 ms between accepted rises, high and low ≥1 ms | Decoded counter with delayed turn-on |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Mix each dry and returned pair at the track | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Switch the active send and pre-blended wiper together | Independent send and wet selection with switched normals |
| out | Front | Isolate cables | S1…4 and OUT | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | 10–1000 ms between accepted rises, high and low ≥1 ms |
| Startup | READY starts low. Allow 500 ms for startup, present CLK low and reset to one. Step one is active even without a clock. |
| Reset | Hold RST high ≥1 ms to force Q0. Allow ≥1 ms low to arm. First subsequent rise advances to two. No count or HIT if released into high CLK. Rearm with both CLK and delayed CLK low. |
| Simultaneous | RST dominates. A reset holds the first lane. Manual track changes are continuous, with no clock setup guarantee. |
| Clipping | No limiter in the musical path. Overrange may saturate stages or violate switch and clamp limits. Remove the source. |
| Inactive | Idle S jacks discharge to zero. Idle returns stay out of the mix. |
| Failure | Ignore outputs on one-rail loss, incomplete start, overload or stuck address. Disconnect power before cable repair. |
| Recovery | Remove faults, restore both rails, wait 500 ms and assert reset with clock low. Check the first complete lap before use. |
| Impedance | Keep high impedance wipers, storage, feedback and sense nodes on Front. Cross only supplies, conditioned logic. |
| Depth with cable | Two boards. Allow about 43.3 mm through the rear plug and 53 mm including bend by 3U precedent. Cable and mating tolerances unverified. |

One bank connects IN to one 100 kΩ loaded send. Use the driver before its tip resistor as the local return normal through a separate 1.5 kΩ limit. It follows dry only while selected and tends to zero when idle. A patched zero still counts as a return. Hot insertion can bridge contacts. Confirm that the normal disconnects without dragging the send.

Drive each track between the buffered input and its own buffered return. A second bank selects one isolated wiper. Its fraction f gives BLEND = (1−f)IN + fR. Even at opposite ±5 V ends, 10 V / 8 kΩ = 1.25 mA per track, ≤5 mA common drive and 12.5 mW per track. Check actual track derating. At mid travel the 1 MΩ load with 3 kΩ source, 1 kΩ isolation and 210 Ω switch loses 0.42%. This passive interpolation replaces a switched control and OTA pair to avoid transconductance scale and bias matching errors. It trades those errors for wiper noise. Compare this candidate during electrical review.

Reset clears a cross-coupled NAND latch through RUN. Its active-low set is NAND(RUN, LOW). LOW requires both the conditioned direct clock and its delayed copy low. TICK = ARMED AND RAWTICK feeds both counter and timer. While CLK stays high through reset release, the latch remains clear, so neither TICK rises nor does the CD74HC221 leave clear. On a low, qualify LOW only after the delayed clock falls, set ARMED and release clear while B is low. Only the subsequent rising TICK can advance the counter and fire true Q pin 13. Require ≥1 ms low for qualification and verify propagation races including reset during the RC delay. Duration estimate 0.7 × 37.4 kΩ × 10 nF = 262 µs. Check actual width, since the retained guaranteed timing example uses different components. HIT leads the settled send by the decoder delay. Reject an edge during reset, including clear release into a high clock.

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | High resets and wins over clock | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iIN | IN | Dry bus and source for all four loops | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oHIT | HIT | Attack marker, independent of wet level | 0 or 5 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oS1 | S1 | Effect feed 1 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| iR1 | R1 | Effect return 1 | ±5 V | S1 pre-limit through 1.5 kΩ | 1 MΩ shunt, source ≤100 Ω | — |
| sSEND1 | SEND1 | Raise return fraction on beat 1 | up increases wet mix 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| oS2 | S2 | Effect feed 2 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| iR2 | R2 | Effect return 2 | ±5 V | S2 pre-limit through 1.5 kΩ | 1 MΩ shunt, source ≤100 Ω | — |
| sSEND2 | SEND2 | Raise return fraction on beat 2 | up increases wet mix 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| oS3 | S3 | Effect feed 3 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| iR3 | R3 | Effect return 3 | ±5 V | S3 pre-limit through 1.5 kΩ | 1 MΩ shunt, source ≤100 Ω | — |
| sSEND3 | SEND3 | Raise return fraction on beat 3 | up increases wet mix 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| oS4 | S4 | Effect feed 4 | ±5 V | zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| iR4 | R4 | Effect return 4 | ±5 V | S4 pre-limit through 1.5 kΩ | 1 MΩ shunt, source ≤100 Ω | — |
| sSEND4 | SEND4 | Raise return fraction on beat 4 | up increases wet mix 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| oOUT | OUT | Monitor BLEND | ±5 V | brief break toward zero on address change | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Timing and conversion

A CD4017BM96 runs on the local 5 V rail. Clock inhibit stays low. Reset is NAND(RUN, /WRAP), with RUN true only after READY rises and RST falls. READY uses 100 kΩ × 1 µF and a discharge diode. Hold an external reset for a slow or interrupted ramp. The first playable position is **already one** during reset. Count Q0 through Q(n−1). Qn charges the 10 kΩ / 1 nF wrap detector, which resets the counter to zero and stretches reset while the capacitor discharges. During wrap Q0 may turn on before reset finishes. The counter remains on one.

Clock qualification and each lane use 10 kΩ × 1 nF. A raw Q must agree with its delayed copy before L rises. Q falling immediately disables L. At the HC132 4.5 V test thresholds 1.55–3.15 V, ideal rise delay is −10 µs ln(1−VT/4.5) = 4.22–12.04 µs. Allow 3–15 µs per stage as a test target. Check CD4017 drive, actual 5 V thresholds, propagation and the **minimum** wrap pulse against 260 ns reset and 400 ns recovery at 5 V. A short wrap can leave the instrument in an unused state. Require a complete wrap within 100 µs, no overlapping enables and a low clock before the next accepted rise. A reset edge within the comparator uncertainty window can truncate an event. Reject false triggers.

One high L drives a lamp through 2.2 kΩ. At 5.25 V and assumed 1.6 V red drop this draws ≤1.68 mA with −1% resistance. Confirm logic high ≥2 V at the TMUX and low ≤0.8 V with switch loading. Test actual brightness, sweep and the physical orientation of both switch throws where fitted.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Empty loop at half wet | 4 × (1 + 100000/(100000+210) × 1M/1001500)/2 × 100/101.5 | 3.93381 V | tip isolated, before small wiper bleed |
| Positive rail screen | 3 × 6 + 0 × 8 + 2 × 0.025 + 8 + 16 + 0 + 0 + 1 | 43.05 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 3 × 6 + 0 × 8 + 2 × 0.025 + 8 | 26.05 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 52.95 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Hot positive margin with one short | 96 − 43.050 − 12/1.485 | 44.869 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 26.050 − 12/1.485 | 61.869 mA | 50 °C provisional PTC limit, one saturated output |

The allocations use 6 mA per quad including parked channels, 8 mA per VCA package, 25 µA per switch package per rail, 8 mA for signal, ladder and cable drive, 16 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. The 16 mA logic envelope includes 6 mA regulator overhead, 2 mA lamp, 4 mA comparator pulls, 1 mA divider and 3 mA CMOS margin. Check the dynamic fanout on every edge.

At 12 V input the regulator power bound is 192 mW, about 22.1 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 51.131 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · Return insertion can create a missing transient or disturb its send.

Apply 4 V and alternate dry and full wet across four direct loops. Remove R3 at half mix and record HIT and the send bank.

**Proposed pass condition** · Require settled OUT within 0.12 V of 4 V with or without R3. After 0.2 ms all idle sends below 20 mV and exactly one HIT per accepted advance.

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
| sense | route | IN and R1…4 | buffered analog | local |
| route | out | S1…4 and OUT | analog or event | local |
| time | hand | L1 | qualified one-hot | link4 |
| time | hand | L2 | qualified one-hot | link4 |
| time | hand | L3 | qualified one-hot | link5 |
| time | hand | L4 | qualified one-hot | link5 |
| hand | route | L1…L4 | switch enables | local |
| sense | hand | dry and returns | five buffered track sources | local |
| hand | route | mix1…4 | interpolated voltages | local |
| out | sense | send normals 1…4 | before tip limits | local |
| time | out | HIT | positive pulse | link6 |
| rack | sense | GND | local return | link1 |
| rack | sense | GND | local return | link3 |
| rack | sense | GND | local return | link4 |
| rack | sense | GND | local return | link5 |
| rack | sense | GND | local return | link6 |

## Package allocation

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 sense/iIN sense follower, local feedback · 7/6/5 out/oHIT plus audio, unity feedback before limit · 8/9/10 out/oS1 plus audio, unity feedback before limit · 14/13/12 sense/iR1 sense follower, local feedback | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oS2 plus audio, unity feedback before limit · 7/6/5 sense/iR2 sense follower, local feedback · 8/9/10 out/oS3 plus audio, unity feedback before limit · 14/13/12 sense/iR3 sense follower, local feedback | — | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.amp.3 | 1/2/3 out/oS4 plus audio, unity feedback before limit · 7/6/5 sense/iR4 sense follower, local feedback · 8/9/10 out/oOUT plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.3.VCC, pool.Front.amp.3.VEE |
| wheel | 3 lane 1 · 2 lane 2 · 4 lane 3 · 7 lane 4 · 10 wrap reset request | 1 isolated · 5 isolated · 6 isolated · 9 isolated · 11 isolated | wheelBy0 |
| attack | 13/1/2/3/14/15 A ground, B TICK, clear ARMED, Q HIT | 5/9/10/11/6/7 A B clear grounded, timing and outputs isolated | attackBy0 |
| timenand1 | 1/2/3 INV RST to /RST · 4/5/6 READY and /RST to INIT high during reset · 9/10/8 INV INIT to RUN · 12/13/11 INV WRAP to /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN and /WRAP to counter reset · 4/5/6 INV DELAY to /TICK · 9/10/8 INV /TICK to RAWTICK · 12/13/11 INV CLK to /CLK | — | timenand2By0 |
| timenand3 | 1/2/3 /CLK and /TICK to NOTLOW · 4/5/6 INV NOTLOW to LOW · 9/10/8 LOW and RUN to /SET · 12/13/11 /SET and /ARMED to ARMED | — | timenand3By0 |
| timenand4 | 1/2/3 RUN and ARMED to /ARMED · 4/5/6 ARMED and RAWTICK to /STEP · 9/10/8 INV /STEP to TICK · 12/13/11 Q0 and late 1 to /L1 | — | timenand4By0 |
| timenand5 | 1/2/3 INV /L1 to L1 · 4/5/6 Q1 and late 2 to /L2 · 9/10/8 INV /L2 to L2 · 12/13/11 Q2 and late 3 to /L3 | — | timenand5By0 |
| timenand6 | 1/2/3 INV /L3 to L3 · 4/5/6 Q3 and late 4 to /L4 · 9/10/8 INV /L4 to L4 | 12/13/11 both inputs ground, output isolated | timenand6By0 |
| routemux1 | 3/1/2 IN / L1 / send 1 · 14/16/15 protected SEND1 wiper / L1 / BLEND · 11/9/10 IN / L2 / send 2 · 6/8/7 protected SEND2 wiper / L2 / BLEND | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 IN / L3 / send 3 · 14/16/15 protected SEND3 wiper / L3 / BLEND · 11/9/10 IN / L4 / send 4 · 6/8/7 protected SEND4 wiper / L4 / BLEND | — | routemux2By0, routemux2By1 |

## P109-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 7 | iCLK.panel, iRST.panel, iIN.panel, iR1.panel, iR2.panel, iR3.panel, iR4.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 5 | iIN.load, iR1.load, iR2.load, iR3.load, iR4.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 5 | iIN.series, iR1.series, iR2.series, iR3.series, iR4.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 5 | iIN.clamp, iR1.clamp, iR2.clamp, iR3.clamp, iR4.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 6 | oHIT.panel, oS1.panel, oS2.panel, oS3.panel, oS4.panel, oOUT.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 6 | oHIT.limit, oS1.limit, oS2.limit, oS3.limit, oS4.limit, oOUT.limit | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket | assembly, manufacturer evidence |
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
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | attackBy0 | assembly |
| Rear | attack · time | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | attack | assembly |
| Rear | pulse width | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | hitR | assembly |
| Rear | pulse width | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | hitC | assembly |
| Front | idle send | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | silent1 | assembly |
| Front | insertion protection | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | norm1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sSEND1 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sSEND1LED | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | mixProtect1 | assembly |
| Front | idle send | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | silent2 | assembly |
| Front | insertion protection | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | norm2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sSEND2 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sSEND2LED | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | mixProtect2 | assembly |
| Front | idle send | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | silent3 | assembly |
| Front | insertion protection | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | norm3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sSEND3 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sSEND3LED | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | mixProtect3 | assembly |
| Front | idle send | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | silent4 | assembly |
| Front | insertion protection | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | norm4 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sSEND4 | assembly, lamp |
| Front | red step current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sSEND4LED | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | mixProtect4 | assembly |
| Front | break default | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | mixIdle | assembly |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |

Proposed fitted total 141

- Separate finish · 7 × black jack nut and silver washer
- Separate finish · 6 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
