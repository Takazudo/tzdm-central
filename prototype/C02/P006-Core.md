# P006-Core · Sorted Arpeggio

Cross the outer notes while a four-hit climb is playing. The ear should follow the original chord to the top before the new order appears.

Base instrument. Same population for Compact and Play. Physical hold. Hardware tests NOT RUN.

[Engineering assumptions and evidence](engineering.md) · [Grouped population](P006-Core-bom.md) · [One row per part](P006-Core.csv)

## Event and operating states

Leave SPAN full. With NOTE1…4 at 4, 1, 3, 2 V, the ascending address list is 2,4,3,1. Move NOTE1 to 0.5 V after hit one. The following list is 1,2,4,3. DESC reverses voltage groups while preserving panel order within each tie.

| Condition | Response |
| --- | --- |
| Timing | 20…250 ms per beat for the drift study. On beat one break all reads, set sources for 20 µs, track all four for 2 ms then wait 0.5 ms. Scan and order by 3.1 ms. Make the new selection at 3.2 ms on every clock, after a 10 µs break. At 5.2 ms pulse HIT and any TOP for 2 ms. |
| Startup | Apply both rails, leave clocks low and allow 500 ms. Wait for reference soak and stable controls before enabling reads. |
| Reset | Mute reads, stop tracking, assert STOP for 3 ms and erase the index. First fresh clock starts capture. Hold reset ≥10 ms. Use low then high after reset. A timing exception requires a new reset. |
| Simultaneous | Reset or clear dominates. Use only already stable lever states at capture. A simultaneous change waits one lap. Equal measured ranks preserve panel order. |
| Inactive | Empty inputs ground, inactive pulses low. No clock leaves the previous analog note drifting. Before first capture all reads are off. |
| Clipping | Use unipolar 0…5 V. Outside that range amplifier overload or ADC clamp current invalidates capture. |
| Failure | Invalid on a missing rail, out-of-window event or short. Beware stale ranks. |
| Recovery | Remove fault, power down to discharge if rails failed, restore both supplies, reapply reset or clear with clocks low and repeat the patch. |
| Impedance | Keep raw wipers, jack sense and lamp feedback on front. Engine owns storage, comparisons beyond gate conditioning and timing nodes. Verify common return, connector pickup and guarded nodes. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm posts, about 43.3 mm to plug and 53 mm with cable bend. Reserve 5 mm more pending mechanical test. |
| Processing | RP2354B on 3V2 with 1V1 core, 12 MHz crystal and proposed 48 MHz clock. Reserve 256 KiB of 2 MB flash and 16 KiB of 520 kB SRAM including 64 timestamps of 16 bytes. Capture edges to 1 µs. Budget 480 cycles per 10 µs service period, scan levers at 1 kHz with eight identical reads. Overflow or deadline miss must mute, clear and rearm. Hold STOP high through boot. RUN resets, BOOT held through reset requests ROM recovery. Use target-rated SWD and verify readback. No USB power or program supplied. ADC 12 nominal bits at 20 ksamples/s aggregate, discard first of each pair. No DAC. GP4 CLK, GP5 RESET, GP6 STOP. GP7 DESC, GP8 HIT, GP9 TOP. GP40…43 ADC in HELD order. GP12 SAMPLE, GP13 CV1sel, GP14 CV2sel, GP15 CV3sel, GP16 CV4sel. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · Protect both rails and derive timing supplies"]
  hands["front · Read SPAN, DESC, NOTE1, NOTE2, NOTE3, NOTE4, CLK, RESET"]
  time["engine · Freeze and sort"]
  path["engine · Rank four held notes"]
  send["front · Drive CV, HIT, TOP"]
  time -->|"3.2 V control · STOP, SAMPLE, CV1sel, CV2sel, CV3sel, CV4sel"| path
  path -->|"pre-divider volts · HELD1…4"| time
  rack -->|"protected power · VCC, VEE, GND, 5V, CREF"| hands
  time -->|"switch supply · 3V2"| hands
  hands -->|"supply · VCC, VEE, GND"| send
  hands -->|"logic 5 V · CLK, RESET"| time
  hands -->|"contact · DESC"| time
  hands -->|"buffered volts · NOTE1, NOTE2, NOTE3, NOTE4"| path
  path -->|"analog volts · CV"| send
  time -->|"logic level · HIT, TOP"| send
  rack -->|"rails · VCC, VEE, GND, 5V"| path
  rack -->|"power · VCC, 5V, GND"| time
