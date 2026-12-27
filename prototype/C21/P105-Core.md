# P105-Core · Keyholes

Send a drone to IN and a pluck to KEY2. Monitor OPEN while riding DEP2.

**Proposal for one instrument · physical hold · hardware tests NOT RUN.** [Expanded CSV](P105-Core.csv) · [Shared electrical limits and evidence](evidence.md)

## What the player controls

Set each duck depth independently of the shared input level. Change from the base instrument — Core. Each stable ID retains the printed text after its role prefix. Switch states run up then down. The same components serve both face arrangements.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Advance on a qualified rise | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iRST | RST | High cancels pending actions and holds reset | 0–5 V sampled level | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| sDEP1 | DEP1 | Raise to increase modulation depth on 1 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| sDEP2 | DEP2 | Raise to increase modulation depth on 2 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| sDEP3 | DEP3 | Raise to increase modulation depth on 3 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| sDEP4 | DEP4 | Raise to increase modulation depth on 4 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| sDEP5 | DEP5 | Raise to increase modulation depth on 5 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| sDEP6 | DEP6 | Raise to increase modulation depth on 6 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 6 owns the beat, independent of level |
| iIN | IN | Shared audio | ±4 V peak | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| iKEY1 | KEY1 | Depth envelope 1 | 0–5 V, capped through 6 V | +REF via 1 kΩ, full while selected | 1 MΩ shunt, source ≤100 Ω | — |
| iKEY2 | KEY2 | Depth envelope 2 | 0–5 V, capped through 6 V | +REF via 1 kΩ, full while selected | 1 MΩ shunt, source ≤100 Ω | — |
| iKEY3 | KEY3 | Depth envelope 3 | 0–5 V, capped through 6 V | +REF via 1 kΩ, full while selected | 1 MΩ shunt, source ≤100 Ω | — |
| iKEY4 | KEY4 | Depth envelope 4 | 0–5 V, capped through 6 V | +REF via 1 kΩ, full while selected | 1 MΩ shunt, source ≤100 Ω | — |
| iKEY5 | KEY5 | Depth envelope 5 | 0–5 V, capped through 6 V | +REF via 1 kΩ, full while selected | 1 MΩ shunt, source ≤100 Ω | — |
| iKEY6 | KEY6 | Depth envelope 6 | 0–5 V, capped through 6 V | +REF via 1 kΩ, full while selected | 1 MΩ shunt, source ≤100 Ω | — |
| oOUT | OUT | audible, audio times gain | ±4 V peak | Zero target in mute | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oOPEN | OPEN | open, five volts per unity gain | 0–5 V | Zero during mute | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Routing

