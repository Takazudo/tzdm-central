# P104-Core · Guest List

Mute all invitations. Use SKIP as a clock for a second pattern, then admit only lane four.

**Proposal for one instrument · physical hold · hardware tests NOT RUN.** [Expanded CSV](P104-Core.csv) · [Shared electrical limits and evidence](evidence.md)

## What the player controls

Make permissions live until the beat and freeze the winning voltage. Change from the base instrument — Core. Each stable ID retains the printed text after its role prefix. Switch states run up then down. The same components serve both face arrangements.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Advance on a qualified rise | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iRST | RST | High cancels pending actions and holds reset | 0–5 V sampled level | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| sV1 | V1 | Raise to increase captured pitch on 1 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| sV2 | V2 | Raise to increase captured pitch on 2 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| sV3 | V3 | Raise to increase captured pitch on 3 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| sV4 | V4 | Raise to increase captured pitch on 4 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| tYES1 | YES1 | Permission without ASK1 | maintained ON–ON | NO suggested, physical position retained | contact at signal level | YES / NO |
| iASK1 | ASK1 | Admit lane 1 | 0–5 V sampled level | YES1 via 1 kΩ, YES high or NO low | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| tYES2 | YES2 | Permission without ASK2 | maintained ON–ON | NO suggested, physical position retained | contact at signal level | YES / NO |
| iASK2 | ASK2 | Admit lane 2 | 0–5 V sampled level | YES2 via 1 kΩ, YES high or NO low | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| tYES3 | YES3 | Permission without ASK3 | maintained ON–ON | NO suggested, physical position retained | contact at signal level | YES / NO |
| iASK3 | ASK3 | Admit lane 3 | 0–5 V sampled level | YES3 via 1 kΩ, YES high or NO low | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| tYES4 | YES4 | Permission without ASK4 | maintained ON–ON | NO suggested, physical position retained | contact at signal level | YES / NO |
| iASK4 | ASK4 | Admit lane 4 | 0–5 V sampled level | YES4 via 1 kΩ, YES high or NO low | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| oCV | CV | pitch node from last winning fader | 0–5 V | Hold through SKIP | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oHIT | HIT | 2 ms per successful scan | 0 or nominal +5 V | Low outside event | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oSKIP | SKIP | 2 ms per empty scan | 0 or nominal +5 V | Low outside event | ≥100 kΩ, ≤500 pF including cable, one destination | — |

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
  sense -->|"3V2, protected rails and return"| route
  sense -->|"3V2, protected rails and return"| hand
  time -->|"3V2"| sense
  hand -->|"+REF"| route
  route -->|"CV, HIT, SKIP"| out
  sense -->|"ASK1, ASK2, ASK3, ASK4, CLK, RST"| time
  time -->|"L1, L2, L3, L4"| hand
  hand -->|"YES normal bus 1–4"| sense
  hand -->|"F1, F2, F3, F4"| time
  time -->|"ARM, HIT, SCL, SDA, SKIP"| route
  route -->|"DACheck, DBCheck, SDA, VALID, VREFIOCheck"| time
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | Snapshot CLK and all ASK together from the low GPIO bank. Use the frame immediately preceding the first high sample. | Atomic digital snapshot and scheduled analog switching |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Make permissions live until the beat and freeze the winning voltage. | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Store the winner and its voltage together. An empty scan rewrites neither. | Snapshot of four gate levels plus four sampled faders and a dual DAC |
| out | Front | Isolate cables | CV, HIT, SKIP | CV split feedback, HIT local unity, SKIP local unity, 1.5 kΩ per jack |

Store the winner and its voltage together. An empty scan rewrites neither. A live analog selector would let the old pitch drift during refusal. Sample all four 3V2 faders at 4 kframes/s, calibrate each endpoint and store code 0–65535 on a win. Require setup of 1 ms for gate levels and 8 ms for contact throws. A transition inside setup may choose either sampled level. Never rescan during selection.

| State or action | Consequence |
| --- | --- |
| Ready | Cursor before 1. No previous winner. CV zero until success. |
| Clock | Examine the next four lanes cyclically, including the previous winner last. Stop on the first high. Use the most recent complete fader frame. |
| Accept | Latch cursor and requested DAC data. After verified update change lamp. Issue HIT at 1.5 ms after clock for 2 ms. |
| Refuse | Keep cursor, last lamp and DAC voltages unchanged even if V moves. Issue SKIP at 1.5 ms for 2 ms. No HIT. |
| YES | Up ties its empty ASK to 5 V through 1 kΩ, down to ground. With a plug the switch is disconnected. |

