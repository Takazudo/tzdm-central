# P122-Core · Bookends

**Proposal · physical hold · hardware NOT RUN**

[Detailed physical ledger](P122-Core.csv) · [Evidence and operating envelope](evidence.md) · [Interface manifest](interfaces.csv)

Listen to HEAD and TAIL as two pitches. Drop HIT3 and let MEET articulate the centre. Shorten the next phrase to remove that strike.

Change SPAN through four while playing HIT3 and keep RATE still.

## Playing states

| Condition | Action |
| --- | --- |
| Reset or first edge | Opposite endpoints at the accepted length. Only an edge fires events |
| Ordinary edge | Advance h modulo N. At h=0 commit length before decoding |
| Events | GO iff forward HIT, MEET iff indices coincide even with HIT off |

At five, (1,5) (2,4) (3,3) (4,2) (5,1). Request four on beat 3. Each next lap reads (1,4) (2,3) (3,2) (4,1).

## Signal flow

Input and output names below refer to the control table. Each connection carries its signal and domain. Numbered links identify the mated pair in the population.

```text
rack -- VCC (supply or return) --> sense link1
rack -- VEE (supply or return) --> sense link1
rack -- 5V (supply or return) --> sense link2
rack -- GND (supply or return) --> sense link2
sense -- VCC, VEE, 5V, GND (distribution) --> hand
sense -- VCC, VEE, 5V, GND (distribution) --> route
sense -- VCC, VEE, 5V, GND (distribution) --> out
rack -- VCC (supply) --> time
rack -- GND (return) --> time
hand -- buffered levels, +REF (analog) --> route
route -- HEAD, TAIL (voltage) --> out
sense -- CLK (conditioned logic) --> time link3
sense -- RST (conditioned logic) --> time link3
time -- 3V2 (clamp supply) --> sense link4
sense -- 3V2 (switch and knob rail) --> hand
time -- local square (GPIO3 to normal only) --> sense link4
hand -- RATE (0–3.2 V control voltage) --> time link5
hand -- SPAN (0–3.2 V control voltage) --> time link5
hand -- HIT1 (active low contact) --> time link6
time -- H1 (one-hot GPIO) --> hand link6
time -- T1 (one-hot GPIO) --> route link7
hand -- HIT2 (active low contact) --> time link7
time -- H2 (one-hot GPIO) --> hand link8
time -- T2 (one-hot GPIO) --> route link8
hand -- HIT3 (active low contact) --> time link9
time -- H3 (one-hot GPIO) --> hand link9
time -- T3 (one-hot GPIO) --> route link10
hand -- HIT4 (active low contact) --> time link10
time -- H4 (one-hot GPIO) --> hand link11
time -- T4 (one-hot GPIO) --> route link11
hand -- HIT5 (active low contact) --> time link12
time -- H5 (one-hot GPIO) --> hand link12
time -- T5 (one-hot GPIO) --> route link13
hand -- H1…H5 (forward gates) --> route
time -- GO (2 ms GPIO) --> out link13
time -- MEET (2 ms GPIO) --> out link14
rack -- GND (local return) --> sense link1
rack -- GND (local return) --> sense link3
rack -- GND (local return) --> sense link4
rack -- GND (local return) --> sense link5
rack -- GND (local return) --> sense link6
rack -- GND (local return) --> sense link7
rack -- GND (local return) --> sense link8
rack -- GND (local return) --> sense link9
rack -- GND (local return) --> sense link10
rack -- GND (local return) --> sense link11
rack -- GND (local return) --> sense link12
rack -- GND (local return) --> sense link13
rack -- GND (local return) --> sense link14
```