```

| Block | Board | Domain | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect both rails and derive timing supplies | Shroud, series protection, PTCs, reservoirs, regulator and filtered divider | 16 |
| hands | front | mixed | Read SPAN, DESC, NOTE1, NOTE2, NOTE3, NOTE4, CLK, RESET | Gate comparators, track followers and isolated LED feedback | 54 |
| time | engine | mixed | Freeze and sort | Rack controller with local clock, bypass, service and reset | 82 |
| path | engine | analog | Rank four held notes | Guarded samples, four scaled ADC branches and one-hot analog replay. | 31 |
| send | front | analog | Drive CV, HIT, TOP | One split-feedback amplifier per output | 17 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate7 | mate7.plug ↔ mate7.socket | 3V2, NC, NC |
| mate9 | mate9.plug ↔ mate9.socket | CLK, RESET, NC |
| mate11 | mate11.plug ↔ mate11.socket | DESC, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | NOTE1, NOTE2, NOTE3 |
| mate15 | mate15.plug ↔ mate15.socket | NOTE4, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | CV, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | HIT, TOP, NC |

## Player interface

Switch meanings follow open then grounded sense. Verify actual lever travel. Continuous knobs have no detent. Printed labels retain their source names.

| ID | Legend | Role | Action | Priority | Range | Normal | Load | Throws or lamp | Part ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kSPAN | SPAN | continuous | Set full fader voltage for the next capture | secondary | 0…5 V | As set, clockwise increases | Wiper follower | — | kSPAN.panel |
| tDESC | DESC | two-state toggle | Read low first / high first, sampled at lap start | setup | Open / grounded sense | Mechanical position | 10 kΩ pull-up | UP / DN | tDESC.panel |
| sNOTE1 | NOTE1 | unipolar fader | Tune note 1 | live | 0…SPAN (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsNOTE1 |
| sNOTE2 | NOTE2 | unipolar fader | Tune note 2 | live | 0…SPAN (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsNOTE2 |
| sNOTE3 | NOTE3 | unipolar fader | Tune note 3 | live | 0…SPAN (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsNOTE3 |
| sNOTE4 | NOTE4 | unipolar fader | Tune note 4 | live | 0…SPAN (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsNOTE4 |
| iCLK | CLK | input | Advance rank or capture a new lap | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iCLK.panel |
| iRESET | RESET | input | Priority reset while high | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iRESET.panel |
| oCV | CV | output | Captured rank voltage | patch | 0…5 V | Zero through reset | ≥100 kΩ, 0…10 nF | — | oCV.panel |
| oHIT | HIT | output | Pulse per rank | patch | 0/3.2 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | oHIT.panel |
| oTOP | TOP | output | Pulse on highest rank including first descending hit | patch | 0/3.2 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | oTOP.panel |

## Calculated path and limits

| Quantity | Calculation | Result | Basis |
| --- | --- | --- | --- |
| Last pitch, first lap | NOTE1 sampled before movement | 4 V | Ideal patch at the stated settings before errors unless noted |
| Store settling | ln(1000) × 1865 Ω × 105 nF | 1352.71118 µs | To 0.1%, conditioned on 350 Ω per closed switch |
| Room memory error | 1.18 nA × 1 s / 95 nF | 12.42105 mV | Conditional leakage screen, hot insulation unverified |
| Warm memory error | 16.4 nA × 1 s / 95 nF | 172.63158 mV | Conditional leakage screen, hot insulation unverified |
| Rank conversion | 4 channels × 2 / 20000 | 400 µs | One discarded sample each |
| Worst divider difference | 5 × (0.505 − 0.495) | 50 mV | At ADC before calibration, two opposing 1% resistor pairs |
| Track and reference network | 4 × 0.627 + 1 × 0.063 + 0 × 1.26 + 0.1 | 2.671 mA | Includes any bank followers, inverter and bias networks. Peak Loop memory-driven tracks use the signal reserve. |
| Integral LEDs | 4 × 2.31 | 9.24 mA | 5.01 V across 2178 Ω, verify actual wiper maxima |
| Logic regulator feed | 7 + 2 + 2 × 1.13 + 0 × 0.54 | 11.26 mA | Overhead, dynamic and threshold allowance, receiver and local pulls |
| Positive rail | 36.15 + 2.671 + 9.24 + 11.26 + 25.20 | 84.521 mA | Quads and switches, tracks, LEDs, logic, then comparator, CPU, reference IQ and signal allowance |
| Negative rail | 36.15 + 8 | 44.15 mA | Quads and switches plus sink allowance including signed loads |

## Experiment

Noise can swap two close voices even when the faders are stationary.

Clock at 10 Hz, make the crossing above and then tie NOTE1 and NOTE2 at 1 V. Record CLK, CV, HIT and TOP for three laps.

Proposed acceptance — Hear 1,2,3,4 then 0.5,1,2,3 V within 25 mV at 6 ms after each edge. Four HITs, one TOP each lap. Confirm both tied addresses in order with a service trace.

## Physical obligations

200 instances in 140 groups. 15 packages with 37 active and 6 parked sections. 9 connector pairs. 200 instances await assembly confirmation. Open exact manufacturer evidence for 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, FNR4030S100MT, FNR4030S4R7MT, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TS-1187A-B-A-B. See CSV for further role, pin and qualification gaps.

| Package | Used terminal groups | Unused state | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/kSPAN unity wiper buffer · 8/9/10 send/oCV plus CV, split feedback at tip and driver · 14/13/12 send/oHIT plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oTOP plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pathmux1 | 3/1/2 HELD1 feed through switch high on SAMPLE to HELD1 node · 14/16/15 HELD1 drain through switch high on STOP to HELD1 node · 11/9/10 HELD2 feed through switch high on SAMPLE to HELD2 node · 6/8/7 HELD2 drain through switch high on STOP to HELD2 node | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 HELD3 feed through switch high on SAMPLE to HELD3 node · 14/16/15 HELD3 drain through switch high on STOP to HELD3 node · 11/9/10 HELD4 feed through switch high on SAMPLE to HELD4 node · 6/8/7 HELD4 drain through switch high on STOP to HELD4 node | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 HELD1 through switch high on CV1sel to CV bus · 14/16/15 HELD2 through switch high on CV2sel to CV bus · 11/9/10 HELD3 through switch high on CV3sel to CV bus · 6/8/7 HELD4 through switch high on CV4sel to CV bus | — | pathmux3VCC, pathmux3VEE |
| pathamp1 | 1/2/3 HELD1 from + HELD1 node and − HELD1 unity feedback · 7/6/5 HELD2 from + HELD2 node and − HELD2 unity feedback · 8/9/10 HELD3 from + HELD3 node and − HELD3 unity feedback · 14/13/12 HELD4 from + HELD4 node and − HELD4 unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 CV from + CV bus and − CV unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| handsamp1 | 1/2/3 NOTE1 B from + NOTE1 wiper and − NOTE1 E · 7/6/5 NOTE1 from + NOTE1 wiper and − NOTE1 unity feedback · 8/9/10 NOTE2 B from + NOTE2 wiper and − NOTE2 E · 14/13/12 NOTE2 from + NOTE2 wiper and − NOTE2 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 NOTE3 B from + NOTE3 wiper and − NOTE3 E · 7/6/5 NOTE3 from + NOTE3 wiper and − NOTE3 unity feedback · 8/9/10 NOTE4 B from + NOTE4 wiper and − NOTE4 E · 14/13/12 NOTE4 from + NOTE4 wiper and − NOTE4 unity feedback | — | handsamp2VCC, handsamp2VEE |
