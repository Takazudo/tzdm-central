# P007-Core · Peak Loop

Feed a different accent to every beat. At the following downbeat freeze the loop and lower only the last beat.

Base instrument. Same population for Compact and Play. Physical hold. Hardware tests NOT RUN.

[Engineering assumptions and evidence](engineering.md) · [Grouped population](P007-Core-bom.md) · [One row per part](P007-Core.csv)

## Event and operating states

The outgoing beat owns the write. Close beat four with the old REC flag before accepting FRZ for beat one. A first lap of 1,4,2,3 V peaks plays on lap two. Moving GAIN4 to half makes the last accent 1.5 V immediately.

| Condition | Response |
| --- | --- |
| Timing | 50…250 ms per beat. Hand off detectors at CLK, mute the old read then select the next gain after 20 µs. Settle the outgoing write source for 0.7 ms, save for 2 ms, isolate for 10 µs then discharge the retired detector for ≥3 ms. Pulse BEAT and any BAR at +2.1 ms for 2 ms. |
| Startup | Apply both rails, leave clocks low and allow 500 ms. Wait for reference soak and stable controls before enabling reads. |
| Reset | Drop replay and all writes, park and discharge both detectors and clear MEM1…4 for 3 ms. First clock opens beat one. No closing write on that first edge. Hold reset ≥10 ms. Use low then high after reset. A timing exception requires a new reset. |
| Simultaneous | Reset or clear dominates. The old interval closes first. Sample stable HOLD at bar start, keeping the prior state for any unsettled throw. A peak in the aperture has uncertain ownership. |
| Inactive | Empty inputs ground, inactive pulses low. Without CLK the current accent stays selected, memory drifts and recording cannot advance. An unarmed detector is parked. |
| Clipping | Negative ENV cannot write a positive peak. Above 5 V invalidates gain and lamp limits. Analog paths can saturate at the protected rails. |
| Failure | Invalid on a missing rail, out-of-window event or short. Beware handoff error. |
| Recovery | Remove fault, power down to discharge if rails failed, restore both supplies, reapply reset or clear with clocks low and repeat the patch. |
| Impedance | Keep raw wipers, jack sense and lamp feedback on front. Engine owns storage, comparisons beyond gate conditioning and timing nodes. Verify common return, connector pickup and guarded nodes. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm posts, about 43.3 mm to plug and 53 mm with cable bend. Reserve 5 mm more pending mechanical test. |
| Processing | RP2354B on 3V2 with 1V1 core, 12 MHz crystal and proposed 48 MHz clock. Reserve 256 KiB of 2 MB flash and 16 KiB of 520 kB SRAM including 64 timestamps of 16 bytes. Capture edges to 1 µs. Budget 480 cycles per 10 µs service period, scan levers at 1 kHz with eight identical reads. Overflow or deadline miss must mute, clear and rearm. Hold STOP high through boot. RUN resets, BOOT held through reset requests ROM recovery. Use target-rated SWD and verify readback. No USB power or program supplied. Use no ADC. No DAC, analog replay. GP4 CLK, GP5 RESET, GP6 STOP. GP7 HOLD, GP8 BEAT, GP9 BAR. GP12 oddTrack, GP13 oddDump, GP14 oddRead, GP15 oddPark, GP16 evenTrack, GP17 evenDump, GP18 evenRead, GP19 evenPark, GP20 save1, GP21 play1, GP22 save2, GP23 play2, GP24 save3, GP25 play3, GP26 save4, GP27 play4. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · Protect both rails and derive timing supplies"]
  hands["front · Read ENV, CLK, RESET, GAIN1, GAIN2, GAIN3, GAIN4, HOLD"]
  time["engine · Separate writes from playback"]
  path["engine · Record the closing interval"]
  send["front · Drive ACC, BEAT, BAR"]
  time -->|"3.2 V control · STOP, oddTrack, oddDump, oddRead, oddPark, evenTrack, evenDump, evenRead, evenPark, save1, play1, save2, play2, save3, play3, save4, play4"| path
  rack -->|"protected power · VCC, VEE, GND, 5V, CREF"| hands
  time -->|"switch supply · 3V2"| hands
  hands -->|"supply · VCC, VEE, GND"| send
  hands -->|"logic 5 V · CLK, RESET"| time
  hands -->|"contact · HOLD"| time
  hands -->|"buffered volts · ENV, GAIN1, GAIN2, GAIN3, GAIN4"| path
  path -->|"stored levels · MEM1, MEM2, MEM3, MEM4"| hands
  path -->|"analog volts · ACC"| send
  time -->|"logic level · BEAT, BAR"| send
  rack -->|"rails · VCC, VEE, GND, 5V"| path
  rack -->|"power · VCC, 5V, GND"| time