| Block | Board | Purpose | Behavior | Circuit |
| --- | --- | --- | --- | --- |
| rack | Rear | Protect rack rails | Supply logic independently of precision tracks | Keyed ±12 V, diode and PTC per leg, local 5 V linear regulator |
| time | Rear | Identify the arrival | At start or wrap commit the stable SPAN sector. Step both addresses on CLK, with independent enables. | Two phase indices with GPIO banking |
| sense | Front | Terminate incoming cables | Compare external edges and isolate modulation | Tip shunts, limit resistors and clamps, hysteresis on gates |
| hand | Front | Play the contour | Change SPAN through four while playing HIT3 and keep RATE still. | Local reference, linear faders and isolated lamp currents |
| route | Front | Read the same row from two ends | HEAD = h + 1, TAIL = 1 + ((N−1−h−offset) mod N). Compare addresses, never voltages. | Two dedicated 5:1 banks share five followers, with one return buffer per bank |
| out | Front | Drive patched loads | HEAD, TAIL | Split feedback for voltage, local feedback for logic |

## Hands and ports

| Key | Legend | Role | Use | Range | Normal or idle | Load | Up / down or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | Advance on rise. Patched low stops. | 0–5 V rising edge | internal RATE through 1 kΩ | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | input | Hold high to rewind and inhibit | 0–5 V level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| kRATE | RATE | continuous | Clockwise faster | 0.5–12 Hz | physical, no click | 100 kΩ linear | — |
| kSPAN | SPAN | continuous | Clockwise extends next lap | 3 / 4 / 5 sectors | physical, no click | 100 kΩ linear | — |
| tHIT1 | HIT1 | two-state toggle | Enable GO at 1 | maintained ON–ON | physical, off suggested | 10 kΩ to 3V2 | ON / OFF |
| tHIT2 | HIT2 | two-state toggle | Enable GO at 2 | maintained ON–ON | physical, off suggested | 10 kΩ to 3V2 | ON / OFF |
| tHIT3 | HIT3 | two-state toggle | Enable GO at 3 | maintained ON–ON | physical, off suggested | 10 kΩ to 3V2 | ON / OFF |
| tHIT4 | HIT4 | two-state toggle | Enable GO at 4 | maintained ON–ON | physical, off suggested | 10 kΩ to 3V2 | ON / OFF |
| tHIT5 | HIT5 | two-state toggle | Enable GO at 5 | maintained ON–ON | physical, off suggested | 10 kΩ to 3V2 | ON / OFF |
| sV1 | V1 | unipolar fader | Set common reading for position 1 | 0–5 V up | physical, no detent | 10 kΩ linear | HEAD position |
| sV2 | V2 | unipolar fader | Set common reading for position 2 | 0–5 V up | physical, no detent | 10 kΩ linear | HEAD position |
| sV3 | V3 | unipolar fader | Set common reading for position 3 | 0–5 V up | physical, no detent | 10 kΩ linear | HEAD position |
| sV4 | V4 | unipolar fader | Set common reading for position 4 | 0–5 V up | physical, no detent | 10 kΩ linear | HEAD position |
| sV5 | V5 | unipolar fader | Set common reading for position 5 | 0–5 V up | physical, no detent | 10 kΩ linear | HEAD position |
| oHEAD | HEAD | output | Forward live fader | 0–5 V | live first position | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oTAIL | TAIL | output | Reverse live fader | 0–5 V | last active position | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oGO | GO | output | Forward contact ON | 0 or 3.2 V logic | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oMEET | MEET | output | Identical addresses on a clock | 0 or 3.2 V logic | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Operating limits

| Condition | Proposed behavior |
| --- | --- |
| timing | At start or wrap commit the stable SPAN sector. Step both addresses on CLK, with independent enables. Accept ≤50 Hz, each level ≥1 ms. Hold RST ≥2 ms and allow 5 ms low before restart. |
| startup | Require established supplies and 500 ms quiet with RST high. Rewind before play. Rail ramps and short outages unqualified. |
| reset | Opposite endpoints at the accepted length. Only an edge fires events. Reset phase and offset, rescan controls. |
| simultaneous | RST wins. Consider the last stable control at the decision. Do not hot insert a clock during a performance. |
| clipping | Respect the stated spans. Overdrive can rail the driver, invalidate thresholds and distort pulse length. No pitch or overvoltage guarantee. |
| inactive | No advance on a stopped clock. The selected analog row remains live. Only the specified level outputs may change. |
| failure | A span transition applied before wrap could index an inactive fader. |
| recovery | Return within range, clear RST only after supplies stabilize, then test the first two arrivals. Power cycle after a latched fault. |
| impedance | One load ≥100 kΩ, ≤500 pF per output. Sources ≤100 Ω. Gate tips 100 kΩ plus hysteresis path, analog tips 1 MΩ. |
| depth with cable | Two boards, estimate 43.3 mm to socket plus 10 mm bend, allow 53–60 mm. Confirm jack shoulder, connector engagement and ribbon bend. |

