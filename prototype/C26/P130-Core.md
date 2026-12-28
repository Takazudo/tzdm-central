# P130-Core · Cut Map

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P130-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Trade the fourth note between fragments. Use LAST as a bass trigger while changing the break.

**Core population** · Read low to high and pulse LAST on the right edge.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · scan and clock engine"]
  sense["Front · protected inputs"]
  hand["Front · Read each CUT in the gap after its note"]
  route["Front · One live wiper bank"]
  out["Front · isolated drivers"]
  rack -->|"VCC"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return"| route
  sense -->|"protected rails and return, 3V2"| hand
  time -->|"3V2"| sense
  sense -->|"CLK, RST, SELADC"| time
  hand -->|"V1 … V8 (8 lines)"| route
  time -->|"S1 … S8 (8 lines)"| route
  route -->|"S1 to step 1 … S8 to step 8 (8 lines)"| hand
  route -->|"CV"| out
  hand -->|"CUT1 … CUT7 (7 lines)"| time
  time -->|"HIT, LAST"| out
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs, local regulator with permanent 4.7 kΩ preload |
| time | Rear | Choose the active lane | Minimum 10 ms period, high and low ≥1 ms. Stopping is allowed. Qualify levels before arming. | RP2354B edge capture and state table |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Read each CUT in the gap after its note | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | One live wiper bank | One-hot SPST selection after individual followers |
| out | Front | Isolate cables | CV, HIT and LAST | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | Minimum 10 ms period, high and low ≥1 ms. Stopping is allowed. Qualify levels before arming. |
| Startup | Wait 500 ms with both rails stable and CLK low. Require reset and a complete control snapshot before play. |
| Reset | Clear cursor and pending commands. Preview start of selected span, resample on first edge and sound that start once. |
| Simultaneous | Reset wins, discards events and drives pulses low. Apply committed edits before choosing the next span. During a pass retain old bounds, direction and selection. |
| Clipping | Limit performance inputs to listed ranges. Remove overdrive, which may saturate amplifiers or inject clamp current. |
| Inactive | Preview selected first address. Event outputs return low. Unselected wipers stay buffered and disconnected. |
| Failure | Ignore output on interrupted rails, stuck selector, unstable reference or overload. |
| Recovery | Remove the fault, restart both rails and repeat reset with CLK low. Verify the first visit before patching. |
| Impedance | Keep wipers and feedback on Front. Cross logic, return and power, plus the conditioned paths listed below. Check coupling and skew before adoption. |
| Depth with cable | Provisional two-board depth 1.5 + 10 + 2 × 1.6 + 12 + 16.6 = 43.3 mm including rear plug, about 53 mm allowing bend. Verify engagement, connector count, stack and cable. |

Take ascending raised ends plus 8. Bounds are previous end + 1 through chosen end inclusive. Sample cuts and selection only on entry after LAST or reset. Index from zero by floor(N × clamp(SEL/5,0,1)), capped at N−1. Retain current index until 40 mV beyond a boundary. Recompute directly on a mask change. HIT on every clock, LAST at terminal including length one.

| State | Condition | Transaction | Result |
| --- | --- | --- | --- |
| Entry | First CLK or previous LAST | Latch endpoints, selection and direction | HIT at leading note |
| Inside | Edit CUT or SEL | Keep previous snapshot | Current phrase finishes |
| Terminal | Visit final address | Request boundary on next clock | HIT plus LAST |
| Single note | Entry and terminal coincide | Finish pass within one beat | Both outputs every visit |

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Advance on rising edge | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| iRST | RST | High parks transport and vetoes events | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path, source ≤100 Ω | — |
| sV1 | V1 | Tune fragment note 1 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| sV2 | V2 | Tune fragment note 2 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| sV3 | V3 | Tune fragment note 3 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| sV4 | V4 | Tune fragment note 4 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| sV5 | V5 | Tune fragment note 5 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| sV6 | V6 | Tune fragment note 6 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 6 owns the beat, independent of level |
| sV7 | V7 | Tune fragment note 7 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 7 owns the beat, independent of level |
| sV8 | V8 | Tune fragment note 8 | 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 8 owns the beat, independent of level |
| oCV | CV | Live selected fader, unquantized | 0–5 V | Preview selected first address | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| iSEL | SEL | Select equal-width span at a boundary | 0–5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| tCUT1 | CUT1 | End fragment after 1 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| tCUT2 | CUT2 | End fragment after 2 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| tCUT3 | CUT3 | End fragment after 3 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| tCUT4 | CUT4 | End fragment after 4 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| tCUT5 | CUT5 | End fragment after 5 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| tCUT6 | CUT6 | End fragment after 6 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| tCUT7 | CUT7 | End fragment after 7 | ON–ON | JOIN suggested, retains setting | 3.2 V via 10 kΩ | CUT / JOIN |
| oHIT | HIT | 2 ms for every visit including repeats | 0 or 3.2 V | 0 V | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oLAST | LAST | 2 ms on terminal note of chosen direction | 0 or 3.2 V | 0 V | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Timing and conversion

