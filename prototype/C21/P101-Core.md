# P101-Core · Relay

Send a snare to WAIT3 and HIT to the bass envelope. Leave the other cues empty.

**Proposal for one instrument · physical hold · hardware tests NOT RUN.** [Expanded CSV](P101-Core.csv) · [Shared electrical limits and evidence](evidence.md)

## What the player controls

Interrupt the five live pitches with a cue or a manual override. Change from the base instrument — Core. Each stable ID retains the printed text after its role prefix. Switch states run up then down. The same components serve both face arrangements.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Start or reserve after an empty tail, ignore on a patched lane | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iRST | RST | High cancels pending actions and holds reset | 0–5 V sampled level | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| sV1 | V1 | Raise to increase note voltage on 1 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level. Final owner blinks at 4 Hz after queue overload |
| sV2 | V2 | Raise to increase note voltage on 2 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level. Final owner blinks at 4 Hz after queue overload |
| sV3 | V3 | Raise to increase note voltage on 3 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level. Final owner blinks at 4 Hz after queue overload |
| sV4 | V4 | Raise to increase note voltage on 4 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level. Final owner blinks at 4 Hz after queue overload |
| sV5 | V5 | Raise to increase note voltage on 5 | 0 to full | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level. Final owner blinks at 4 Hz after queue overload |
| iWAIT1 | WAIT1 | Reserve once after low then rise on this playing wait | 0–5 V rising logic | pilot via 1 MΩ to 5V, empty selects CLK | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iWAIT2 | WAIT2 | Reserve once after low then rise on this playing wait | 0–5 V rising logic | pilot via 1 MΩ to 5V, empty selects CLK | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iWAIT3 | WAIT3 | Reserve once after low then rise on this playing wait | 0–5 V rising logic | pilot via 1 MΩ to 5V, empty selects CLK | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iWAIT4 | WAIT4 | Reserve once after low then rise on this playing wait | 0–5 V rising logic | pilot via 1 MΩ to 5V, empty selects CLK | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iWAIT5 | WAIT5 | Reserve once after low then rise on this playing wait | 0–5 V rising logic | pilot via 1 MΩ to 5V, empty selects CLK | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iNEXT | NEXT | Reserve one advance regardless of cue | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| oHIT | HIT | One 2 ms pulse per played arrival, starting 1 ms after selection begins | 0 or nominal +5 V | Low outside event | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oCV | CV | Selected live weight | 0–5 V | Remain on active note | ≥100 kΩ, ≤500 pF including cable, one destination | — |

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
  sense -->|"protected rails and return"| route
  sense -->|"protected rails and return"| hand
  time -->|"3V2"| sense
  hand -->|"+REF, V wipers"| route
  route -->|"CV, HIT"| out
  sense -->|"CLK, NEXT, P1, P2, P3, P4, P5, RST, WAIT1, WAIT2, WAIT3, WAIT4, WAIT5"| time
  time -->|"L1, L2, L3, L4, L5"| hand
  time -->|"HIT, SEL1, SEL2, SEL3, SEL4, SEL5"| route
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | One decision per qualified 20 µs word. Queue whole arrivals in order, with up to three pending. Space playback starts by at least 3.2 ms. | Atomic digital snapshot and scheduled analog switching |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Interrupt the five live pitches with a cue or a manual override. | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Play each reserved lane in order. SEL drives CV and each played arrival generates one HIT. | One live wiper switch per stage and separate pilot comparators |
| out | Front | Isolate cables | CV, HIT | HIT local unity, CV split feedback, 1.5 kΩ per jack |

Play each reserved lane in order. SEL drives CV and each played arrival generates one HIT. TN carries a pilot. The controller provides the empty-jack clock action. Qualify each input on two equal samples and accept on the confirming read. A reservation fixes the lane only. The lamp, live CV and gate outputs follow the playing owner until the next playback start. For NEXT at 0 and CLK at 0.02 ms on empty 1, play 1 at 0 and 2 at 3.2 ms. Scope two HIT highs at 1–3 and 4.2–6.2 ms, each over its own CV. A fresh WAIT or NEXT at 5 ms after an isolated arrival starts the next lane at 5 ms with HIT at 6–8 ms. Reject merged, missing or extra edges. Require ≥1 ms low at the receiver after allowing 0.2 ms for release and timing scatter. The burst tradeoff is up to 9.6 ms of playback delay, then 1 ms to HIT. See the queue proof and overload test in the operating evidence. A 1 MΩ pull leaves the 12 kΩ worst midpoint low by 16 mV at most in the 210 Ω switch scenario at 5 V. Use as a modulation pitch proposal pending tracking tests.