Use the rack processor recipe with internal flash and no USB load. At 12 MHz crystal drive each 15 pF leg contributes 7.5 pF in series. Allow 2.5 pF stray for a 10 pF target. Verify startup and drive with the 1 kΩ series part. TPS562208 gives 0.765(1+48.7/10)=4.49 V. After isolation AP7365 targets 0.8(1+3.01/1)=3.208 V. Keep the separate filtered ADC rail, per-pin bypass and internal 1.1 V power stage. Test dropout, inrush and sequencing including GPIO clamp backfeed. RUN has a 10 kΩ pull and 1 kΩ button path. BOOT pulls QSPI_SS low through 1 kΩ during service reset. Verify internal flash through SWCLK, ground and SWDIO with a target-compatible probe and powered rack. Verify cold reset after readback. No firmware provided.

Allocate GPIO0 CLK, 1 RST, 2 optional SHIFT, 3 local square, 4–8 HIT1–5 active low, 9–13 H1–5, 14–18 T1–5, 19 GO, 20 MEET, 21 optional BACK. Bias unassigned pads internally low. Use ≥4 mA drive for H. GPIO40/41 read RATE/SPAN. With 30 kΩ maximum source, series 1.01 kΩ and 10.5 nF, τ≤326 µs. Read each at 250 Hz with an initial discard and four conversions. Budget 20 µs per pair at 500 ksample/s (48 MHz / 96), 2500 conversions/s aggregate. Nominal code 3.2/4096=0.781 mV. Normalize between measured endpoints and clamp travel. Check ADC kickback, reference droop and nine effective bits. No DAC, both contours remain analog.

At 48 MHz use 2400 cycles per 50 µs service interval. Reserve 600 for input qualification, 800 for transitions, 500 for outputs, 500 margin. DMA collects ADC frames. Require two stable edge observations, a timestamp queue of 32 × 16 bytes in 16 KiB reserved SRAM out of 520 kB, and ≤256 KiB out of 2 MB flash. Reject missing frames over 12 ms or overflow. Watchdog to cold state. A stalled high GPIO may persist until reset. Qualify switches for eight consecutive 1 ms samples. Confirm SPAN after two frames with 0.02 hysteresis on either side of 1/3 and 2/3. Commit only at wrap or reset. Free oscillator frequency = 0.5+11.5×RATE Hz at 50% duty. Feed its GPIO through the normal and use only the comparator return, so a plugged zero stops the row.

Disable the changing bank for 10 µs, then set one new gate. Require edge-to-address ≤200 µs and send 2 ms events 1 ms after the clock, with ≤50 µs jitter. Catch coincident events in a single 100 µs window. After reset request a low before rearming. Test watchdog recovery and silent boot with any RATE phase.

The comparator pull-ups alone cannot assure regulation. With CLK, RST and any SHIFT high, the loaded collectors plus CREF draw only about 0.349 mA nominal before the change. Add logicLoad across the regulator output on Rear. Keep both recipe bypass capacitors. The local processor rail and integral lamps do not load +5 V. Check all inputs at both levels during reset, startup and playback. Reject a settled rail outside 4.75–5.25 V, less than 1 mA output load, more than 12.7 mA total regulator input or a hot margin at or below zero. See the supply screen in evidence.md.

With an odd length a mirrored meeting solves 2h=N−1. An even length cannot satisfy it with zero offset. Equal voltages on different faders are irrelevant. Both banks see a separate 1 kΩ arm from the same source follower. The two sets of five switches occupy separate pairs of packages, keeping the three remaining channels of each second package grounded. HEAD alone lights the row. Duplicating a lamp indication would obscure which reader controls GO. At 3.4 V and Vf=1.6 V one H output supplies 1.82 mA plus bias. Check VIH ≥2 V at the selector. A divided gate sees a 20 kΩ upper and 30 kΩ lower plus the 4.7 kΩ pull. Nominal GPIO high = 5 × 30/54.7 = 2.74 V. Verify roughly 2.58–2.91 V at corners against pad thresholds and temperature. Check pull leakage and reset behavior.