```mermaid
flowchart LR
  rack["Rear · Reject reverse power"]
  time["Rear · Choose the active lane"]
  sense["Front · Condition patch inputs"]
  hand["Front · Show which lane owns the beat"]
  route["Front · Transfer the active signal"]
  out["Front · Isolate cables"]
  rack -->|"GND, VCC"| time
  rack -->|"5V, GND, VCC, VEE"| sense
  sense -->|"protected rails and return"| out
  sense -->|"3V2, IN and six KEY followers, protected rails and return"| route
  sense -->|"3V2, protected rails and return"| hand
  time -->|"3V2"| sense
  route -->|"OUT, OPEN"| out
  sense -->|"CLK, RST"| time
  time -->|"L1, L2, L3, L4, L5, L6"| hand
  hand -->|"DEP wipers"| route
  time -->|"ARM, SCL, SDA, SEL1, SEL2, SEL3, SEL4, SEL5, SEL6"| route
  hand -->|"+REF for empty keys"| sense
  route -->|"DACheck, DBCheck, DEP, ENV, SDA, VALID, VREFIOCheck"| time
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | First edge takes 1, advance to 6 then wrap. Refresh gain every 250 µs. Slow envelopes up to 50 Hz proposed. | Atomic digital snapshot and scheduled analog switching |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Set each duck depth independently of the shared input level. | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | d = clamp(DEP,0,1) × clamp(KEY/5,0,1). Gain g = 1−d. | Two selected controls, clipped numerical coefficient, monitored DAC and one analog product |
| out | Front | Isolate cables | OUT, OPEN | OUT local unity, OPEN split feedback, 1.5 kΩ per jack |

d = clamp(DEP,0,1) × clamp(KEY/5,0,1). Gain g = 1−d. A raw transconductance command can cross zero. Here a bounded coefficient precedes the analog multiplier. The divider maps 6 V to at most 3.03 V before leakage. Calibrate zero and five, flatten below 1% and above 99%, interpolate the rest. The 10 kΩ divider sees the buffered key. With 1 kΩ series and 1 nF the nominal ADC time constant is 6 µs. The gain filter adds about 102 µs. Allow four frames plus input, scheduling and settling, 3 ms total. A stuck analog path still needs external muting.

| State or action | Consequence |
| --- | --- |
| Step | Break SEL for 10 µs. One new SEL feeds the matching key and depth. Keep old coefficient until both samples are settled. |
| Empty | The +REF normal supplies a full-step envelope. Normalize its small series loss in the endpoint calibration. |
| Track | Sample after ≥75 µs. Clamp before multiplying. Limit gain changes to 0.25 per frame and convert g to round(65535 g). |
| Output | OPEN follows smoothed five times g. OUT uses that same node with the signed IN path. A static key holds continuously. |

| Event or condition | Response |
| --- | --- |
| Timing | First edge takes 1, advance to 6 then wrap. Refresh gain every 250 µs. Slow envelopes up to 50 Hz proposed. Accept 0–100 Hz with high and low each ≥1 ms. |
| Startup | Blank commands and lamps for ≥500 ms and until rails and inputs settle. Arm only after low CLK and released RST. No startup pulse. |
| Reset | RST high cancels timers and pulses, clears ownership and selectors, lamps dark. Rearm after 1 ms stable low on RST and CLK. First action follows the table. |
| Simultaneous | Reset wins, then use one input snapshot per clock. Apply previously stable modes before the step. |
| Clipping | Constrain sources to the front table. Excess can saturate the buffers. Ignore out-of-range results and remove overload before reset. |
| Inactive | Only the selected envelope controls gain. Reset isolates gain, OPEN and OUT decay toward zero. |
| Failure | Overload, bad clock, queue overflow or supply loss invalidates outputs. On detected fault inhibit events and release all enables. External mute required during faults or power changes. |
| Recovery | Remove fault. Check rails and outputs, restart with RUN and repeat cold qualification. Missing musical clock alone freezes progression. |
| Impedance | Keep analog selectors, contact pilots and feedback on Front. Only conditioned logic, filtered ADC signals and supplies cross with returns. |
| Depth with cable | Two boards with 12 mm posts. Allow 43.3 mm to mated plug and about 53 mm with ribbon bend, pending cable and header checks. |

## Timing and electrical budget

RP2354B at 48 MHz from 12 MHz crystal. Reserve 16 KiB SRAM and 256 KiB flash. Use 20 µs gate samples, no audio processing. GP0 CLK, GP1 RST, GP2 L1, GP3 L2, GP4 L3, GP5 L4, GP6 L5, GP7 L6, GP8 SEL1, GP9 SEL2, GP10 SEL3, GP11 SEL4, GP12 SEL5, GP13 SEL6, GP40 ENV, GP44 DEP. GP26 SDA, GP27 SCL, GP28 ARM, GP30 VALID. GP41–43 monitor reference, DA and DB at 4 kframes/s. ADC 12 nominal bits, 0 to filtered 3V2. DAC A/B 16 bits, 0–2.5 V. Use regulated 3V2, internal core converter, SWD service and RUN reset. See the linked operating limits.

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Overrange at half depth | 5 × (1−0.5 × min(6/5,1)) | 2.5 V | clip before depth |
| Positive rail | 4 × 6 + 4 × 0.05 + 1 × 6 + 4 + 13 + 30 + 2 + 2 | 81.2 mA | allocation, no faults |
| Negative magnitude | 4 × 6 + 4 × 0.05 + 1 × 6 + 4 | 34.2 mA | allocation, no faults |
| Hot single short margin | 96 − 81.200 − 12/1.485 | 6.719 mA | positive rail, 80% of provisional 50 °C hold |
| Output fault | 24² / 1485 | 0.38788 W | opposed ±12 V, minimum resistance |
| OUT loaded tip | 4 × 100/101.5 | 3.94089 V peak | local unity before 1.5 kΩ, 100 kΩ load |
| OPEN split driver | 5 × (1 + 1.5/100) | 5.075 V | driver for nominal tip at 100 kΩ, compare 11.3 V rails |
| Product error example | 2 × 10 × 0.02 | 0.4 V | rated full-scale error with doubled output at ±15 V only |
| Converter frame slack | 250−3 × 36−45−15−10−28 | 44 µs | 1 MHz, two words, latch, status, guards, settling and seven ADC pairs |

Allocated per rail in mA — 6 per quad, 0.05 per switch package, 6 per product, 4 for cable, ladder and signal drive. On positive only add 13 for the 5 V path including regulator, 30 for the converter input, one per comparator package and 2 for the reference including tracks. Include parked channels. Maximum estimated 5 V regulator heating below 156 mW at 12 V input under this allocation. Check hot PTC margin and rail heating against [common assumptions](evidence.md) before accepting any option. The remaining negative margin after one saturated short is 53.72 mA.

## Try to disprove it

**Risk** — A key beyond the endpoint can turn the gain back up.

With DEP2 full and a 3 V peak tone, sweep KEY2 from zero to 6 V in 0.25 V steps. Hold each 20 ms.

**Proposed acceptance** — OPEN falls to ≤0.08 V by 5 V, stays there to 6 V and OUT remains below 0.15 V peak. Half depth at 6 V must leave 2.5 ±0.08 V OPEN. These are rejection targets, with no measured performance implied.

## Interfaces and allocation

| From | To | Signal | Domain | Mate |
| --- | --- | --- | --- | --- |
| rack | time | VCC | buck input | local |
| rack | time | GND | return | local |
| rack | sense | VCC | supply or return | link1 |
| rack | sense | VEE | supply or return | link1 |
| rack | sense | GND | supply or return | link2 |
| rack | sense | 5V | supply or return | link2 |
| sense | out | protected rails and return | power distribution | local |
| sense | route | protected rails and return | power distribution | local |
| sense | hand | protected rails and return | power distribution | local |
| time | sense | 3V2 | logic clamp supply | link3 |
| sense | hand | 3V2 | track or logic supply | local |
| route | out | OUT, OPEN | buffered audio, voltage or event | local |
| sense | time | CLK | GPIO0 conditioned logic | link3 |
| sense | time | RST | GPIO1 conditioned logic | link4 |
| time | hand | L1 | GPIO2 step LED drive | link4 |
| time | hand | L2 | GPIO3 step LED drive | link5 |
| time | hand | L3 | GPIO4 step LED drive | link5 |
| time | hand | L4 | GPIO5 step LED drive | link6 |
| time | hand | L5 | GPIO6 step LED drive | link6 |
| time | hand | L6 | GPIO7 step LED drive | link7 |
| hand | route | DEP wipers | unipolar level | local |
| time | route | SEL1 | GPIO8 3V2 switch command | link7 |
| time | route | SEL2 | GPIO9 3V2 switch command | link8 |
| time | route | SEL3 | GPIO10 3V2 switch command | link8 |
| time | route | SEL4 | GPIO11 3V2 switch command | link9 |
| time | route | SEL5 | GPIO12 3V2 switch command | link9 |
| time | route | SEL6 | GPIO13 3V2 switch command | link10 |
| sense | route | IN and six KEY followers | audio and envelopes | local |
| hand | sense | +REF for empty keys | constant 5 V | local |
| route | time | ENV | GPIO40 filtered ADC | link10 |
| route | time | DEP | GPIO44 filtered ADC | link11 |
| time | route | SDA | 3V2 open-drain I2C | link11 |
| time | route | SCL | 3V2 open-drain I2C | link12 |
| route | time | SDA | ACK and register readback on same contact | link11 |
| time | route | ARM | GPIO28 permission, low on reset | link12 |
| route | time | VALID | GPIO30 actual switch enable | link13 |
| route | time | VREFIOCheck | ADC monitor, 0–2.5 V | link13 |
| route | time | DACheck | ADC monitor, 0–2.5 V | link14 |
| route | time | DBCheck | ADC monitor, 0–2.5 V | link14 |
| sense | route | 3V2 | DAC supply | local |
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
| rack | sense | GND | local return | link12 |
| rack | sense | GND | local return | link13 |
| rack | sense | GND | local return | link14 |

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| brain.buck | 1 buck | — | brain.buck.VIN, brain.buck.bulk |
| brain.ldo | 1 ldo | — | brain.ldo.input, brain.ldo.output |
| brain.processor | 1 processor | — | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69, brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 |
| ref.ic | 1 reference | — | ref.ic.VCC |
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 sense/iIN sense follower, local feedback · 8/9/10 sense/iKEY1 sense follower, local feedback · 14/13/12 sense/iKEY2 sense follower, local feedback | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 sense/iKEY3 sense follower, local feedback · 7/6/5 sense/iKEY4 sense follower, local feedback · 8/9/10 sense/iKEY5 sense follower, local feedback · 14/13/12 sense/iKEY6 sense follower, local feedback | — | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.amp.3 | 1/2/3 out/oOUT plus audio, unity feedback before limit · 7/6/5 out/oOPEN plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.3.VCC, pool.Front.amp.3.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| window | 1/2/3 VALID / lo / VREFIO · 7/6/5 VALID / VREFIO / hi | — | windowBy0 |
| levels | 2 gain | 9 zero code, DBCheck monitor only | levelsBy0 |
| audible | 7/8/1/2 X1 IN, X2 ground, Y1 open, Y2 ground | — | audibleBy0, audibleBy1 |
| routemux1 | 3/1/2 DEP1 wiper / SEL1 / weight · 14/16/15 DEP2 wiper / SEL2 / weight · 11/9/10 DEP3 wiper / SEL3 / weight · 6/8/7 DEP4 wiper / SEL4 / weight | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 DEP5 wiper / SEL5 / weight · 14/16/15 DEP6 wiper / SEL6 / weight · 11/9/10 KEY1 follower / SEL1 / key · 6/8/7 KEY2 follower / SEL2 / key | — | routemux2By0, routemux2By1 |
| routemux3 | 3/1/2 KEY3 follower / SEL3 / key · 14/16/15 KEY4 follower / SEL4 / key · 11/9/10 KEY5 follower / SEL5 / key · 6/8/7 KEY6 follower / SEL6 / key | — | routemux3By0, routemux3By1 |
| routemux4 | 3/1/2 gainDouble / VALID / gain node | 14/16/15 ground S, D and SEL · 11/9/10 ground S, D and SEL · 6/8/7 ground S, D and SEL | routemux4By0, routemux4By1 |
| routeC20573271 | 1/2/3 env follower of key · 7/6/5 gainDouble noninverting from DA, minus gainDivider · 8/9/10 open follower of level | 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573271By0, routeC20573271By1 |

Channel rows use physical pins where multiple sections share a package. Each fixed device has one service slot. Read the instance terminals, manufacturer and supplier evidence in the expanded CSV. Keep unresolved fields on hold.

## P105-Core · proposed population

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
| Rear | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 4 | logic.ic.output, brain.buck.bulk, brain.ldo.input, brain.ldo.output | assembly |
| Front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | threshold.top | assembly |
| Front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | threshold.foot | assembly |
| Front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | threshold.filter | assembly |
| Rear | bus isolation | 10u 1.95A | 20% | 1.5 A RMS, 1.95 A saturation | Changjiang Microelectronics Tech | FNR4030S100MT | SMD,4x4mm | C167879 | unresolved | 1 | brain.filter | assembly, manufacturer evidence |
| Rear | enable upper | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | brain.en1 | assembly |
| Rear | enable lower | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | brain.en2 | assembly |
| Rear | buck | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | brain.buck | assembly |
| Rear | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | brain.buck.VIN | assembly |
| Rear | bootstrap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | brain.bootcap | assembly |
| Rear | buck energy | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | brain.coil | assembly, manufacturer evidence |
| Rear | buck reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 3 | brain.out0, brain.out1, brain.out2 | assembly |
| Rear | buck upper | 48.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0748K7L | 0603 | C165749 | unresolved | 1 | brain.fb1 | assembly |
| Rear | buck lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | brain.fb2 | assembly |
| Rear | reverse feed isolation | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | brain.isolate | assembly |
| Rear | ldo | AP7365-ADJ | 2% reference | VIN 2 to 6 V, 600 mA ceiling before thermal limits | Diodes Incorporated | AP7365-WG-7 | SOT-25 | C264087 | unresolved | 1 | brain.ldo | assembly |
| Rear | LDO upper | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | brain.adj1 | assembly |
| Rear | LDO lower | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | brain.adj2 | assembly |
| Rear | ADC isolation | 10 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710RL | 0603 | C109318 | unresolved | 1 | brain.adc | assembly |
| Rear | ADC reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 2 | brain.adc0, brain.adc1 | assembly |
| Rear | processor | RP2354B | See limits, no nominal passive tolerance | IOVDD 3.63 V and DVDD 1.21 V absolute maxima, ADC 0 to ADC_AVDD | Raspberry Pi | RP2354B | QFN-80-EP(10x10) | C39843328 | unresolved | 1 | brain.processor | assembly, programming |
| Rear | local bypass | 100n 16V X7R | 10% | 16 V | YAGEO | CC0402KRX7R7BB104 | 0402 | C60474 | unresolved | 14 | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69 | assembly |
| Rear | local bypass | 4.7u 10V X5R | 20% | 10 V | Samsung Electro-Mechanics | CL05A475MP5NRNC | 0402 | C23733 | unresolved | 4 | brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 | assembly |
| Rear | core converter | 3.3u 2.4A | 20% | 2.1 A RMS, 2.4 A saturation | Abracon | AOTA-B201610S3R3-101-T | 0806 | C42411119 | unresolved | 1 | brain.core | assembly |
| Rear | VREG isolation | 33 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-0733RL | 0402 | C138002 | unresolved | 1 | brain.vreg | assembly |
| Rear | reference crystal | 12MHz 10pF | 30 ppm initial plus 30 ppm stability | 10 pF load, ESR ≤50 ohm, 200 uW max drive | Abracon | ABM8-272-T3 | SMD3225-4P | C20625731 | unresolved | 1 | brain.clock | assembly |
| Rear | crystal drive | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | brain.drive | assembly |
| Rear | crystal load | 15p 50V C0G | 5% | 50 V | YAGEO | CC0402JRNPO9BN150 | 0402 | C106997 | unresolved | 2 | brain.XIN, brain.XTAL | assembly |
| Rear | reset pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | brain.pull | assembly |
| Rear | button series | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 2 | brain.RUNR, brain.BOOTR | assembly |
| Rear | RUN service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | brain.RUN | assembly, manufacturer evidence |
| Rear | BOOT service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | brain.BOOT | assembly, manufacturer evidence |
| Rear | programming header | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | brain.swd | assembly, manufacturer evidence |
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 9 | iCLK.panel, iRST.panel, iIN.panel, iKEY1.panel, iKEY2.panel, iKEY3.panel, iKEY4.panel, iKEY5.panel, iKEY6.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 7 | iIN.load, iKEY1.load, iKEY2.load, iKEY3.load, iKEY4.load, iKEY5.load, iKEY6.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 7 | iIN.series, iKEY1.series, iKEY2.series, iKEY3.series, iKEY4.series, iKEY5.series, iKEY6.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 7 | iIN.clamp, iKEY1.clamp, iKEY2.clamp, iKEY3.clamp, iKEY4.clamp, iKEY5.clamp, iKEY6.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oOUT.panel, oOPEN.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oOUT.limit, oOPEN.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oOPEN.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oOPEN.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 14 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 14 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.Front.amp.1, pool.Front.amp.2, pool.Front.amp.3 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.amp.3.VCC, pool.Front.amp.3.VEE, pool.Front.cmp.1.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iCLKFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iCLKClamp | assembly, suffix |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iRSTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iRSTClamp | assembly, suffix |
| Front | regulator minimum load | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | preload | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown1 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown2 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown3 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown4 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown5 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown6 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sDEP1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sDEP1LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sDEP2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sDEP2LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sDEP3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sDEP3LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sDEP4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sDEP4LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sDEP5 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sDEP5LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sDEP6 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sDEP6LED | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL1Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL2Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL3Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL4Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL5Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL6Low | assembly |
| Front | open bank discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | weightZero | assembly |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | KEY1Feed | assembly |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | KEY2Feed | assembly |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | KEY3Feed | assembly |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | KEY4Feed | assembly |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | KEY5Feed | assembly |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | KEY6Feed | assembly |
| Front | idle key discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | keyZero | assembly |
| Front | key scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | halve | assembly |
| Front | key scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | foot | assembly |
| Front | ADC clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | guard | assembly, suffix |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | ENVIso | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ENVSample | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | DEPIso | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DEPSample | assembly |
| Front | bus pull-up | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | SDABias | assembly |
| Front | bus pull-up | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | SCLBias | assembly |
| Front | veto current limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | armLimit | assembly |
| Front | default isolate | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | armLow | assembly |
| Front | reference threshold | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | loHead | assembly |
| Front | reference threshold | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | loFoot | assembly |
| Front | reference threshold | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | hiHead | assembly |
| Front | reference threshold | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | hiFoot | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | windowBy0 | assembly |
| Front | window · route | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | window | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | VREFIOProbe | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | VREFIOSample | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | DAProbe | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DASample | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | DBProbe | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DBSample | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | levelsBy0 | assembly |
| Front | levels · route | dual 16 bit DAC | See limits at operating supply and temperature | 2.7–5.5 V | Texas Instruments | DAC80502DRXR | WSON-10 (DRX) | C1880990 | unresolved | 1 | levels | assembly, application |
| Front | DAC supply storage | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | dacBulk | assembly |
| Front | reference filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | dacRef | assembly |
| Front | DAC gain | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | gainFeed | assembly |
| Front | DAC gain | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | gainLeg | assembly |
| Front | isolation discharge | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gainIdle | assembly |
| Front | gain smoothing | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ramp | assembly |
| Front | gain filter | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | smooth | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | audibleBy0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | audibleBy1 | assembly |
| Front | audible · route | differential product / 10 V plus Z | 2% full scale under ±15 V, 25 °C table conditions | ±8 to ±18 V, 0–70 °C | Analog Devices | AD633JRZ-RL | SOIC-8 | C650392 | unresolved | 1 | audible | assembly, application |
| Front | product scaling | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | audibleFb | assembly |
| Front | product scaling | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | audibleBase | assembly |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |

Proposed fitted total 253

- Separate finish · 9 × black jack nut and silver washer
- Separate finish · 2 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