| Event or condition | Response |
| --- | --- |
| Timing | Snapshot CLK and all ASK together from the low GPIO bank. Use the frame immediately preceding the first high sample. Accept 0–100 Hz with high and low each ≥1 ms. |
| Startup | Blank commands and lamps for ≥500 ms and until rails and inputs settle. Arm only after low CLK and released RST. No startup pulse. |
| Reset | RST high cancels timers and pulses, clears ownership and selectors, lamps dark. Rearm after 1 ms stable low on RST and CLK. First action follows the table. |
| Simultaneous | Reset wins, then use one input snapshot per clock. Apply previously stable modes before the step. |
| Clipping | Constrain sources to the front table. Excess can saturate the buffers. Ignore out-of-range results and remove overload before reset. |
| Inactive | Unselected faders cannot change outputs. DAC isolated on reset. |
| Failure | Overload, bad clock, queue overflow or supply loss invalidates outputs. On detected fault inhibit events and release all enables. External mute required during faults or power changes. |
| Recovery | Remove fault. Check rails and outputs, restart with RUN and repeat cold qualification. Missing musical clock alone freezes progression. |
| Impedance | Keep analog selectors, contact pilots and feedback on Front. Only conditioned logic, filtered ADC signals and supplies cross with returns. |
| Depth with cable | Two boards with 12 mm posts. Allow 43.3 mm to mated plug and about 53 mm with ribbon bend, pending cable and header checks. |

## Timing and electrical budget

RP2354B at 48 MHz from 12 MHz crystal. Reserve 16 KiB SRAM and 256 KiB flash. Use 20 µs gate samples, no audio processing. GP0 CLK, GP1 RST, GP2 L1, GP3 L2, GP4 L3, GP5 L4, GP6 ASK1, GP7 ASK2, GP8 ASK3, GP9 ASK4, GP10 HIT, GP11 SKIP, GP40 F1, GP44 F2, GP45 F3, GP46 F4. GP26 SDA, GP27 SCL, GP28 ARM, GP30 VALID. GP41–43 monitor reference, DA and DB at 4 kframes/s. ADC 12 nominal bits, 0 to filtered 3V2. DAC A/B 16 bits, 0–2.5 V. Use regulated 3V2, internal core converter, SWD service and RUN reset. See the linked operating limits.

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Failed eligibility checks | 8 × 4 | 32 tests | four checks maximum per rise |
| Positive rail | 2 × 6 + 1 × 0.05 + 0 × 6 + 2 + 19.6 + 30 + 4 + 2 | 69.65 mA | allocation, no faults |
| Negative magnitude | 2 × 6 + 1 × 0.05 + 0 × 6 + 2 | 14.05 mA | allocation, no faults |
| Hot single short margin | 96 − 69.650 − 12/1.485 | 18.269 mA | positive rail, 80% of provisional 50 °C hold |
| Output fault | 24² / 1485 | 0.38788 W | opposed ±12 V, minimum resistance |
| CV split driver | 5 × (1 + 1.5/100) | 5.075 V | driver for nominal tip at 100 kΩ, compare 11.3 V rails |
| HIT loaded tip | 5 × 100000/100210 × 100/101.5 | 4.91579 V | 210 Ω selector, 100 kΩ discharge, local unity before 1.5 kΩ into 100 kΩ |
| SKIP loaded tip | 5 × 100000/100210 × 100/101.5 | 4.91579 V | 210 Ω selector, 100 kΩ discharge, local unity before 1.5 kΩ into 100 kΩ |
| Converter frame slack | 250−3 × 36−45−15−10−28 | 44 µs | 1 MHz, two words, latch, status, guards, settling and seven ADC pairs |

Allocated per rail in mA — 6 per quad, 0.05 per switch package, 6 per product, 2 for cable, ladder and signal drive. On positive only add 19.6 for the 5 V path including regulator, 30 for the converter input, one per comparator package and 2 for the reference including tracks. Include parked channels. Maximum estimated 5 V regulator heating below 235.20000000000002 mW at 12 V input under this allocation. Check hot PTC margin and rail heating against [common assumptions](evidence.md) before accepting any option. The remaining negative margin after one saturated short is 73.87 mA.

## Try to disprove it

**Risk** — Changing an unplayed fader corrupts the retained voltage during refusal.

Win lane 1 at half. Ground every ASK, raise V1 to full, give eight clocks then raise ASK4 with V4 at 80%.