| State or action | Consequence |
| --- | --- |
| Ready | No owner. First CLK or NEXT starts 1. Require low before a rise on each input after reset. |
| Reservation | The tail is the last reserved lane, or the playing lane if nothing is pending. NEXT reserves its successor modulo five. CLK also reserves after an empty tail. Never replay a losing request. |
| Occupied lane | WAIT can reserve a departure only for the playing owner with no pending departure. Require two low samples after playback starts and then a confirmed rise on that WAIT. Ignore earlier, held and off-lane cues. |
| Playback | Start at the later of acceptance and previous start + 3.2 ms. At start change owner and lamp, blank SEL for 10 µs then connect its live wiper. Raise HIT from +1 to +3 ms relative to this start. No new clock is needed to drain reservations. |
| Repatch | During disputed contact qualification inhibit affected WAIT and CLK decisions. Retain accepted lanes. NEXT remains live. On stable change sample occupancy anew and re-arm WAIT from low. |
| Full queue | When three starts still lie ahead, reject the next winning request before reservation. Latch overload, ignore further requests and drain in order. After the last HIT falls hold that live lane, HIT low, and blink only its lamp at 4 Hz, 50% duty, until RST. |

| Event or condition | Response |
| --- | --- |
| Timing | One decision per qualified 20 µs word. Queue whole arrivals in order, with up to three pending. Space playback starts by at least 3.2 ms. CLK 0–100 Hz. CLK, NEXT and WAIT need ≥1 ms high and ≥1 ms low. Guarantee up to four winning words in any rolling 12.8 ms interval [t, t+12.8 ms). Accept closer bursts while a pending slot is free. |
| Startup | Blank commands and lamps for ≥500 ms and until rails and inputs settle. Arm only after low CLK and released RST. No startup pulse. |
| Reset | RST high overrides even a due start. Cancel pending starts, truncate HIT and clear all selectors, lamps, counters, arm flags and overload. Rearm after RST and CLK both stay low for 1 ms. Start again at 1. |
| Simultaneous | Reset wins, then service any due playback before arbitration. Priority is NEXT, fresh WAIT, clock. Collapse same-sample events. |
| Clipping | Constrain sources to the front table. Excess can saturate the buffers. Ignore out-of-range results and remove overload before reset. |
| Inactive | Ignore WAIT on any lane except a playing wait with no departure reserved. CV returns toward ground with no selector. |
| Failure | A full musical queue latches overload on the first rejected winner. Finish accepted notes and blink the final lamp. On a timing, internal storage or power fault invalidate outputs immediately, cancel commands and mute externally. |
| Recovery | For musical overload reduce the request rate and reset with RST. No automatic replay. For a hardware or timing fault remove the cause, check rails and restart with RUN. Without CLK, NEXT and fresh active cues still work. |
| Impedance | Keep analog selectors, contact pilots and feedback on Front. Only conditioned logic, filtered ADC signals and supplies cross with returns. |
| Depth with cable | Two boards with 12 mm posts. Allow 43.3 mm to mated plug and about 53 mm with ribbon bend, pending cable and header checks. |

## Timing and electrical budget

RP2354B at 48 MHz from 12 MHz crystal. Reserve 16 KiB SRAM and 256 KiB flash. Use 20 µs gate samples, no audio processing. GP0 CLK, GP1 RST, GP2 L1, GP3 L2, GP4 L3, GP5 L4, GP6 L5, GP7 SEL1, GP8 SEL2, GP9 SEL3, GP10 SEL4, GP11 SEL5, GP12 WAIT1, GP13 P1, GP14 WAIT2, GP15 P2, GP16 WAIT3, GP17 P3, GP18 WAIT4, GP19 P4, GP20 WAIT5, GP21 P5, GP22 NEXT, GP23 HIT. ADC and DAC unused. Use regulated 3V2, internal core converter, SWD service and RUN reset. See the linked operating limits. Reserve three 16-byte lane and timestamp entries (48 bytes within the existing 64-event pool). Use bounded comparison and one insertion per word. Cancel all queued starts and pulse timers on reset.

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Lowest midpoint in switch model | 2.5 × 1M/(1M+3000+210) | 2.492 V | 12 kΩ full track, 210 Ω switch |
| Positive rail | 1 × 6 + 2 × 0.05 + 0 × 6 + 2 + 19.6 + 23 + 7 + 6 | 63.7 mA | allocation, no faults |
| Negative magnitude | 1 × 6 + 2 × 0.05 + 0 × 6 + 2 | 8.1 mA | allocation, no faults |
| Hot single short margin | 96 − 63.700 − 12/1.485 | 24.219 mA | positive rail, 80% of provisional 50 °C hold |
| Output fault | 24² / 1485 | 0.38788 W | opposed ±12 V, minimum resistance |
| HIT loaded tip | 5 × 100000/100210 × 100/101.5 | 4.91579 V | 210 Ω selector, 100 kΩ discharge, local unity before 1.5 kΩ into 100 kΩ |
| CV split driver | 5 × (1 + 1.5/100) | 5.075 V | driver for nominal tip at 100 kΩ, compare 11.3 V rails |
| Distinct HIT spacing | 2 + 1 + 0.2 | 3.2 ms | playback interval includes pulse, receiver low and guard |
| Maximum playback delay | 3 × 3.2 | 9.6 ms | three pending starts after servicing any due arrival |
| Sustained playback | 1000 / 3.2 | 312.5 Hz | upper service rate, burst envelope also applies |
| Guaranteed four-request span | 4 × 3.2 | 12.8 ms | at most four winning words per rolling half-open interval |
| Occupied pilot leakage limit | (4.75−1.8)/1.01 | 2.921 µA | 1 MΩ pull, worst high threshold allowance |