```

| Block | Board | Domain | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- | --- |
| rack | engine | power | Protect both rails and derive timing supplies | Shroud, series protection, PTCs, reservoirs, regulator and filtered divider | 16 |
| hands | front | mixed | Read ENV, CLK, RESET, GAIN1, GAIN2, GAIN3, GAIN4, HOLD | Gate comparators, track followers and isolated LED feedback | 51 |
| time | engine | mixed | Separate writes from playback | Rack controller with local clock, bypass, service and reset | 66 |
| path | engine | analog | Record the closing interval | Alternating precision peak paths, write bus, four analog stores and buffered gain readback. | 64 |
| send | front | analog | Drive ACC, BEAT, BAR | One split-feedback amplifier per output | 17 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate1 | mate1.plug ↔ mate1.socket | VCC, VEE, GND |
| mate4 | mate4.plug ↔ mate4.socket | 5V, CREF, NC |
| mate6 | mate6.plug ↔ mate6.socket | 3V2, NC, NC |
| mate8 | mate8.plug ↔ mate8.socket | CLK, RESET, NC |
| mate10 | mate10.plug ↔ mate10.socket | HOLD, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | ENV, GAIN1, GAIN2 |
| mate14 | mate14.plug ↔ mate14.socket | GAIN3, GAIN4, NC |
| mate16 | mate16.plug ↔ mate16.socket | MEM1, MEM2, MEM3 |
| mate19 | mate19.plug ↔ mate19.socket | MEM4, NC, NC |
| mate20 | mate20.plug ↔ mate20.socket | ACC, NC, NC |
| mate21 | mate21.plug ↔ mate21.socket | BEAT, BAR, NC |

## Player interface

Switch meanings follow open then grounded sense. Verify actual lever travel. Continuous knobs have no detent. Printed labels retain their source names.

| ID | Legend | Role | Action | Priority | Range | Normal | Load | Throws or lamp | Part ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iENV | ENV | input | Positive envelope to peak detector | patch | 0…5 V | 0 V | 1 MΩ, source ≤100 Ω | — | iENV.panel |
| iCLK | CLK | input | Close old interval and start the next | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iCLK.panel |
| iRESET | RESET | input | Priority reset while high | patch | 0/5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ sense | — | iRESET.panel |
| oACC | ACC | output | Current trimmed accent | patch | 0…5 V | Zero through reset | ≥100 kΩ, 0…10 nF | — | partoACC |
| oBEAT | BEAT | output | Pulse on every interval start | patch | 0/3.2 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | partoBEAT |
| oBAR | BAR | output | Pulse at beat one including first | patch | 0/3.2 V | Low until asserted | ≥100 kΩ, 0…10 nF | — | partoBAR |
| sGAIN1 | GAIN1 | unipolar fader | Scale the stored peak or duration of beat 1 | live | 0…MEM1 (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsGAIN1 |
| sGAIN2 | GAIN2 | unipolar fader | Scale the stored peak or duration of beat 2 | live | 0…MEM2 (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsGAIN2 |
| sGAIN3 | GAIN3 | unipolar fader | Scale the stored peak or duration of beat 3 | live | 0…MEM3 (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsGAIN3 |
| sGAIN4 | GAIN4 | unipolar fader | Scale the stored peak or duration of beat 4 | live | 0…MEM4 (≤5 V) | Up increases, bottom zero | 10 kΩ track, meter and unity buffer | Red tracks local wiper volts, dark near zero | partsGAIN4 |
| tHOLD | HOLD | two-state toggle | Replace after playback / inhibit writes for the coming lap | live | Open / grounded sense | Mechanical position | 10 kΩ pull-up | REC / FRZ | tHOLD.panel |

## Calculated path and limits

| Quantity | Calculation | Result | Basis |
| --- | --- | --- | --- |
| Trimmed last beat | 3 × 0.5 | 1.5 V | Ideal patch at the stated settings before errors unless noted |
| Store settling | ln(1000) × 1865 Ω × 105 nF | 1352.71118 µs | To 0.1%, conditioned on 350 Ω per closed switch |
| Room memory error | 1.18 nA × 4 s / 95 nF | 49.68421 mV | Conditional leakage screen, hot insulation unverified |
| Warm memory error | 16.4 nA × 4 s / 95 nF | 690.52632 mV | Conditional leakage screen, hot insulation unverified |
| Detector droop | (5 + 1.18) nA × 0.25 s / 95 nF | 16.26316 mV | Illustrative rectifier leakage plus room budget |
| Track and reference network | 0 × 0.627 + 0 × 0.063 + 0 × 1.26 + 0.0 | 0.0 mA | Includes any bank followers, inverter and bias networks. Peak Loop memory-driven tracks use the signal reserve. |
| Integral LEDs | 4 × 2.31 | 9.24 mA | 5.01 V across 2178 Ω, verify actual wiper maxima |
| Logic regulator feed | 7 + 2 + 2 × 1.13 + 0 × 0.54 + 0 × 0.16 | 11.26 mA | Overhead, dynamic and threshold allowance, receiver pulls, local pulls and fixed logic IC reserves |
| Positive rail | 42.3 + 0.000 + 9.24 + 11.26 + 24.00 | 86.8 mA | Quads and switches, tracks, LEDs, logic, then comparator, CPU, reference IQ and signal allowance |
| Negative rail | 42.3 + 8 | 50.3 mA | Quads and switches plus sink allowance including signed loads |

## Experiment

A detector reset just before the handoff loses the strongest part of the beat.

Use 100 ms intervals with 40 ms flat peaks, change HOLD 20 ms ahead of the bar and replace ENV with zero. Repeat with a throw exactly at the bar. Plot each MEM across ten frozen laps.

Proposed acceptance — Replay the four peaks within 100 mV at full gains, no write into the active slot. A same-edge throw takes effect next bar. Record drift, reject over 0.1 V in four seconds at room temperature.

## Physical obligations

214 instances in 160 groups. 18 packages with 50 active and 8 parked sections. 11 connector pairs. 214 instances await assembly confirmation. Open exact manufacturer evidence for 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, FNR4030S100MT, FNR4030S4R7MT, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TS-1187A-B-A-B. See CSV for further role, pin and qualification gaps.

| Package | Used terminal groups | Unused state | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.front.amp.1 | 1/2/3 hands/iENV sense follower, local feedback | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pathmux1 | 3/1/2 ENV through switch high on oddTrack to oddSense · 14/16/15 oddParkFeed through switch high on oddPark to oddError · 11/9/10 oddFeed through switch high on oddTrack to oddCap · 6/8/7 oddReset through switch high on oddDump to oddCap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 oddPeak through switch high on oddRead to write bus · 14/16/15 ENV through switch high on evenTrack to evenSense · 11/9/10 evenParkFeed through switch high on evenPark to evenError · 6/8/7 evenFeed through switch high on evenTrack to evenCap | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 evenReset through switch high on evenDump to evenCap · 14/16/15 evenPeak through switch high on evenRead to write bus · 11/9/10 MEM1 feed through switch high on save1 to MEM1 node · 6/8/7 MEM1 drain through switch high on STOP to MEM1 node | — | pathmux3VCC, pathmux3VEE |
| pathmux4 | 3/1/2 GAIN1 through switch high on play1 to gain bus · 14/16/15 MEM2 feed through switch high on save2 to MEM2 node · 11/9/10 MEM2 drain through switch high on STOP to MEM2 node · 6/8/7 GAIN2 through switch high on play2 to gain bus | — | pathmux4VCC, pathmux4VEE |
| pathmux5 | 3/1/2 MEM3 feed through switch high on save3 to MEM3 node · 14/16/15 MEM3 drain through switch high on STOP to MEM3 node · 11/9/10 GAIN3 through switch high on play3 to gain bus · 6/8/7 MEM4 feed through switch high on save4 to MEM4 node | — | pathmux5VCC, pathmux5VEE |
| pathmux6 | 3/1/2 MEM4 drain through switch high on STOP to MEM4 node · 14/16/15 GAIN4 through switch high on play4 to gain bus | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux6VCC, pathmux6VEE |
| pathamp1 | 1/2/3 oddDrive from + oddSense and − oddError · 7/6/5 oddPeak from + oddCap and − oddPeak unity feedback · 8/9/10 evenDrive from + evenSense and − evenError · 14/13/12 evenPeak from + evenCap and − evenPeak unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 WRITE from + write bus and − WRITE unity feedback · 7/6/5 MEM1 from + MEM1 node and − MEM1 unity feedback · 8/9/10 MEM2 from + MEM2 node and − MEM2 unity feedback · 14/13/12 MEM3 from + MEM3 node and − MEM3 unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 MEM4 from + MEM4 node and − MEM4 unity feedback · 7/6/5 ACC from + gain bus and − ACC unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
| sendamp1 | 1/2/3 drive oACC from + ACC and − oACCFB · 7/6/5 drive oBEAT from + BEAT and − oBEATFB · 8/9/10 drive oBAR from + BAR and − oBARFB | 14/13/12 Ground plus, feedback minus, output isolated | sendamp1VCC, sendamp1VEE |
| handsamp1 | 1/2/3 GAIN1 B from + GAIN1 wiper and − GAIN1 E · 7/6/5 GAIN1 from + GAIN1 wiper and − GAIN1 unity feedback · 8/9/10 GAIN2 B from + GAIN2 wiper and − GAIN2 E · 14/13/12 GAIN2 from + GAIN2 wiper and − GAIN2 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 GAIN3 B from + GAIN3 wiper and − GAIN3 E · 7/6/5 GAIN3 from + GAIN3 wiper and − GAIN3 unity feedback · 8/9/10 GAIN4 B from + GAIN4 wiper and − GAIN4 E · 14/13/12 GAIN4 from + GAIN4 wiper and − GAIN4 unity feedback | — | handsamp2VCC, handsamp2VEE |
