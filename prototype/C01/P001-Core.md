# P001-Core · Dwell Steps

Walk a filter through four heights. Move the last duration while the filter stays put.

**Physical hold · hardware tests NOT RUN.** Calculated proposal for either panel option. [Engineering limits and sources](engineering.md) · [Expanded list](P001-Core.csv) · [Population table](P001-Core-bom.md)

## Playing states

First clock enters 1. On entry freeze max(1,min(8,1+floor(8u))) for normalized LEN u, with ±0.01 sector hysteresis. Decrement on later clocks. At zero advance immediately and re-read only the new length. LV remains live. Every transition emits ENTER, even for identical voltages.

| Condition | Response |
| --- | --- |
| Timing | Allow 100 Hz, ≥1 ms high and low. Outputs pulse for 2 ms. Break all selects for 5 µs before making the next. |
| Startup | Select none and clear the counter. Arm position one. |
| Reset | RESET dominates all edges. Clear pulses and mute until a fresh valid entry. |
| Simultaneous | Use the latest complete LEN scan before CLK. A mode transition inside debounce uses the previous stable setting. |
| Clipping | LV stays within the reference span. End sectors saturate at one and eight. |
| Inactive | Empty inputs ground through TN. Inactive pulses stay low. Without CLK the selected LV stays live. |
| Failure | Discard output during missing rails, reset, invalid timing or short. Watch for this failure. An ADC sector border changes a running dwell. |
| Recovery | Remove fault, power down until reservoirs discharge, reapply both rails and wait ≥0.5 s before the stated reset and test. |
| Impedance | Keep raw wipers on front and storage, timing and virtual grounds on engine. Cross only the listed signals. Use short paired returns. Verify the rheostat and filtered switch crossings where fitted. |
| Depth with cable | Two boards, nominal 10 mm panel offset and 12 mm stack. Allow about 53 mm including cable, reserve another 5 mm pending engagement and bend trials. |
| Processing | RP2354B, 12 MHz crystal, proposed 48 MHz system. Limit image to 256 KiB of 2 MB flash and state to 16 KiB of 520 kB SRAM including a 64 × 16 byte event queue. Timestamp to 1 µs and budget 480 cycles per 10 µs service interval. Reject overflow or latency over 10 µs by muting and restarting. Scan switches at 1 kHz, require eight equal reads. ADC when used takes 12 nominal bits, 3.2 V full scale. Use 20 ksamples/s aggregate, discarding first conversion after channel changes. DAC unnecessary, analog switching preserves continuous levels. Rack only. Hold outputs idle through stable power and 200 ms reference soak. RUN button resets, hold BOOT on reset for ROM recovery. Qualify target-voltage SWD readback before operation. No image supplied. GP40…43 LEN1…4. GP4 CLK, GP5 RESET, GP8…11 SEL1…4, GP12 ENTER, GP13 WRAP. Unused GPIO isolated with pulls. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  time["engine · time · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V · supply"| path
  rack -->|"VCC, GND, 5V · supply"| time
  rack -->|"VCC, VEE, GND, 5V, CREF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"CLK, RESET · gate 5 V"| time
  hands -->|"LEN1, LEN2, LEN3, LEN4 · buffered dial"| time
  hands -->|"LV1, LV2, LV3, LV4 · control or CV"| path
  path -->|"CV · analog CV"| send
  time -->|"ENTER, WRAP · logic"| send
  time -->|"SEL1…4 one-hot · 3V2"| path
```

| Block | Purpose | Topology | Physical obligations |
| --- | --- | --- | --- |
| rack | Protect rack and establish thresholds | Shrouded bus, series diodes and PTCs, linear regulator and filter | 16 |
| hands | Read LV1, LV2, LV3, LV4, LEN1, LEN2, LEN3, LEN4, CLK, RESET | Switched jacks, lamp feedback, divider tracks and the listed local exceptions | 54 |
| time | Latch sector values and sequence entries | Rack controller, buck, LDO, local clock and SWD | 81 |
| path | Count the current dwell before changing the live selector | Four independent SPST paths feed a common CV node with a 1 MΩ idle return | 7 |
| send | Drive CV, ENTER, WRAP | OPA4197 split feedback at each tip | 14 |

| Link | Mate ends | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate8 | mate8.plug ↔ mate8.socket | CLK, RESET, NC |
| mate10 | mate10.plug ↔ mate10.socket | LEN1, LEN2, LEN3 |
| mate13 | mate13.plug ↔ mate13.socket | LEN4, NC, NC |
| mate14 | mate14.plug ↔ mate14.socket | LV1, LV2, LV3 |
| mate17 | mate17.plug ↔ mate17.socket | LV4, NC, NC |
| mate18 | mate18.plug ↔ mate18.socket | CV, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | ENTER, WRAP, NC |

## Playing surface

Keep every printed legend identical to its editable source label. Toggle meanings below run from open sense to grounded sense. Verify lever direction on samples.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sLV1 | LV1 | unipolar fader | live | Raise the live voltage for position 1 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sLV1.panel |
| sLV2 | LV2 | unipolar fader | live | Raise the live voltage for position 2 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sLV2.panel |
| sLV3 | LV3 | unipolar fader | live | Raise the live voltage for position 3 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sLV3.panel |
| sLV4 | LV4 | unipolar fader | live | Raise the live voltage for position 4 | 0…5 V | As set, upward increases | Wiper to meter amplifier, driven E feeds selector | Integral red LED follows wiper voltage, dark near zero. L unused | sLV4.panel |
| kLEN1 | LEN1 | continuous | live | Set clocks on entry to position 1 | 1…8 clocks over eight sectors | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | kLEN1.panel |
| kLEN2 | LEN2 | continuous | live | Set clocks on entry to position 2 | 1…8 clocks over eight sectors | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | kLEN2.panel |
| kLEN3 | LEN3 | continuous | live | Set clocks on entry to position 3 | 1…8 clocks over eight sectors | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | kLEN3.panel |
| kLEN4 | LEN4 | continuous | live | Set clocks on entry to position 4 | 1…8 clocks over eight sectors | As set, clockwise increases magnitude or signed value | High impedance wiper follower | — | kLEN4.panel |
| iCLK | CLK | input | patch | Start one timed advance | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iCLK.panel |
| iRESET | RESET | input | patch | Clear sequence and inhibit clocks while high | 0…5 V nominal, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series to hysteretic receiver | — | iRESET.panel |
| oCV | CV | output | patch | Selected live level | 0…5 V nominal | Hold or track as selected, reset to zero | ≥100 kΩ, 0…10 nF | — | oCV.panel |
| oENTER | ENTER | output | patch | Pulse on a new dwell | 0/3.2 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oENTER.panel |
| oWRAP | WRAP | output | patch | Pulse on loop return | 0/3.2 V nominal | Low unless asserted | ≥100 kΩ, 0…10 nF | — | oWRAP.panel |

## Calculated limits

A 1 MΩ bleed and a 350 Ω assumed switch lose 1.75 mV at 5 V. Wiper voltages stay live. During a 5 µs break parasitic discharge can notch the contour, so scope the equal-level transition. At 2.5 V ADC maximum each sector spans 400 codes. ±1% divider arms allow ±25 mV full-scale, already eight percent of one sector. Calibrate endpoints before applying 32 codes of one-sided hysteresis. A single fixed threshold could chatter.

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| First return | 1 + 1 + 2 + 1 + 4 | 9 clock | First rising edge starts LV1 |
| Lamp ceiling | 4 × 2.31 | 9.24 mA | 5.01 V across 2.178 kΩ per LED, rounded up |
| Reference load | 4 × 0.625 + 4 × 0.063 + 0.1 + 0 + 1 | 3.852 mA | Worst tracks plus inverter and 1 mA network reserve. Include continuous knobs even if driven elsewhere |
| Regulator feed | 7 + 2 × 1.13 + 0.0 + 2 | 11.26 mA | Regulator overhead, gate and local pulls, 2 mA for CREF and switching |
| Positive rail | 18.05 + 9.24 + 3.852 + 1.2 + 11.26 + 18 + 0 + 1 + 6 | 68.602 mA | Amplifiers and switches, lamps, reference load and IQ, logic, CPU input, OTA, comparators, other loads. Continuous design allowances |
| Negative rail | 18.05 + 0 + 8 | 26.05 mA | Amplifiers and switches, OTA and return allowance |

## First experiment

An ADC sector border changes a running dwell.

Set lengths 1, 2, 1, 4. Turn LEN4 to one during clock six. Also set LV1 equal to LV2.

Proposed pass condition. ENTER on 1, 2, 4, 5, 9 and WRAP on 9. Next fourth dwell lasts one tick. Both equal entries strike.

## Package audit

172 fitted instances across 97 groups. Assembly confirmation remains open on every group. Exact primary documentation remains open for 1206L016WR, BAV99,215, FNR4030S100MT, FNR4030S4R7MT, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TS-1187A-B-A-B. See the CSV for each consequence and test.

| Package | Used sections | Parked sections | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sLV1 plus wiper, minus E, drive B · 8/9/10 hands/sLV2 plus wiper, minus E, drive B · 14/13/12 hands/sLV3 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sLV4 plus wiper, minus E, drive B · 7/6/5 hands/kLEN1 unity wiper buffer · 8/9/10 hands/kLEN2 unity wiper buffer · 14/13/12 hands/kLEN3 unity wiper buffer | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/kLEN4 unity wiper buffer · 7/6/5 send/oCV plus CV, split feedback at tip and driver · 8/9/10 send/oENTER plus CV, split feedback at tip and driver · 14/13/12 send/oWRAP plus CV, split feedback at tip and driver | — | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pathmux1 | 3/1/2 LV1 through switch high on SEL1 to CV · 14/16/15 LV2 through switch high on SEL2 to CV · 11/9/10 LV3 through switch high on SEL3 to CV · 6/8/7 LV4 through switch high on SEL4 to CV | — | pathmux1VCC, pathmux1VEE |