Allocated per rail in mA — 6 per quad, 0.05 per switch package, 6 per product, 2 for cable, ladder and signal drive. On positive only add 19.6 for the 5 V path including regulator, 23 for the converter input, one per comparator package and 6 for the reference including tracks. Include parked channels. Maximum estimated 5 V regulator heating below 235.20000000000002 mW at 12 V input under this allocation. Check hot PTC margin and rail heating against [common assumptions](evidence.md) before accepting any option. The remaining negative margin after one saturated short is 79.82 mA.

## Try to disprove it

**Risk** — A high cue already in flight releases the bass on arrival.

Enter 3 with WAIT3 high and V3 halfway. Count four master rises, then drop and raise WAIT3.

**Proposed acceptance** — Stay near 2.5 V within 40 mV through all four. Only the new rise advances to 4 with one HIT. These are rejection targets, with no measured performance implied.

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
| hand | route | +REF | 5 V reference for events or gain | local |
| route | out | CV, HIT | buffered audio, voltage or event | local |
| sense | time | CLK | GPIO0 conditioned logic | link3 |
| sense | time | RST | GPIO1 conditioned logic | link4 |
| time | hand | L1 | GPIO2 step LED drive | link4 |
| time | hand | L2 | GPIO3 step LED drive | link5 |
| time | hand | L3 | GPIO4 step LED drive | link5 |
| time | hand | L4 | GPIO5 step LED drive | link6 |
| time | hand | L5 | GPIO6 step LED drive | link6 |
| hand | route | V wipers | unipolar level | local |
| time | route | SEL1 | GPIO7 3V2 switch command | link7 |
| time | route | SEL2 | GPIO8 3V2 switch command | link7 |
| time | route | SEL3 | GPIO9 3V2 switch command | link8 |
| time | route | SEL4 | GPIO10 3V2 switch command | link8 |
| time | route | SEL5 | GPIO11 3V2 switch command | link9 |
| sense | time | WAIT1 | GPIO12 conditioned logic | link9 |
| sense | time | P1 | GPIO13 open collector high means inserted | link10 |
| sense | time | WAIT2 | GPIO14 conditioned logic | link10 |
| sense | time | P2 | GPIO15 open collector high means inserted | link11 |
| sense | time | WAIT3 | GPIO16 conditioned logic | link11 |
| sense | time | P3 | GPIO17 open collector high means inserted | link12 |
| sense | time | WAIT4 | GPIO18 conditioned logic | link12 |
| sense | time | P4 | GPIO19 open collector high means inserted | link13 |
| sense | time | WAIT5 | GPIO20 conditioned logic | link13 |
| sense | time | P5 | GPIO21 open collector high means inserted | link14 |
| sense | time | NEXT | GPIO22 conditioned logic | link14 |
| time | route | HIT | GPIO23 3V2 switch command | link15 |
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
| rack | sense | GND | local return | link15 |

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| brain.buck | 1 buck | — | brain.buck.VIN, brain.buck.bulk |
| brain.ldo | 1 ldo | — | brain.ldo.input, brain.ldo.output |
| brain.processor | 1 processor | — | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69, brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 |
| ref.ic | 1 reference | — | ref.ic.VCC |
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 out/oHIT plus audio, unity feedback before limit · 8/9/10 out/oCV plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.cmp.2 | 1/2/3 sense/iWAIT1 plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iWAIT2 plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.2.VCC |
| pool.Front.cmp.3 | 1/2/3 sense/iWAIT3 plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iWAIT4 plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.3.VCC |
| pool.Front.cmp.4 | 1/2/3 sense/iWAIT5 plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iNEXT plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.4.VCC |
| detect1 | 1/2/3 P1 / CREF / WAIT1 TN · 7/6/5 P2 / CREF / WAIT2 TN | — | detect1By0 |
| detect3 | 1/2/3 P3 / CREF / WAIT3 TN · 7/6/5 P4 / CREF / WAIT4 TN | — | detect3By0 |
| detect5 | 1/2/3 P5 / CREF / WAIT5 TN | 7/6/5 collector isolated, minus CREF, plus ground | detect5By0 |
| routemux1 | 3/1/2 V1 wiper / SEL1 / weight · 14/16/15 V2 wiper / SEL2 / weight · 11/9/10 V3 wiper / SEL3 / weight · 6/8/7 V4 wiper / SEL4 / weight | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 V5 wiper / SEL5 / weight · 14/16/15 +REF / HIT / HIT driver input | 11/9/10 ground S, D and SEL · 6/8/7 ground S, D and SEL | routemux2By0, routemux2By1 |