**Proposed acceptance** — Eight SKIPs, no HIT and CV 2.50 ±0.05 V throughout. Next edge yields 4.00 ±0.06 V and one HIT. These are rejection targets, with no measured performance implied.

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
| hand | route | +REF | 5 V reference for events or gain | local |
| route | out | CV, HIT, SKIP | buffered audio, voltage or event | local |
| sense | time | CLK | GPIO0 conditioned logic | link3 |
| sense | time | RST | GPIO1 conditioned logic | link4 |
| time | hand | L1 | GPIO2 step LED drive | link4 |
| time | hand | L2 | GPIO3 step LED drive | link5 |
| time | hand | L3 | GPIO4 step LED drive | link5 |
| time | hand | L4 | GPIO5 step LED drive | link6 |
| hand | sense | YES normal bus 1–4 | four isolated request levels | local |
| hand | time | F1 | GPIO40 filtered ADC | link6 |
| sense | time | ASK1 | GPIO6 conditioned logic | link7 |
| hand | time | F2 | GPIO44 filtered ADC | link7 |
| sense | time | ASK2 | GPIO7 conditioned logic | link8 |
| hand | time | F3 | GPIO45 filtered ADC | link8 |
| sense | time | ASK3 | GPIO8 conditioned logic | link9 |
| hand | time | F4 | GPIO46 filtered ADC | link9 |
| sense | time | ASK4 | GPIO9 conditioned logic | link10 |
| time | route | SDA | 3V2 open-drain I2C | link10 |
| time | route | SCL | 3V2 open-drain I2C | link11 |
| route | time | SDA | ACK and register readback on same contact | link10 |
| time | route | ARM | GPIO28 permission, low on reset | link11 |
| route | time | VALID | GPIO30 actual switch enable | link12 |
| route | time | VREFIOCheck | ADC monitor, 0–2.5 V | link12 |
| route | time | DACheck | ADC monitor, 0–2.5 V | link13 |
| route | time | DBCheck | ADC monitor, 0–2.5 V | link13 |
| sense | route | 3V2 | DAC supply | local |
| time | route | HIT | GPIO10 3V2 switch command | link14 |
| time | route | SKIP | GPIO11 3V2 switch command | link14 |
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
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 out/oCV plus CV, split feedback at tip and driver · 8/9/10 out/oHIT plus audio, unity feedback before limit · 14/13/12 out/oSKIP plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.cmp.2 | 1/2/3 sense/iASK1 plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iASK2 plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.2.VCC |
| pool.Front.cmp.3 | 1/2/3 sense/iASK3 plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iASK4 plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.3.VCC |
| window | 1/2/3 VALID / lo / VREFIO · 7/6/5 VALID / VREFIO / hi | — | windowBy0 |
| levels | 2 sampled pitch | 9 zero code, DBCheck monitor only | levelsBy0 |
| routeC20573271 | 1/2/3 pitchDouble noninverting from DA, minus pitchDivider | 7/6/5 plus ground, local unity feedback, OUT isolated · 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573271By0, routeC20573271By1 |
| routemux1 | 3/1/2 pitchDouble / VALID / pitch node · 14/16/15 +REF / HIT / HIT driver input · 11/9/10 +REF / SKIP / SKIP driver input | 6/8/7 ground S, D and SEL | routemux1By0, routemux1By1 |

Channel rows use physical pins where multiple sections share a package. Each fixed device has one service slot. Read the instance terminals, manufacturer and supplier evidence in the expanded CSV. Keep unresolved fields on hold.

## P104-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 6 | iCLK.panel, iRST.panel, iASK1.panel, iASK2.panel, iASK3.panel, iASK4.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 6 | iCLK.load, iRST.load, iASK1.load, iASK2.load, iASK3.load, iASK4.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 6 | iCLK.series, iRST.series, iASK1.series, iASK2.series, iASK3.series, iASK4.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 6 | iCLK.clamp, iRST.clamp, iASK1.clamp, iASK2.clamp, iASK3.clamp, iASK4.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 6 | iCLK.hyst, iRST.hyst, iASK1.hyst, iASK2.hyst, iASK3.hyst, iASK4.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 6 | iCLK.pull, iRST.pull, iASK1.pull, iASK2.pull, iASK3.pull, iASK4.pull | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oCV.panel, oHIT.panel, oSKIP.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oCV.limit, oHIT.limit, oSKIP.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oCV.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oCV.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 14 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 14 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.Front.amp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.cmp.1.VCC, pool.Front.cmp.2.VCC, pool.Front.cmp.3.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 3 | pool.Front.cmp.1, pool.Front.cmp.2, pool.Front.cmp.3 | assembly |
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
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV1LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV2LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV3LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV4LED | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | F1Iso | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | F1Sample | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tYES1 | assembly, manufacturer evidence, contacts |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | yes1 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK1Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK1Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iASK1Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iASK1Clamp | assembly, suffix |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | F2Iso | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | F2Sample | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tYES2 | assembly, manufacturer evidence, contacts |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | yes2 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK2Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK2Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iASK2Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iASK2Clamp | assembly, suffix |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | F3Iso | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | F3Sample | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tYES3 | assembly, manufacturer evidence, contacts |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | yes3 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK3Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK3Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iASK3Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iASK3Clamp | assembly, suffix |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | F4Iso | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | F4Sample | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tYES4 | assembly, manufacturer evidence, contacts |
| Front | normal isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | yes4 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK4Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iASK4Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iASK4Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iASK4Clamp | assembly, suffix |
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
| Front | DAC gain | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pitchFeed | assembly |
| Front | DAC gain | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pitchLeg | assembly |
| Front | isolation discharge | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | pitchIdle | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | HITLow | assembly |
| Front | idle event low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | HITZero | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SKIPLow | assembly |
| Front | idle event low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SKIPZero | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |

Proposed fitted total 242

- Separate finish · 6 × black jack nut and silver washer
- Separate finish · 3 × red jack nut and silver washer
- Separate finish · 4 × toggle nut, washer and 1.4 mm spacer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
