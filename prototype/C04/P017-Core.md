# P017-Core · Rested Voices

Send a rolling pattern to TRIG and patch four drums and SPILL. Pull REST4 high to thin that drum.

**Physical hold. Hardware tests NOT RUN.** [Transfer, timing and evidence](engineering.md#p017) · [Grouped parts](P017-Core-bom.md) · [Single-instance ledger](P017-Core.csv)

## Playing states

| Condition | Behavior |
| --- | --- |
| Timing | Latch Rᵢ = 20 + 1980xᵢ ms and W = 1 + 9w ms at assignment. Write absolute deadline start + max(Rᵢ,W + 1 ms). At a hit expire all deadlines ≤ now, then search free voices from the cursor, wrapping after V4. Move the cursor one past the winner only. A spill uses W and leaves deadlines untouched. Require ≥12 ms between accepted hits. Ignore closer edges, including during choke service. Skip recovering drums. When no slot is free send one pulse to SPILL. |
| Startup | All four available, cursor on V1, no pending pulses. Require low before the first edge. Ignore initial outputs for at least 500 ms. |
| Reset | RESET high clears pulses, bookings and history. Restart at V1 after release and a new edge. |
| Simultaneous | RESET precedes expiration and expiration precedes allocation. Snapshot controls once. A fader change cannot shorten an existing booking. |
| Clipping | Bound recovery at 2 s. Even at maximum width a 20 ms booking leaves 10 ms low on the same voice. |
| Inactive | Silence clocks out existing widths and frees voices. Empty TRIG does not retrigger. |
| Failure | A high previous output could mask a second attack. Disregard output on rail loss, overload or timing violation. |
| Recovery | Remove the fault, discharge supplies, restore both rails and verify idle and the first new transition before repatching. |
| Impedance | Wipers and input protection stay on front. Sensitive timing nodes and summing junctions stay on engine. Cross buffered controls and logic. Check common return at peak lamp current. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm stack. Estimate 43.3 mm plugged, about 53 mm including bend. Allow 5 mm more pending cable and engagement checks. |
| Processing | Rack-only RP2354B with internal flash. From 12 MHz target 48 MHz, 1 µs timestamps, 10 µs arbitration bins (480 cycles), 32-bit modular deltas with 64-bit epochs. Reserve 256 KiB of 2 MB flash and 16 KiB of 520 kB SRAM including a 64 × 16 byte edge queue. Flush and mute on overflow of that queue, watchdog or missed scheduling budget. Qualify interrupt latency under all edges. No DAC. Use 12-bit ADC, filtered 3.2 V full scale, 20 ksamples/s aggregate, throw away the first conversion after switching. Calibrate endpoints, saturate fractions to 0…1 and use a 16-code dead band on changes. Scan contacts at 1 kHz, retain the last state until eight identical reads. Grounded is the second caption. SWD is for target-level service, RUN resets and BOOT held during reset enters ROM. No USB supply or executable image. Set unused GPIO inputs with pulls, leave them externally open.  Pad functions in addition to supply, boot, clock and SWD. GP4 TRIG, GP5 RESET, GP12 V1, GP13 V2, GP14 V3, GP15 V4, GP16 SPILL, GP40 REST1, GP41 REST2, GP42 REST3, GP43 REST4, GP44 WIDTH. |

## Playing surface

Legends preserve the source labels. Toggle captions run from open to grounded sense. Verify lever orientation before printing.

| Source | Legend | Role | Priority | Action | Span | Normal | Load | Lamp or throws | Part | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sREST1 | REST1 | unipolar fader | live | Recovery for drum 1 | 20…2000 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sREST1.panel |
| sREST2 | REST2 | unipolar fader | live | Recovery for drum 2 | 20…2000 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sREST2.panel |
| sREST3 | REST3 | unipolar fader | live | Recovery for drum 3 | 20…2000 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sREST3.panel |
| sREST4 | REST4 | unipolar fader | live | Recovery for drum 4 | 20…2000 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sREST4.panel |
| kWIDTH | WIDTH | continuous | secondary | Pulse length | 1…10 ms | As set, clockwise increases | Buffered wiper | — | PTV09A-4025F-B104 | kWIDTH.panel |
| iTRIG | TRIG | input | patch | Request a drum | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iTRIG.panel |
| iRESET | RESET | input | patch | Clear deadlines, pulses and pointer | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iRESET.panel |
| oV1 | V1 | output | patch | Strike drum 1 | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oV1.panel |
| oV2 | V2 | output | patch | Strike drum 2 | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oV2.panel |
| oV3 | V3 | output | patch | Strike drum 3 | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oV3.panel |
| oV4 | V4 | output | patch | Strike drum 4 | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oV4.panel |
| oSPILL | SPILL | output | patch | Unserved strike | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oSPILL.panel |

## Signal flow

```mermaid
flowchart LR
  rack["engine · power · rack"]
  hands["front · mixed · hands"]
  path["engine · analog · path"]
  time["engine · mixed · time"]
  send["front · analog · send"]
  rack -->|"VCC, GND, 5V · power"| time
  rack -->|"VCC, VEE, GND, 5V, +REF, CREF · supply and bias"| path
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"TRIG, RESET · 5 V edge"| time
  hands -->|"REST1, REST2, REST3, REST4, WIDTH · buffered control"| path
  time -->|"V1, V2, V3, V4, SPILL · logic"| send
  path -->|"REST1, REST2, REST3, REST4, WIDTH · 0…2.5 V ADC"| time
  time -->|"3V2 · clamp return"| path
```

| Block | Responsibility | Implementation | Parts |
| --- | --- | --- | --- |
| rack | Derive protected rails | Shrouded input, two diode/PTC paths, logic regulator and precision reference | 27 |
| hands | Read REST1, REST2, REST3, REST4, WIDTH, TRIG, RESET | Ground normals, buffered tracks, lamp servos and hysteretic edge receivers | 41 |
| path | Read recovery and gate length | Five independent filtered and clamped ADC inputs | 22 |
| time | Book one of four absolute deadlines | RP2354B, local converters, reference clock and service | 67 |
| send | Drive V1, V2, V3, V4, SPILL | Unity gate buffers | 15 |

| Pair | Ends | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | TRIG, RESET, NC |
| mate11 | mate11.plug ↔ mate11.socket | REST1, REST2, REST3 |
| mate14 | mate14.plug ↔ mate14.socket | REST4, WIDTH, NC |
| mate16 | mate16.plug ↔ mate16.socket | V1, V2, V3 |
| mate19 | mate19.plug ↔ mate19.socket | V4, SPILL, NC |

## Calculated limits

| Quantity | Calculation | Prediction | Assumptions |
| --- | --- | --- | --- |
| Earliest repeated spill low | 12 − 10 | 2 ms | Minimum accepted interval, maximum gate |
| Lamp ceiling | 4 × 2.31 | 9.24 mA | All faders at full voltage |
| Reference output | 4 × 0.626 + 1 × 0.063 + 1.3 | 3.867 mA | Allow all tracks, inverter and auxiliary loads even if a follower supplies a track |
| Logic feed | 7 + 2 × 1.13 + 0 × 0.54 + 2 | 11.26 mA | Regulator overhead, gate and other pull-ups, divider and switching reserve |
| Bipolar devices | 5 × 6 + 0 × 0.05 + 0 × 5 | 30.0 mA | Per rail for quad amplifiers, switches and dual OTAs |
| Positive rail | 30 + 1 + 3.867 + 1.2 + 9.24 + 11.26 + 18 + 6 | 80.567 mA | Bipolar devices, comparators, reference load and overhead, lamps, logic, processor input and signal reserve |
| Negative rail magnitude | 30 + 8 | 38.0 mA | Bipolar devices plus return reserve |

## Rejection experiment

A high previous output could mask a second attack.

Set all recoveries to 300 ms and WIDTH to 10 ms. Send seven hits 50 ms apart from reset.

Pass condition. Observe V1, V2, V3, V4, SPILL, SPILL, V1. Last allocation at 300 ms within one timing bin after calibration.

## Channel allocation

172 proposed fitted parts. Assembly route unresolved on all 101 groups. Further sourcing or qualification gaps on C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626. See ledger for specific limits and resolution.

| Package | MPN | Allocated pin groups | Parked pin groups | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 reference | — | reference.ic.VCC |
| cpu.buck | TPS562208DDCR | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | AP7365-WG-7 | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | RP2354B | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/sREST1 plus wiper, minus E, drive B · 7/6/5 hands/sREST2 plus wiper, minus E, drive B · 8/9/10 hands/sREST3 plus wiper, minus E, drive B · 14/13/12 hands/sREST4 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 hands/kWIDTH unity wiper buffer · 7/6/5 send/oV1 plus audio, unity feedback before limit · 8/9/10 send/oV2 plus audio, unity feedback before limit · 14/13/12 send/oV3 plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 send/oV4 plus audio, unity feedback before limit · 7/6/5 send/oSPILL plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iTRIG plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 REST1 from + REST1 wiper and − REST1 unity feedback · 7/6/5 REST2 from + REST2 wiper and − REST2 unity feedback · 8/9/10 REST3 from + REST3 wiper and − REST3 unity feedback · 14/13/12 REST4 from + REST4 wiper and − REST4 unity feedback | — | handsamp1VCC, handsamp1VEE |

## Separate finishing obligations

| Category | Item | Quantity | Controls |
| --- | --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 | kWIDTH |
| finish | Black jack nuts | 2 | iTRIG, iRESET |
| finish | Red jack nuts | 5 | oV1, oV2, oV3, oV4, oSPILL |
| finish | Silver 6 × 9 × 0.5 mm washers | 7 | iTRIG, iRESET, oV1, oV2, oV3, oV4, oSPILL |
| mechanical | Grounded 3U panel, selected alternative only | 1 | — |
| mechanical | 12 mm M3 loose stack posts | 4 | — |
| mechanical | M3 stack fasteners | 8 | — |
| mechanical | Rack fasteners, two diagonal | 2 | — |
| lead | Keyed rack power ribbon | 1 | — |
| lead | Removable target-compatible SWD lead | 1 | — |