The RP2354B uses internal 2 MB flash and a proposed 16 KiB of 520 kB SRAM including 64 × 16 bytes for timestamps. The 12 MHz crystal sees two 15 pF legs plus about 2.5 pF stray for a 10 pF target. Verify drive and startup. Use a 48 MHz system and ADC clock. Preserve all 18 processor bypass obligations, the 1.1 V core supply, filtered analog supply and internal flash connections. Pin 75 QSPI_SS serves BOOT. Hold BOOT through RUN reset for service, debug and load over target-referenced SWCLK/GND/SWDIO only. Unassigned GPIO high impedance with input buffers disabled. No USB supply or code here.

Budget 2400 cycles per 50 µs service tick, 500 capture, 800 decisions, 500 output scheduling and 600 margin. Hardware timestamps require two agreeing levels 20 µs apart. Treat events within 20 µs as simultaneous. Allow 100 µs to commit, open the old switch for 10 µs before enabling the new one, then delay event outputs 1 ms for CV settling unless otherwise specified. Keep the connection on repeated notes. Trigger width 2 ms, timing tolerance ±50 µs. Sample levers at 1 kHz and require five equal observations. Level gates need 100 µs setup to guarantee inclusion. Never replay a clock held high through startup.

A brownout, queue overflow or stale control frame over 10 ms requests all selectors and pulses low and a watchdog restart. Require fresh inputs and reset before rearming. A hung core can retain outputs until hardware reset. Check POR pad pulls, 4 mA lamp drive, input leakage, watchdog independence and unpowered clamps.

| GPIO | Service |
| --- | --- |
| 0 | CLK |
| 1 | RST |
| 3 | HIT |
| 4 | LAST |
| 8 | S1 |
| 9 | S2 |
| 10 | S3 |
| 11 | S4 |
| 12 | S5 |
| 13 | S6 |
| 14 | S7 |
| 15 | S8 |
| 16 | CUT1 |
| 17 | CUT2 |
| 18 | CUT3 |
| 19 | CUT4 |
| 20 | CUT5 |
| 21 | CUT6 |
| 22 | CUT7 |
| 40 | SEL ADC0 |

A buffered 0–5 V control through 10 kΩ above 12.1 kΩ gives 0–2.738 V. Use BAT54S at each tap and 1 kΩ into 1 nF at each ADC. At 3.2 V and 12 bits one count is 0.781 mV, or 1.43 mV referred to the control. Calibrate endpoints and clamp to range. Allow 7.5 kΩ source including switch and isolation, 1.05 nF effective maximum. At 80 µs acquisition the single-pole residue is below 0.004%. Discard the first conversion, average four in the next 10 µs at 96 cycles each. Use a 100 µs slot. Test effective bits, backfeed, offset, clamp leakage and reference drift. An unpowered ADC cannot be assumed safe under patch.

Scan SEL each 100 µs (50 k conversions/s), reject calibrated input error above 20 mV. The narrowest ideal selection interval is 5/8 = 625 mV. Two 40 mV margins leave 545 mV. Save seven cut bits and inclusive bounds independently of the live mask.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| New second fragment length | 4 − 3 | 1 step | boundary snapshot 3,4,5,8 |
| Positive rail screen | 4 × 6 + 2 × 0.025 + 4 + 14.1 + 30 + 6.52 + 1 | 79.67 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 4 × 6 + 2 × 0.025 + 4 | 28.05 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 16.33 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Regulator minimum output load | 4.75 / (4.7 × 1.02) + 4.75 / (30 × 1.02) | 1.14605 mA | Ignore collector loads, allow ±2% resistance including drift. Check against 1 mA. |
| Regulator maximum output load | (2 + 1) × 1.14 + 0.18 | 3.6 mA | All collectors low, divider and preload. Compare to 40 mA. |
| Regulator input budget | (2 + 1) × 1.14 + 0.18 + 9 + 1.5 | 14.1 mA | Output loads plus bias and reserve, all from positive rail |
| Minimum pin 8 voltage | 11.3 − 0.102 × 14.1 | 9.8618 V | Assumed protected rail and 102 Ω hot filter. Check at least 7 V. |
| Logic filter dissipation | 0.102 × 14.1² | 20.279 mW | 80 mW design ceiling |
| Preload dissipation | 5.25² / (4.7 × 0.98) | 5.984 mW | 80 mW design ceiling |
| Regulator junction screen | 50 + 12 × 14.1 × 0.115 | 69.458 °C | 12 V upper input, all input power as heat, 115 °C/W. Compare to 125 °C. |
| Hot positive margin with one short | 96 − 79.670 − 12/1.485 | 8.249 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 28.050 − 12/1.485 | 59.869 mA | 50 °C provisional PTC limit, one saturated output |

