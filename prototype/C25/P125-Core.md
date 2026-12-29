# P125-Core · Footnotes

**Proposal · physical hold · hardware NOT RUN**

[Detailed physical ledger](P125-Core.csv) · [Evidence and operating envelope](evidence.md) · [Interface manifest](interfaces.csv)

Route LINE to cutoff, NOTE to bass and BACK to a hat. Raise SET5 alone to hear a long held note.

Insert one bass event without slowing the six-note melody.

## Playing states

| Condition | Action |
| --- | --- |
| Reset | LINE at 1, all memories discharged |
| Marked | MARK writes current LINE to NOTE, BACK quiet |
| Ordinary | BACK, retain memory, advance LINE |

SET5 only, V5=4 V. Clocks 5 and 11 emit MARK, ten others emit BACK. NOTE at zero before clock 5, then at 4 V.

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
rack -- 5V (supply) --> time
rack -- GND (return) --> time
hand -- buffered levels, +REF (analog) --> route
route -- LINE, NOTE, MARK, BACK (voltage) --> out
sense -- CLK (conditioned logic) --> time link3
sense -- RST (conditioned logic) --> time link3
time -- L1 (one-hot 5 V) --> hand link4
time -- L2 (one-hot 5 V) --> hand link4
time -- L3 (one-hot 5 V) --> hand link5
time -- L4 (one-hot 5 V) --> hand link5
time -- L5 (one-hot 5 V) --> hand link6
time -- L6 (one-hot 5 V) --> hand link6
hand -- L1…L6 (bank enables) --> route
time -- RUN (low clears latches and pulses) --> route link7
time -- WAIT (sample on falling edge) --> route link7
hand -- MASK (selected up contact) --> route
rack -- GND (local return) --> sense link1
rack -- GND (local return) --> sense link3
rack -- GND (local return) --> sense link4
rack -- GND (local return) --> sense link5
rack -- GND (local return) --> sense link6
rack -- GND (local return) --> sense link7
```

| Block | Board | Purpose | Behavior | Circuit |
| --- | --- | --- | --- | --- |
| rack | Rear | Protect rack rails | Supply logic independently of precision tracks | Keyed ±12 V, diode and PTC per leg, local 5 V linear regulator |
| time | Rear | Identify the arrival | First qualified rise reads position 1. Subsequent rises advance modulo 6. | Decoded counter, first-event inhibit and delayed aperture |
| sense | Front | Terminate incoming cables | Compare external edges and isolate modulation | Tip shunts, limit resistors and clamps, hysteresis on gates |
| hand | Front | Play the contour | Insert one bass event without slowing the six-note melody. | Local reference, linear faders and isolated lamp currents |
| route | Front | Write only on an underlined arrival | Selected SET determines MARK versus BACK. Keep LINE independent of the write switch. | Six-way level bank, diode mask, captured choice and two-switch memory per held output |
| out | Front | Drive patched loads | LINE, NOTE, MARK, BACK | Split feedback for voltage, local feedback for logic |

## Hands and ports

| Key | Legend | Role | Use | Range | Normal or idle | Load | Up / down or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | Advance on rise. Patched low stops. | 0–5 V rising edge | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | input | Hold high to rewind and inhibit | 0–5 V level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| sV1 | V1 | unipolar fader | Tune LINE and possible memory at 1 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 1 |
| sV2 | V2 | unipolar fader | Tune LINE and possible memory at 2 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 2 |
| sV3 | V3 | unipolar fader | Tune LINE and possible memory at 3 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 3 |
| sV4 | V4 | unipolar fader | Tune LINE and possible memory at 4 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 4 |
| sV5 | V5 | unipolar fader | Tune LINE and possible memory at 5 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 5 |
| sV6 | V6 | unipolar fader | Tune LINE and possible memory at 6 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 6 |
| tSET1 | SET1 | two-state toggle | Up underlines visit 1 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tSET2 | SET2 | two-state toggle | Up underlines visit 2 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tSET3 | SET3 | two-state toggle | Up underlines visit 3 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tSET4 | SET4 | two-state toggle | Up underlines visit 4 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tSET5 | SET5 | two-state toggle | Up underlines visit 5 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| tSET6 | SET6 | two-state toggle | Up underlines visit 6 | maintained ON–ON | OFF suggested, physical position retained | contact at signal level | ON / OFF |
| oMARK | MARK | output | Marked arrival | 0 or 5 V logic | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oBACK | BACK | output | Unmarked arrival | 0 or 5 V logic | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oLINE | LINE | output | Current live voltage | 0–5 V | live first position | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oNOTE | NOTE | output | Voltage sampled on marked visits | 0–5 V | clear to zero | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Operating limits

| Condition | Proposed behavior |
| --- | --- |
| timing | First qualified rise reads position 1. Subsequent rises advance modulo 6. Accept ≤50 Hz, each level ≥1 ms. Hold RST ≥2 ms and allow 5 ms low before restart. |
| startup | Require established supplies and 500 ms quiet with RST high. Rewind before play. Rail ramps and short outages unqualified. |
| reset | LINE at 1, all memories discharged. Suppress further clock actions while high. |
| simultaneous | RST wins. Consider the last stable control at the decision. Do not hot insert a clock during a performance. |
| clipping | Respect the stated spans. Overdrive can rail the driver, invalidate thresholds and distort pulse length. No pitch or overvoltage guarantee. |
| inactive | No advance on a stopped clock. The selected analog row remains live. Stored outputs can drift. |
| failure | Leakage or late acquisition may store a departing pitch. |
| recovery | Return within range, clear RST only after supplies stabilize, then test the first two arrivals. Power cycle after a latched fault. |
| impedance | One load ≥100 kΩ, ≤500 pF per output. Sources ≤100 Ω. Gate tips 100 kΩ plus hysteresis path, analog tips 1 MΩ. |
| depth with cable | Two boards, estimate 43.3 mm to socket plus 10 mm bend, allow 53–60 mm. Confirm jack shoulder, connector engagement and ribbon bend. |

RESET combines cold start or RST with Qn wrap. The 100 kΩ × 1 µF READY ramp has a nominal 100 ms time constant. Discharge into the falling rail via the steering diode. The cross-coupled Schmitt NAND pair arms only after both raw and delayed CLK are low. Delay the rising step with 10 kΩ × 1 nF. WAIT rises for nominal 0.7 × 37.4 kΩ × 10 nF = 262 µs. Only WAIT AND VALID clocks pin 14. A D register sets SEEN on the falling WAIT edge via SAMPLE. The 10 µs VALID network prevents a first-event race. Hold Q0 on the first accepted rise, advance on the next one. Qn through a Schmitt RC resets the wheel but leaves SEEN set. Each lane requires Q and its own delayed copy. Deassert directly, assert after delay.

For each 10 µs RC, assuming thresholds between 0.25 and 0.75 of supply and ±1% R, ±5% C, rising delay spans 2.70–14.71 µs. Require <2 µs disable plus decode skew, wrap including reset within 60 µs, final bank valid by 100 µs and WAIT 200–350 µs. Verify all limits at actual temperature and rail including CD4017 drive resistance. Counter reset and the flip-flop clear must release ahead of another rise. Cold startup, short outages and coincident edges need bench testing. A transition during reset can truncate the current output.

The falling WAIT edge generates SAMPLE locally to clock the decision register and starts OPEN (100 kΩ, 10 nF, nominal 700 µs). WINDOW = OPEN AND RC-delayed OPEN. Require 0.50–0.90 ms effective pulse and stable register before opening. Validate recovery at both edges. True timer outputs are pins 13 and 5. Low RUN clears timers and state. For each falling-edge trigger drive A directly and Schmitt B through its own 10 kΩ and 1 nF from the same source. B rises only after A is high, stays high through the falling edge and returns low before reset release. Check B setup and hold, and require no event on release of clear (SCHS166F p. 2). Schmitt NAND equations use Y = NOT(A AND B). A register's unused complement stays open. Controls must be steady for 0.5 ms either side of arrival, and levers must finish bouncing ≥5 ms beforehand. Other arrivals can resolve either way. Reject a runt, double selection or extra event.

Only the selected lane can raise the diode mask. SET connects its diode anode to the active line or ground. The 100 kΩ cathode return discharges between positions. At 100 pF stray, decay from 5 to 0.8 V takes 18.33 µs. Test dry contacts and Schmitt high after one diode drop before assuming this threshold. A registered choice drives complementary outputs. The memory tracks LINE through a resistor and analog switch while MARK is active unless the extra copy interval delays its write. A second switch discharges each memory on CLEAR. Low leakage is essential for a slow lap.

Hold two parallel 10 nF C0G capacitors at the drain, then follow locally. With a 1 kΩ series arm, 210 Ω assumed switch and high tolerances, τ≤25.62 µs. Allow ≥177 µs to settle to 0.1%. A 5.25 V step across 990 Ω peaks at 5.31 mA and 27.9 mW. A 1 pC injection step on 19 nF is 53 µV. Two off switches, board contamination and amplifier bias must total below 0.57 nA to retain 30 mV for one second. At 15 nA amplifier bias alone the error can reach 0.79 V/s. No indefinite storage or hot pitch accuracy is assumed. Verify during the longest actual pause, including temperature and humidity. A separate 1 kΩ in the reset leg gives the same settling bound. Check overlap with write at reset entry.

## Calculations for one instrument

| Constraint | Calculation | Result | Unit | Basis |
| --- | --- | --- | --- | --- |
| Minimum 0.1% acquisition | ln(1000) × (1010+210) × 21 nF | 176.98 | µs | Provisional Ron, high C and R. |
| Positive rail | 30.1 + 1 + 20 + 5.325 + 4 + 0 | 60.425 | mA | Dual supply devices, comparators, 5 V including overhead, reference, drive and processor input |
| Negative magnitude | 30.1 + 4 | 34.1 | mA | Dual supply devices and drive |
| Hot margin | 96 − positive − 12/1.485 | 27.494 | mA | One saturated grounded short at 50 °C |

Use 5 quad packages at 6 mA each, 2 switches at 0.05 mA per package and 0 multiplier at 6 mA. Add 1 mA per comparator package to VCC. The 5.325 mA reference allowance includes 6 tracks at 5.1 V / 8 kΩ, reference overhead and bias. Reserve 4 mA per rail for signal drive. The 20 mA regulator envelope bounds dissipation by 240 mW at 12 V. Check hot current and acceptable cable load as detailed in the evidence.

## Rejection test · NOT RUN

Leakage or late acquisition may store a departing pitch.

Set only SET5, V5 4 V and all other steps zero. Run two laps at 10 Hz. Stop immediately after a mark.

Require 2 MARK and 10 BACK, always exclusive. NOTE within 30 mV of 4 V after 3 ms and drift below 30 mV over a second.

## Channel audit

| Package | In service | Parked | Bypass |
| --- | --- | --- | --- |
| supply.ic | 1 logic | — | supply.ic.input, supply.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.Front.amp.1 | 1/2/3 hand/reference invert +REF to −REF, plus grounded · 7/6/5 out/oMARK plus audio, unity feedback before limit · 8/9/10 out/oBACK plus audio, unity feedback before limit · 14/13/12 out/oLINE plus CV, split feedback at tip and driver | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oNOTE plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| wheel | 3 position 1 · 2 position 2 · 4 position 3 · 7 position 4 · 10 position 5 · 1 position 6 · 5 wrap Qn | 6 isolated · 9 isolated · 11 isolated | wheelBy0 |
| timenand1 | 1/2/3 INV RST → /RST · 4/5/6 READY, /RST → INIT · 9/10/8 INV INIT → RUN · 12/13/11 INV WRAP → /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN, /WRAP → RESET · 4/5/6 INV CLK → /CLK · 9/10/8 INV LATE → /LATE · 12/13/11 /CLK, /LATE → NOTLOW | — | timenand2By0 |
| timenand3 | 1/2/3 INV NOTLOW → LOW · 4/5/6 RUN, LOW → /SET · 9/10/8 /SET, /ARM → ARM · 12/13/11 RUN, ARM → /ARM | — | timenand3By0 |
| timenand4 | 1/2/3 INV /LATE → DELAYED · 4/5/6 ARM, DELAYED → /TICK · 9/10/8 INV /TICK → TICK · 12/13/11 INV WAIT → SAMPLE | — | timenand4By0 |
| timenand5 | 1/2/3 WAIT, VALID → /ADV · 4/5/6 INV /ADV → ADV · 9/10/8 Q0, late1 → /L1 · 12/13/11 INV /L1 → L1 | — | timenand5By0 |
| timenand6 | 1/2/3 Q1, late2 → /L2 · 4/5/6 INV /L2 → L2 · 9/10/8 Q2, late3 → /L3 · 12/13/11 INV /L3 → L3 | — | timenand6By0 |
| timenand7 | 1/2/3 Q3, late4 → /L4 · 4/5/6 INV /L4 → L4 · 9/10/8 Q4, late5 → /L5 · 12/13/11 INV /L5 → L5 | — | timenand7By0 |
| timenand8 | 1/2/3 Q5, late6 → /L6 · 4/5/6 INV /L6 → L6 | 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | timenand8By0 |
| timeC1339541 | 13/1/2/3/14/15 WAIT / ground / TICK / RUN / WAIT CX / WAIT RXCX | 5/9/10/11/6/7 A/B/clear ground, outputs and timing open | timeC1339541By0 |
| timeC67611 | 1/2/3/4/5/6 RUN / 5V / SAMPLE / 5V / SEEN / open | 13/12/11/10/9/8 clear, D, clock ground, preset +5, Q and complement open | timeC67611By0 |
| routenand1 | 1/2/3 INV WAIT → SAMPLE · 4/5/6 OPEN, DEFER → /WINDOW · 9/10/8 INV /WINDOW → WINDOW · 12/13/11 INV MASK → /MASK | — | routenand1By0 |
| routenand2 | 1/2/3 INV RUN → CLEAR · 4/5/6 INV /MASK → CHOSEN · 9/10/8 YES, WINDOW → /MARKtip · 12/13/11 INV /MARKtip → MARKtip | — | routenand2By0 |
| routenand3 | 1/2/3 /YES, WINDOW → /BACKtip · 4/5/6 INV /BACKtip → BACKtip | 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | routenand3By0 |
| routeC1339541 | 13/1/2/3/14/15 OPEN / WAIT / OPENB / RUN / OPEN CX / OPEN RXCX | 5/9/10/11/6/7 A/B/clear ground, outputs and timing open | routeC1339541By0 |
| handC20573271 | 1/2/3 bufV1 / bufV1 / V1 · 7/6/5 bufV2 / bufV2 / V2 · 8/9/10 bufV3 / bufV3 / V3 · 14/13/12 bufV4 / bufV4 / V4 | — | handC20573271By0, handC20573271By1 |
| handC20573272 | 1/2/3 bufV5 / bufV5 / V5 · 7/6/5 bufV6 / bufV6 / V6 | 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | handC20573272By0, handC20573272By1 |
| routemux1 | 3/1/2 LINES1 / L1 / rawLINE · 14/16/15 LINES2 / L2 / rawLINE · 11/9/10 LINES3 / L3 / rawLINE · 6/8/7 LINES4 / L4 / rawLINE | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 LINES5 / L5 / rawLINE · 14/16/15 LINES6 / L6 / rawLINE · 11/9/10 NOTESource / MARKtip / NOTECap · 6/8/7 NOTEZero / CLEAR / NOTECap | — | routemux2By0, routemux2By1 |
| routeC20573271 | 1/2/3 LINE / LINE / rawLINE · 7/6/5 NOTE / NOTE / NOTECap | 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573271By0, routeC20573271By1 |
| routeC67611 | 1/2/3/4/5/6 RUN / CHOSEN / SAMPLE / 5V / YES / /YES | 13/12/11/10/9/8 clear, D, clock ground, preset +5, Q and complement open | routeC67611By0 |

## P125-Core · proposed population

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
| Rear | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | supply.ic.output | assembly |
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
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | oMARK.panel, oBACK.panel, oLINE.panel, oNOTE.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 4 | oMARK.limit, oBACK.limit, oLINE.limit, oNOTE.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oLINE.sense, oNOTE.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oLINE.fast, oNOTE.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 7 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 7 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.cmp.1.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | wheelBy0 | assembly |
| Rear | wheel · time | decoded decade counter | See limits at operating supply and temperature | 3–18 V | Texas Instruments | CD4017BM96 | SOIC-16 | C11349 | unresolved | 1 | wheel | assembly, application |
| Rear | cold start | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | powerOnR | assembly |
| Rear | cold start | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | powerOnC | assembly |
| Rear | restart | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | restart | assembly, application |
| Rear | reset width | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | wrapR | assembly |
| Rear | reset width | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | wrapC | assembly |
| Rear | reset priority | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | settleR | assembly |
| Rear | reset priority | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | settleC | assembly |
| Rear | pulse charge | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | WAITR | assembly |
| Rear | pulse storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | WAITC | assembly |
| Rear | first clock guard | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | seenR | assembly |
| Rear | first clock guard | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | seenC | assembly |
| Rear | break before make | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lane1R | assembly |
| Rear | break before make | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lane1C | assembly |
| Rear | break before make | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lane2R | assembly |
| Rear | break before make | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lane2C | assembly |
| Rear | break before make | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lane3R | assembly |
| Rear | break before make | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lane3C | assembly |
| Rear | break before make | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lane4R | assembly |
| Rear | break before make | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lane4C | assembly |
| Rear | break before make | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lane5R | assembly |
| Rear | break before make | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lane5C | assembly |
| Rear | break before make | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lane6R | assembly |
| Rear | break before make | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lane6C | assembly |
| Front | pulse charge | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | OPENR | assembly |
| Front | pulse storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | OPENC | assembly |
| Front | delayed falling-edge qualification | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | OPENArmR | assembly |
| Front | delayed falling-edge qualification | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | OPENArmC | assembly |
| Front | allow latch to resolve | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateGateR | assembly |
| Front | allow latch to resolve | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateGateC | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sV1LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | LINEIso1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sV2LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | LINEIso2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sV3LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | LINEIso3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sV4LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | LINEIso4 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV5 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sV5LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | LINEIso5 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV6 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sV6LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | LINEIso6 | assembly |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | LINEBleed | assembly |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSET1 | assembly, manufacturer evidence, contacts |
| Front | mask OR | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | SET1OR | assembly, application |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSET2 | assembly, manufacturer evidence, contacts |
| Front | mask OR | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | SET2OR | assembly, application |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSET3 | assembly, manufacturer evidence, contacts |
| Front | mask OR | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | SET3OR | assembly, application |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSET4 | assembly, manufacturer evidence, contacts |
| Front | mask OR | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | SET4OR | assembly, application |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSET5 | assembly, manufacturer evidence, contacts |
| Front | mask OR | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | SET5OR | assembly, application |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | tSET6 | assembly, manufacturer evidence, contacts |
| Front | mask OR | fast steering diode | VF depends on current | 100 V reverse peak, check pulsed load | Diodes Incorporated | 1N4148W-7-F | SOD-123 | C83528 | unresolved | 1 | SET6OR | assembly, application |
| Front | open contact default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | maskLoad | assembly |
| Front | hold acquisition | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | NOTELimit | assembly |
| Front | reset current limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | NOTEReset | assembly |
| Front | charge storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | NOTEa | assembly |
| Front | charge storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | NOTEb | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand1By0 | assembly |
| Rear | timenand1 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand2By0 | assembly |
| Rear | timenand2 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand3By0 | assembly |
| Rear | timenand3 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand3 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand4By0 | assembly |
| Rear | timenand4 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand4 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand5By0 | assembly |
| Rear | timenand5 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand5 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand6By0 | assembly |
| Rear | timenand6 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand6 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand7By0 | assembly |
| Rear | timenand7 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand7 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand8By0 | assembly |
| Rear | timenand8 · time | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand8 | assembly, application |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeC1339541By0 | assembly |
| Rear | timeC1339541 · time | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timeC1339541 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeC67611By0 | assembly |
| Rear | timeC67611 · time | dual positive edge D register | logic levels per 4.5 V table | 2–6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | standard | 1 | timeC67611 | source reviewed |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand1By0 | assembly |
| Front | routenand1 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand2By0 | assembly |
| Front | routenand2 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand3By0 | assembly |
| Front | routenand3 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand3 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC1339541By0 | assembly |
| Front | routeC1339541 · route | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | routeC1339541 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573271By1 | assembly |
| Front | handC20573271 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handC20573272By1 | assembly |
| Front | handC20573272 · hand | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC67611By0 | assembly |
| Front | routeC67611 · route | dual positive edge D register | logic levels per 4.5 V table | 2–6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | standard | 1 | routeC67611 | source reviewed |

Proposed fitted total 180

- Separate finish · 2 × black jack nut and silver washer
- Separate finish · 4 × red jack nut and silver washer
- Separate finish · 6 × toggle nut, washer and 1.4 mm spacer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