## Calculations for one instrument

| Constraint | Calculation | Result | Unit | Basis |
| --- | --- | --- | --- | --- |
| Meet count | solutions of 2h=N−1 for N=5,4,4 | 1 | event | No offset across 13 clocks. |
| Positive rail | 30.2 + 1 + 12.7 + 4.688 + 4 + 33 | 85.588 | mA | Dual supply devices, comparators, 5 V including overhead, reference, drive and processor input |
| Negative magnitude | 30.2 + 4 | 34.2 | mA | Dual supply devices and drive |
| Hot margin | 96 − positive − 12/1.485 | 2.331 | mA | One saturated grounded short at 50 °C |
| Output load floor | 4.75/(4.7×1.02) + 4.75/(30×1.02) − 0.005 | 1.141 | mA | Fixed load plus CREF, ±2% screen, 5 µA injection allowance. No credit for gate pulls or regulator bias. |
| Output load ceiling | 5.25 × (3/(4.7×0.98) + 1/(30×0.98)) | 3.598 | mA | All collectors sinking, including the additional load resistor in the arm count. Add 9 mA bias on input only. |
| Minimum regulator input | 10.8 − 102 × 12.7/1000 | 9.5046 | V | Protected bus minimum less worst 100 Ω feed drop. |
| Regulator rise ceiling | 115 × 12 × 12.7/1000 | 17.526 | °C | SOIC D screen charging all input power to the regulator. Verify at 50 °C ambient. |

Use 5 quad packages at 6 mA each, 4 switches at 0.05 mA per package and 0 multiplier at 6 mA. Add 1 mA per comparator package to VCC. The 4.688 mA reference allowance includes 5 tracks at 5.1 V / 8 kΩ, reference overhead and bias. Reserve 4 mA per rail for signal drive. The 12.7 mA regulator envelope bounds dissipation by 152.4 mW at 12 V. Check hot current and acceptable cable load as detailed in the evidence.

## Rejection test · NOT RUN

A span transition applied before wrap could index an inactive fader.

Request four during beat 3 of five. Log both readers and triggers for 13 clocks with HIT3 off and all faders distinct.

Only beat 3 meets. No forward strike at HEAD 3. No 5 after the first lap. Voltages within 30 mV after 2 ms.

## Channel audit

| Package | In service | Parked | Bypass |
| --- | --- | --- | --- |
| supply.ic | 1 logic | — | supply.ic.input, supply.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.Front.amp.1 | 1/2/3 hand/reference invert +REF to −REF, plus grounded · 7/6/5 out/oHEAD plus CV, split feedback at tip and driver · 8/9/10 out/oTAIL plus CV, split feedback at tip and driver · 14/13/12 out/oGO plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oMEET plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| HEADBank0 | 3/1/2 HEADS1 / H1 / rawHEAD · 14/16/15 HEADS2 / H2 / rawHEAD · 11/9/10 HEADS3 / H3 / rawHEAD · 6/8/7 HEADS4 / H4 / rawHEAD | — | HEADBank0By0, HEADBank0By1 |
| HEADBank1 | 3/1/2 HEADS5 / H5 / rawHEAD | 14/16/15 S, D, SEL grounded · 11/9/10 S, D, SEL grounded · 6/8/7 S, D, SEL grounded | HEADBank1By0, HEADBank1By1 |
| TAILBank0 | 3/1/2 TAILS1 / T1 / rawTAIL · 14/16/15 TAILS2 / T2 / rawTAIL · 11/9/10 TAILS3 / T3 / rawTAIL · 6/8/7 TAILS4 / T4 / rawTAIL | — | TAILBank0By0, TAILBank0By1 |
| TAILBank1 | 3/1/2 TAILS5 / T5 / rawTAIL | 14/16/15 S, D, SEL grounded · 11/9/10 S, D, SEL grounded · 6/8/7 S, D, SEL grounded | TAILBank1By0, TAILBank1By1 |
| handC20573271 | 1/2/3 bufV1 / bufV1 / V1 · 7/6/5 bufV2 / bufV2 / V2 · 8/9/10 bufV3 / bufV3 / V3 · 14/13/12 bufV4 / bufV4 / V4 | — | handC20573271By0, handC20573271By1 |
| handC20573272 | 1/2/3 bufV5 / bufV5 / V5 | 7/6/5 plus ground, local unity feedback, OUT isolated · 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | handC20573272By0, handC20573272By1 |
| routeC20573271 | 1/2/3 HEAD / HEAD / rawHEAD · 7/6/5 TAIL / TAIL / rawTAIL | 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573271By0, routeC20573271By1 |

