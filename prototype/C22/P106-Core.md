# P106-Core · Rank

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P106-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Cross R6 below R1 while six different rhythmic CVs are running. Listen for G6 to lead only after LAP.

**Core population** · Re-sort at every boundary, including the first clock.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · scan and clock engine"]
  sense["Front · protected inputs"]
  hand["Front · Rank only at a lap boundary"]
  route["Front · Index selects a single follower"]
  out["Front · isolated drivers"]
  rack -->|"VCC"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, IN1…6"| route
  sense -->|"protected rails and return, 3V2"| hand
  sense -->|"CLK, RST"| time
  route -->|"BUS"| out
  time -->|"3V2"| sense
  hand -->|"SCAN"| time
  time -->|"ADDR0 … L6 (9 lines)"| hand
  time -->|"SEL1 … SEL6 (6 lines)"| route
  time -->|"G1 … LAP (7 lines)"| out
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | 10–1000 ms between accepted rises, high and low ≥1 ms | Scanned controls and event scheduler |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Rank only at a lap boundary | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Index selects a single follower | Six SPST paths to a pulled-down bus |
| out | Front | Isolate cables | BUS | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | 10–1000 ms between accepted rises, high and low ≥1 ms |
| Startup | On RUN reset keep switches disabled, events low and lamps dark. Require stable rails, a complete frame and CLK low before arming. |
| Reset | Cancel queued events and pulses, clear snapshots and wait for a fresh first clock. |
| Simultaneous | RST dominates. Take a stable gate before CLK and apply CLK before a timer deadline. |
| Clipping | No limiter in the musical path. Overrange may saturate stages or violate switch and clamp limits. Remove the source. |
| Inactive | All gates low after 2 ms, BUS follows the last selection. |
| Failure | Ignore outputs on one-rail loss, incomplete start, overload or stuck address. Disconnect power before cable repair. |
| Recovery | Remove faults, restore both rails, wait 500 ms and assert reset with clock low. Check the first complete lap before use. |
| Impedance | Keep high impedance wipers, storage, feedback and sense nodes on Front. Cross only supplies, conditioned logic and the bounded scanner path. |
| Depth with cable | Two boards. Allow about 43.3 mm through the rear plug and 53 mm including bend by 3U precedent. Cable and mating tolerances unverified. |

At slot one sort the last complete six-way frame. Walk the ascending list in groups anchored to each smallest remaining code. Treat offsets through 32 codes as tied, then order that group numerically by column. This avoids a non-transitive pairwise comparator. Quantize each wiper by retaining the last accepted reading until movement exceeds 12 codes. At the tie boundary, exact ties are deterministic but noise can still shift group membership. Compare fresh startup against prior near-ties. Store the permutation and heights together. The snapshot is immutable until the next lap.

GPIO12–17 enable the six isolated inputs and 18–23 drive G1–6. GPIO24 drives LAP. Disable the old bank for 10 µs, select the new column, light it and schedule its 2 ms G pulse 1 ms later for BUS settling. LAP coincides with the first G. A same-column repeat still retriggers. Suppress a manual reset transition until all accepted input levels are stable. BUS uses a 1 MΩ bleed and split feedback driver. With 100 pF stray the driven node settles in roughly 7 × 1.21 kΩ × 100 pF = 0.85 µs. The split feedback dominates. With 210 Ω switching and 1 kΩ isolation the 5 V DC loading error is 6.04 mV before the input load and offset. The 20 mV test target includes both. Reject mapping the sorted index directly to G instead of the original column.

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | High resets and wins over clock | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| sR1 | R1 | Raise to play source 1 later next lap | up increases rank 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| iIN1 | IN1 | Source CV tied to column 1 | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oG1 | G1 | 2 ms trigger for source 1 | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sR2 | R2 | Raise to play source 2 later next lap | up increases rank 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| iIN2 | IN2 | Source CV tied to column 2 | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oG2 | G2 | 2 ms trigger for source 2 | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sR3 | R3 | Raise to play source 3 later next lap | up increases rank 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| iIN3 | IN3 | Source CV tied to column 3 | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oG3 | G3 | 2 ms trigger for source 3 | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sR4 | R4 | Raise to play source 4 later next lap | up increases rank 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| iIN4 | IN4 | Source CV tied to column 4 | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oG4 | G4 | 2 ms trigger for source 4 | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sR5 | R5 | Raise to play source 5 later next lap | up increases rank 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| iIN5 | IN5 | Source CV tied to column 5 | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oG5 | G5 | 2 ms trigger for source 5 | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| sR6 | R6 | Raise to play source 6 later next lap | up increases rank 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 6 owns the beat, independent of level |
| iIN6 | IN6 | Source CV tied to column 6 | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oG6 | G6 | 2 ms trigger for source 6 | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oLAP | LAP | 2 ms at sorted slot one | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oBUS | BUS | Selected CV with no rank gain | ±5 V | 0 V before play | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Timing and conversion