Channel rows use physical pins where multiple sections share a package. Each fixed device has one service slot. Read the instance terminals, manufacturer and supplier evidence in the expanded CSV. Keep unresolved fields on hold.

## P101-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 8 | iCLK.panel, iRST.panel, iWAIT1.panel, iWAIT2.panel, iWAIT3.panel, iWAIT4.panel, iWAIT5.panel, iNEXT.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 8 | iCLK.load, iRST.load, iWAIT1.load, iWAIT2.load, iWAIT3.load, iWAIT4.load, iWAIT5.load, iNEXT.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 8 | iCLK.series, iRST.series, iWAIT1.series, iWAIT2.series, iWAIT3.series, iWAIT4.series, iWAIT5.series, iNEXT.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 8 | iCLK.clamp, iRST.clamp, iWAIT1.clamp, iWAIT2.clamp, iWAIT3.clamp, iWAIT4.clamp, iWAIT5.clamp, iNEXT.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 8 | iCLK.hyst, iRST.hyst, iWAIT1.hyst, iWAIT2.hyst, iWAIT3.hyst, iWAIT4.hyst, iWAIT5.hyst, iNEXT.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 8 | iCLK.pull, iRST.pull, iWAIT1.pull, iWAIT2.pull, iWAIT3.pull, iWAIT4.pull, iWAIT5.pull, iNEXT.pull | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oHIT.panel, oCV.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oHIT.limit, oCV.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oCV.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oCV.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 15 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug, link15.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 15 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket, link15.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.Front.amp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 6 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.cmp.1.VCC, pool.Front.cmp.2.VCC, pool.Front.cmp.3.VCC, pool.Front.cmp.4.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 4 | pool.Front.cmp.1, pool.Front.cmp.2, pool.Front.cmp.3, pool.Front.cmp.4 | assembly |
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
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV1LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV2LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV3LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV4LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV5 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV5LED | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL1Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL2Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL3Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL4Low | assembly |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SEL5Low | assembly |
| Front | open bank discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | weightZero | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT1Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT1Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iWAIT1Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iWAIT1Clamp | assembly, suffix |
| Front | normal contact bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | WAIT1Pilot | assembly |
| Front | presence pull | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WAIT1Pull | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT2Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT2Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iWAIT2Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iWAIT2Clamp | assembly, suffix |
| Front | normal contact bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | WAIT2Pilot | assembly |
| Front | presence pull | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WAIT2Pull | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT3Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT3Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iWAIT3Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iWAIT3Clamp | assembly, suffix |
| Front | normal contact bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | WAIT3Pilot | assembly |
| Front | presence pull | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WAIT3Pull | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT4Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT4Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iWAIT4Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iWAIT4Clamp | assembly, suffix |
| Front | normal contact bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | WAIT4Pilot | assembly |
| Front | presence pull | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WAIT4Pull | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT5Top | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iWAIT5Low | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iWAIT5Foot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iWAIT5Clamp | assembly, suffix |
| Front | normal contact bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | WAIT5Pilot | assembly |
| Front | presence pull | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WAIT5Pull | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | detect1By0 | assembly |
| Front | detect1 · sense | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | detect1 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | detect3By0 | assembly |
| Front | detect3 · sense | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | detect3 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | detect5By0 | assembly |
| Front | detect5 · sense | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | detect5 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iNEXTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iNEXTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iNEXTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iNEXTClamp | assembly, suffix |
| Front | reset inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | HITLow | assembly |
| Front | idle event low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | HITZero | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |

Proposed fitted total 248

- Separate finish · 8 × black jack nut and silver washer
- Separate finish · 2 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