At V8 set to 4 V, the active follower drives S8 through 1 kΩ. With a provisional 210 Ω switch and 1 MΩ return, 4 × 10⁶ / 1001210 = 3.9952 V at the CV driver. Tip feedback corrects the 1.5 kΩ cable drop. Require ±25 mV from the measured wiper after 2 ms at 100 kΩ and 500 pF. See [error and fault budgets](evidence.md) for the temperature and switch assumptions.

The allocations use 6 mA per quad including parked channels, 25 µA per switch package per rail, 4 mA for signal, ladder and cable drive, 14.1 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. The reference allocation is 6.52 mA including 1.4 mA overhead, 0.64 mA per worst-case track and 0.065 mA per knob. The logic supply has 2 comparator pull-ups and its own permanent 4.7 kΩ load at pin 1. Count the threshold divider once. The processor, toggles and step lamps draw from 3V2. Check the [regulator limits and bias assumptions](evidence.md#processor-regulator-load) for both gate extremes. The 30 mA buck input allocation includes 50 mA downstream at 4.5 V, 80% efficiency and 11.3 V input (24.9 mA plus 5.1 mA reserve). Allow 30 mA core and I/O, 2 mA lamp, 5 mA pulls, 3 mA control switching and 10 mA reserve. Check 4.49 V from 0.765 × (1 + 48.7/10), Schottky isolation and LDO 3.208 V from 0.8 × (1 + 3.01/1). At 4.2 V LDO input allow 50 mW heat.

At 12 V input the regulator power bound is 169.2 mW, about 19.5 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 87.751 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · A cut changes the active span before its last note.

Raise CUT3 and CUT5, SEL 2 V. During 4 add CUT4 and hold SEL.

**Proposed pass condition** · Hear 4,5 first. New second fragment repeats 4 with HIT and LAST on every clock.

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
| time | sense | 3V2 | GPIO clamp rail | link3 |
| sense | hand | 3V2 | logic supply | local |
| sense | time | CLK | conditioned logic | link3 |
| sense | time | RST | conditioned logic | link4 |
| hand | route | V1 | buffered 0–5 V | local |
| time | route | S1 | active high one-hot | link4 |
| route | hand | S1 to step 1 | lamp shares address | local |
| hand | route | V2 | buffered 0–5 V | local |
| time | route | S2 | active high one-hot | link5 |
| route | hand | S2 to step 2 | lamp shares address | local |
| hand | route | V3 | buffered 0–5 V | local |
| time | route | S3 | active high one-hot | link5 |
| route | hand | S3 to step 3 | lamp shares address | local |
| hand | route | V4 | buffered 0–5 V | local |
| time | route | S4 | active high one-hot | link6 |
| route | hand | S4 to step 4 | lamp shares address | local |
| hand | route | V5 | buffered 0–5 V | local |
| time | route | S5 | active high one-hot | link6 |
| route | hand | S5 to step 5 | lamp shares address | local |
| hand | route | V6 | buffered 0–5 V | local |
| time | route | S6 | active high one-hot | link7 |
| route | hand | S6 to step 6 | lamp shares address | local |
| hand | route | V7 | buffered 0–5 V | local |
| time | route | S7 | active high one-hot | link7 |
| route | hand | S7 to step 7 | lamp shares address | local |
| hand | route | V8 | buffered 0–5 V | local |
| time | route | S8 | active high one-hot | link8 |
| route | hand | S8 to step 8 | lamp shares address | local |
| route | out | CV | selected voltage to tip feedback driver | local |
| sense | time | SELADC | conditioned 0–3.2 V | link8 |
| hand | time | CUT1 | high when up, 1 kΩ series | link9 |
| hand | time | CUT2 | high when up, 1 kΩ series | link9 |
| hand | time | CUT3 | high when up, 1 kΩ series | link10 |
| hand | time | CUT4 | high when up, 1 kΩ series | link10 |
| hand | time | CUT5 | high when up, 1 kΩ series | link11 |
| hand | time | CUT6 | high when up, 1 kΩ series | link11 |
| hand | time | CUT7 | high when up, 1 kΩ series | link12 |
| time | out | HIT | positive logic pulse | link12 |
| time | out | LAST | positive logic pulse | link13 |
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

## Package allocation

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| ref.ic | 1 reference | — | ref.ic.VCC |
| brain.buck | 1 buck | — | brain.buck.VIN, brain.buck.bulk |
| brain.ldo | 1 ldo | — | brain.ldo.input, brain.ldo.output |
| brain.processor | 1 processor | — | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69, brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 |
| pool.Front.amp.1 | 1/2/3 hand/ref invert +REF to −REF, plus grounded · 7/6/5 out/oCV plus CV, split feedback at tip and driver · 8/9/10 sense/iSEL sense follower, local feedback · 14/13/12 out/oHIT plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oLAST plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| handC20573271 | 1/2/3 V1 wiper follower, OUT to minus · 7/6/5 V2 wiper follower, OUT to minus · 8/9/10 V3 wiper follower, OUT to minus · 14/13/12 V4 wiper follower, OUT to minus | — | handC20573271By0, handC20573271By1 |
| handC20573272 | 1/2/3 V5 wiper follower, OUT to minus · 7/6/5 V6 wiper follower, OUT to minus · 8/9/10 V7 wiper follower, OUT to minus · 14/13/12 V8 wiper follower, OUT to minus | — | handC20573272By0, handC20573272By1 |
| routemux1 | 3/1/2 isolated V1 / S1 / CV · 14/16/15 isolated V2 / S2 / CV · 11/9/10 isolated V3 / S3 / CV · 6/8/7 isolated V4 / S4 / CV | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 isolated V5 / S5 / CV · 14/16/15 isolated V6 / S6 / CV · 11/9/10 isolated V7 / S7 / CV · 6/8/7 isolated V8 / S8 / CV | — | routemux2By0, routemux2By1 |

## P130-Core · proposed population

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
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iCLK.panel, iRST.panel, iSEL.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oCV.panel, oHIT.panel, oLAST.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oCV.limit, oHIT.limit, oLAST.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | oCV.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | oCV.fast | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iSEL.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iSEL.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | iSEL.clamp | assembly, pinout |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 7 | tCUT1.panel, tCUT2.panel, tCUT3.panel, tCUT4.panel, tCUT5.panel, tCUT6.panel, tCUT7.panel | assembly, manufacturer evidence, contacts |
| Front | input pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 7 | tCUT1.pull, tCUT2.pull, tCUT3.pull, tCUT4.pull, tCUT5.pull, tCUT6.pull, tCUT7.pull | assembly |
| Front | GPIO isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 7 | tCUT1.series, tCUT2.series, tCUT3.series, tCUT4.series, tCUT5.series, tCUT6.series, tCUT7.series | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 13 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 13 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.cmp.1.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Rear | regulator minimum load | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | logicPreload | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iCLKFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iCLKClamp | assembly, suffix |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iRSTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iRSTClamp | assembly, suffix |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV1LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S1Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S1Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV2LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S2Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S2Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV3LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S3Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S3Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV4LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S4Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S4Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV5 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV5LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S5Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S5Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV6 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV6LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S6Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S6Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV7 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV7LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S7Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S7Off | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV8 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV8LED | assembly |
| Front | collision isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | S8Limit | assembly |
| Front | open on loss of drive | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | S8Off | assembly |
| Front | bank discharge | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | CVRest | assembly |
| Front | scale | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | SELTop | assembly |
| Front | scale | 12.1k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0712K1L | 0603 | C123417 | unresolved | 1 | SELFoot | assembly |
| Front | tap clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | SELClamp | assembly, suffix |
| Front | sampling isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | SELADC | assembly |
| Rear | sample reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | SELHold | assembly |
| Front | event default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | HITOff | assembly |
| Front | event default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | LASTOff | assembly |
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

Proposed fitted total 215

- Separate finish · 3 × black jack nut and silver washer
- Separate finish · 3 × red jack nut and silver washer
- Separate finish · 7 × toggle nut, washer and 1.4 mm spacer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