Use the rack-only processor recipe. TPS562208 with 48.7/10 kΩ gives 0.765 × 5.87 = 4.49 V. Isolate by Schottky and regulate to 0.8 × (1 + 3.01/1) = 3.208 V. Keep the ADC supply filter and internal 1.1 V converter. A 12 MHz crystal with two 15 pF legs needs about 2.5 pF additional loading to reach 10 pF. Confirm drive, startup and dropout. RUN pulls high through 10 kΩ, service reset and BOOT use 1 kΩ to ground on press. Hold BOOT through reset for ROM recovery. Use SWCLK/GND/SWDIO at target voltage and require a verified readback before play. Leave unused GPIO with defined internal pulls, USB disconnected. Reserve 256 KiB of 2 MB stacked flash and 16 KiB of 520 kB SRAM including 64 timestamped 16-byte events. No firmware supplied.

Use GPIO0/1 for CLK/RST and 2 for the extra gate when present, 3–5 for address, 6–11 for lamps. ADC0 is GPIO40. The 3V2 track bank draws at most 6 × 3.4/8k = 2.55 mA. A single active lamp draws ≤1.82 mA through 1 kΩ at 3.4 V with Vf ≥1.6 V. Test 4 mA pad drive. The scanner and tracks share 3V2. A full clockwise code may clip against the filtered ADC rail. Check that the mux never overdrives the ADC, including power cycling. Calibrate end stops and clamp normalized travel to [0,1]. Keep the mux and tracks together, cross at SCAN via 1 kΩ with the 10 nF reservoir on the ADC side. With a 3 kΩ maximum track Thevenin resistance and a provisional 500 Ω switch allowance, τ ≤47.4 µs including +5% C and +1% series R. Wait 500 µs per address, discard the first conversion then average four. At 48 MHz / 96 cycles, five conversions take 10 µs. A 520 µs slot gives 3.12 ms per frame, 9.62 ksample/s aggregate. Use only complete frames. Nominal 3.2/4096 = 0.781 mV per code. Nine effective bits would mean about eight raw codes per effective step.

Reserve 2400 cycles per 50 µs tick at 48 MHz. Budget 480 for edge capture and queue handling, 720 for control calculations, 600 for serial service and 600 for background and margin. Hardware-timestamp both edges. Require two stable logic observations 20 µs apart, <100 µs logic event latency and ≤50 µs scheduling jitter. Disarm on queue overflow, missing scan frames for 10 ms or failed converter initialization. Reset the watchdog on a verified frame only. A stopped clock or dead processor cannot ensure mute with latched outputs. Verify independent watchdog and brownout behavior before relying on this proposal.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| BUS on source 3 | 4 × 1M/(1M+1210) | 3.99517 V | 1 kΩ isolation plus 210 Ω switch scenario, low impedance drive, settled remote sense |
| Positive rail screen | 4 × 6 + 0 × 8 + 2 × 0.025 + 3 + 14 + 30 + 0 + 1 | 72.05 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 4 × 6 + 0 × 8 + 2 × 0.025 + 3 | 27.05 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 23.95 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Hot positive margin with one short | 96 − 72.050 − 12/1.485 | 15.869 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 27.050 − 12/1.485 | 60.869 mA | 50 °C provisional PTC limit, one saturated output |