## P122-Core · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rear | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | bus.bus | assembly, manufacturer evidence, key |
| Rear | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | bus.VCCD, bus.VEED | assembly |
| Rear | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | bus.VCCF, bus.VEEF | assembly, manufacturer evidence |
| Rear | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | bus.VCCC, bus.VEEC | assembly |
| Rear | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | supply.filter | assembly |
| Rear | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | supply.ic | assembly |
| Rear | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | supply.ic.input | assembly |
| Rear | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 4 | supply.ic.output, cpu.buck.bulk, cpu.ldo.input, cpu.ldo.output | assembly |
| Front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | trip.top | assembly |
| Front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | trip.foot | assembly |
| Front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | trip.filter | assembly |
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | reference.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reference.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | reference.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | reference.comp | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iCLK.panel, iRST.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Rear | bus isolation | 10u 1.95A | 20% | 1.5 A RMS, 1.95 A saturation | Changjiang Microelectronics Tech | FNR4030S100MT | SMD,4x4mm | C167879 | unresolved | 1 | cpu.filter | assembly, manufacturer evidence |
| Rear | enable upper | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | cpu.en1 | assembly |
| Rear | enable lower | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | cpu.en2 | assembly |
| Rear | buck | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | cpu.buck | assembly |
| Rear | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cpu.buck.VIN | assembly |
| Rear | bootstrap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cpu.bootcap | assembly |
| Rear | buck energy | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | cpu.coil | assembly, manufacturer evidence |
| Rear | buck reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 3 | cpu.out0, cpu.out1, cpu.out2 | assembly |
| Rear | buck upper | 48.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0748K7L | 0603 | C165749 | unresolved | 1 | cpu.fb1 | assembly |
| Rear | buck lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cpu.fb2 | assembly |
| Rear | reverse feed isolation | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | cpu.isolate | assembly |
| Rear | ldo | AP7365-ADJ | 2% reference | VIN 2 to 6 V, 600 mA ceiling before thermal limits | Diodes Incorporated | AP7365-WG-7 | SOT-25 | C264087 | unresolved | 1 | cpu.ldo | assembly |
| Rear | LDO upper | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | cpu.adj1 | assembly |
| Rear | LDO lower | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | cpu.adj2 | assembly |
| Rear | ADC isolation | 10 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710RL | 0603 | C109318 | unresolved | 1 | cpu.adc | assembly |
| Rear | ADC reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 2 | cpu.adc0, cpu.adc1 | assembly |
| Rear | processor | RP2354B | See limits, no nominal passive tolerance | IOVDD 3.63 V and DVDD 1.21 V absolute maxima, ADC 0 to ADC_AVDD | Raspberry Pi | RP2354B | QFN-80-EP(10x10) | C39843328 | unresolved | 1 | cpu.processor | assembly, programming |
| Rear | local bypass | 100n 16V X7R | 10% | 16 V | YAGEO | CC0402KRX7R7BB104 | 0402 | C60474 | unresolved | 14 | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69 | assembly |
| Rear | local bypass | 4.7u 10V X5R | 20% | 10 V | Samsung Electro-Mechanics | CL05A475MP5NRNC | 0402 | C23733 | unresolved | 4 | cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 | assembly |
| Rear | core converter | 3.3u 2.4A | 20% | 2.1 A RMS, 2.4 A saturation | Abracon | AOTA-B201610S3R3-101-T | 0806 | C42411119 | unresolved | 1 | cpu.core | assembly |
| Rear | VREG isolation | 33 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-0733RL | 0402 | C138002 | unresolved | 1 | cpu.vreg | assembly |
| Rear | reference crystal | 12MHz 10pF | 30 ppm initial plus 30 ppm stability | 10 pF load, ESR ≤50 ohm, 200 uW max drive | Abracon | ABM8-272-T3 | SMD3225-4P | C20625731 | unresolved | 1 | cpu.clock | assembly |
| Rear | crystal drive | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | cpu.drive | assembly |
| Rear | crystal load | 15p 50V C0G | 5% | 50 V | YAGEO | CC0402JRNPO9BN150 | 0402 | C106997 | unresolved | 2 | cpu.XIN, cpu.XTAL | assembly |
| Rear | reset pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cpu.pull | assembly |
| Rear | button series | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 2 | cpu.RUNR, cpu.BOOTR | assembly |
| Rear | RUN service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | cpu.RUN | assembly, manufacturer evidence |
| Rear | BOOT service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | cpu.BOOT | assembly, manufacturer evidence |
| Rear | programming header | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | cpu.swd | assembly, manufacturer evidence |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 5 | HIT1.panel, HIT2.panel, HIT3.panel, HIT4.panel, HIT5.panel | assembly, manufacturer evidence, contacts |
| Front | input pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 5 | HIT1.pull, HIT2.pull, HIT3.pull, HIT4.pull, HIT5.pull | assembly |
| Front | GPIO isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 5 | HIT1.series, HIT2.series, HIT3.series, HIT4.series, HIT5.series | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | oHEAD.panel, oTAIL.panel, oGO.panel, oMEET.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 4 | oHEAD.limit, oTAIL.limit, oGO.limit, oMEET.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oHEAD.sense, oTAIL.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oHEAD.fast, oTAIL.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 14 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 14 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.cmp.1.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | normal protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | send | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iCLKFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iCLKClamp | assembly, suffix |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iRSTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iRSTClamp | assembly, suffix |
| Rear | 5 V minimum load | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | logicLoad | assembly |
| Front | boot silence | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | oscLow | assembly |
| Front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kRATE | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | RATEFeed | assembly |
| Rear | ADC acquisition | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | RATECap | assembly |
| Front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kSPAN | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | SPANFeed | assembly |
| Rear | ADC acquisition | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | SPANCap | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | H1Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | T1Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | H2Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | T2Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | H3Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | T3Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | H4Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | T4Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | H5Boot | assembly |
| Front | startup isolate | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | T5Boot | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | step lamp | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV1LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | HEADIso1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | step lamp | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV2LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | HEADIso2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | step lamp | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV3LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | HEADIso3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | step lamp | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV4LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | HEADIso4 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV5 | assembly, lamp |
| Front | step lamp | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV5LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | HEADIso5 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HEADBank0By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HEADBank0By1 | assembly |
| Front | HEADBank0 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | HEADBank0 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HEADBank1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | HEADBank1By1 | assembly |
| Front | HEADBank1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | HEADBank1 | assembly, application |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | HEADBleed | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | TAILIso1 | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | TAILIso2 | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | TAILIso3 | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | TAILIso4 | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | TAILIso5 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | TAILBank0By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | TAILBank0By1 | assembly |
| Front | TAILBank0 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | TAILBank0 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | TAILBank1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | TAILBank1By1 | assembly |
| Front | TAILBank1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | TAILBank1 | assembly, application |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | TAILBleed | assembly |
| Front | startup silence | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | GOBoot | assembly |
| Front | startup silence | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | MEETBoot | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By1 | assembly |
| Front | handC20573271 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By1 | assembly |
| Front | handC20573272 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |

Proposed fitted total 222

- Separate finish · 2 × black jack nut and silver washer
- Separate finish · 4 × red jack nut and silver washer
- Separate finish · 5 × toggle nut, washer and 1.4 mm spacer
- Separate finish · 2 × Jtung LS10125ZW D knob, line opposite flat
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