The allocations use 6 mA per quad including parked channels, 8 mA per VCA package, 25 µA per switch package per rail, 3 mA for signal, ladder and cable drive, 14 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. Allocate 50 mA downstream including 29 mA controller, 11 mA for bus pulls, DAC and permission circuitry, 5 mA for tracks and lamp and 5 mA overhead. At 80% efficiency, 4.5 × 50/(11.3 × 0.8) = 24.9 mA plus 5.1 mA allowance. LDO dissipation at 4.2 V input ≈50 mW. Verify actual active and startup currents. The 0.39 A RMS recipe screen for the buck includes ripple at a higher 100 mA DC load.

At 12 V input the regulator power bound is 168 mW, about 19.3 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 80.131 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · Chatter near equal heights reorders the drums.

Set six codes to 3000,3000,300,700,900,1300. Move R2 to 100 after slot two.

**Proposed pass condition** · Observe G3,4,5,6,1,2 then G2,3,4,5,6,1. No BUS difference over 20 mV after 2 ms for a 4 V source.

## Board interfaces

Each mate includes a return. Unlisted third contacts are isolated. The rail bus distributes power inside each board. Shared amplifiers belong to their first requesting block, with all channel users named below.

| From | To | Signal | Domain | Mate |
| --- | --- | --- | --- | --- |
| rack | time | VCC | power | local |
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
| sense | route | IN1…6 | buffered analog | local |
| route | out | BUS | analog or event | local |
| time | sense | 3V2 | logic clamp supply | link4 |
| sense | hand | 3V2 | track supply | local |
| hand | time | SCAN | 0–3.2 V via 1 kΩ | link4 |
| time | hand | ADDR0 | logic | link5 |
| time | hand | ADDR1 | logic | link5 |
| time | hand | ADDR2 | logic | link6 |
| time | hand | L1 | step LED drive | link6 |
| time | hand | L2 | step LED drive | link7 |
| time | hand | L3 | step LED drive | link7 |
| time | hand | L4 | step LED drive | link8 |
| time | hand | L5 | step LED drive | link8 |
| time | hand | L6 | step LED drive | link9 |
| time | route | SEL1 | 3V2 SPST | link9 |
| time | out | G1 | 2 ms trigger | link10 |
| time | route | SEL2 | 3V2 SPST | link10 |
| time | out | G2 | 2 ms trigger | link11 |
| time | route | SEL3 | 3V2 SPST | link11 |
| time | out | G3 | 2 ms trigger | link12 |
| time | route | SEL4 | 3V2 SPST | link12 |
| time | out | G4 | 2 ms trigger | link13 |
| time | route | SEL5 | 3V2 SPST | link13 |
| time | out | G5 | 2 ms trigger | link14 |
| time | route | SEL6 | 3V2 SPST | link14 |
| time | out | G6 | 2 ms trigger | link15 |
| time | out | LAP | first item pulse | link15 |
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

## Package allocation

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| brain.buck | 1 buck | — | brain.buck.VIN, brain.buck.bulk |
| brain.ldo | 1 ldo | — | brain.ldo.input, brain.ldo.output |
| brain.processor | 1 processor | — | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69, brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 sense/iIN1 sense follower, local feedback · 7/6/5 out/oG1 plus audio, unity feedback before limit · 8/9/10 sense/iIN2 sense follower, local feedback · 14/13/12 out/oG2 plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 sense/iIN3 sense follower, local feedback · 7/6/5 out/oG3 plus audio, unity feedback before limit · 8/9/10 sense/iIN4 sense follower, local feedback · 14/13/12 out/oG4 plus audio, unity feedback before limit | — | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.amp.3 | 1/2/3 sense/iIN5 sense follower, local feedback · 7/6/5 out/oG5 plus audio, unity feedback before limit · 8/9/10 sense/iIN6 sense follower, local feedback · 14/13/12 out/oG6 plus audio, unity feedback before limit | — | pool.Front.amp.3.VCC, pool.Front.amp.3.VEE |
| pool.Front.amp.4 | 1/2/3 out/oLAP plus audio, unity feedback before limit · 7/6/5 out/oBUS plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.4.VCC, pool.Front.amp.4.VEE |
| read | 13 wiper 1 · 14 wiper 2 · 15 wiper 3 · 12 wiper 4 · 1 wiper 5 · 5 wiper 6 | 2 ground input · 4 ground input | readBy0 |
| routemux1 | 3/1/2 isolated IN1 / SEL1 / BUS node · 14/16/15 isolated IN2 / SEL2 / BUS node · 11/9/10 isolated IN3 / SEL3 / BUS node · 6/8/7 isolated IN4 / SEL4 / BUS node | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 isolated IN5 / SEL5 / BUS node · 14/16/15 isolated IN6 / SEL6 / BUS node | 11/9/10 S, D, SEL grounded · 6/8/7 S, D, SEL grounded | routemux2By0, routemux2By1 |

## P106-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 8 | iCLK.panel, iRST.panel, iIN1.panel, iIN2.panel, iIN3.panel, iIN4.panel, iIN5.panel, iIN6.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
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
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 6 | iIN1.load, iIN2.load, iIN3.load, iIN4.load, iIN5.load, iIN6.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 6 | iIN1.series, iIN2.series, iIN3.series, iIN4.series, iIN5.series, iIN6.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 6 | iIN1.clamp, iIN2.clamp, iIN3.clamp, iIN4.clamp, iIN5.clamp, iIN6.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 8 | oG1.panel, oG2.panel, oG3.panel, oG4.panel, oG5.panel, oG6.panel, oLAP.panel, oBUS.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 8 | oG1.limit, oG2.limit, oG3.limit, oG4.limit, oG5.limit, oG6.limit, oLAP.limit, oBUS.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oBUS.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oBUS.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 15 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug, link15.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 15 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket, link15.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 9 | pool.Front.cmp.1.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.amp.3.VCC, pool.Front.amp.3.VEE, pool.Front.amp.4.VCC, pool.Front.amp.4.VEE | assembly |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 4 | pool.Front.amp.1, pool.Front.amp.2, pool.Front.amp.3, pool.Front.amp.4 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iCLKFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iCLKClamp | assembly, suffix |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iRSTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iRSTClamp | assembly, suffix |
| Front | address reset | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | addr0 | assembly |
| Front | address reset | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | addr1 | assembly |
| Front | address reset | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | addr2 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | readBy0 | assembly |
| Front | read · hand | 8:1 CMOS scanner | on resistance depends on signal | 2–10 V, signals within rails | Nexperia | 74HC4051PW,118 | TSSOP-16 | C5645 | unresolved | 1 | read | assembly, suffix, application |
| Front | acquisition damping | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | readR | assembly |
| Rear | acquisition reservoir | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | readC | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown1 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown2 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown3 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown4 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown5 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown6 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sR1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sR1LED | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gDown1 | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolate1 | assembly |
| Front | switch inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | selDown1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sR2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sR2LED | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gDown2 | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolate2 | assembly |
| Front | switch inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | selDown2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sR3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sR3LED | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gDown3 | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolate3 | assembly |
| Front | switch inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | selDown3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sR4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sR4LED | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gDown4 | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolate4 | assembly |
| Front | switch inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | selDown4 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sR5 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sR5LED | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gDown5 | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolate5 | assembly |
| Front | switch inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | selDown5 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sR6 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sR6LED | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | gDown6 | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolate6 | assembly |
| Front | switch inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | selDown6 | assembly |
| Front | open bank default | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | rest | assembly |
| Front | quiet start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lapDown | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |

Proposed fitted total 224

- Separate finish · 8 × black jack nut and silver washer
- Separate finish · 8 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
