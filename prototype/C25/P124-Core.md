# P124-Core · Cross Stitch

**Proposal · physical hold · hardware NOT RUN**

[Detailed physical ledger](P124-Core.csv) · [Evidence and operating envelope](evidence.md) · [Interface manifest](interfaces.csv)

Drive two filters with LEFT and RIGHT and sweep X slowly. Match one column to add a pulse before the voices exchange.

Align two heights in a column by eye and listen for JOIN.

## Playing states

| Condition | Action |
| --- | --- |
| X=0 V | A on LEFT and B on RIGHT |
| X=5 V | B on LEFT and A on RIGHT |
| Clock | JOIN when &#124;A−B&#124; <100 mV nominal before exchange |

A=1 V, B=4 V, X=2.5 V. W=0.75 V, trade=1.5 V. Both tips give 2.5 V and the total stays 5 V.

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
route -- LEFT, RIGHT, JOIN (voltage) --> out
sense -- CLK (conditioned logic) --> time link3
sense -- RST (conditioned logic) --> time link3
time -- L1 (one-hot 5 V) --> hand link4
time -- L2 (one-hot 5 V) --> hand link4
time -- L3 (one-hot 5 V) --> hand link5
time -- L4 (one-hot 5 V) --> hand link5
hand -- L1…L4 (bank enables) --> route
time -- RUN (low clears latches and pulses) --> route link6
time -- WAIT (sample on falling edge) --> route link6
sense -- X (blend CV) --> route
rack -- GND (local return) --> sense link1
rack -- GND (local return) --> sense link3
rack -- GND (local return) --> sense link4
rack -- GND (local return) --> sense link5
rack -- GND (local return) --> sense link6
```

| Block | Board | Purpose | Behavior | Circuit |
| --- | --- | --- | --- | --- |
| rack | Rear | Protect rack rails | Supply logic independently of precision tracks | Keyed ±12 V, diode and PTC per leg, local 5 V linear regulator |
| time | Rear | Identify the arrival | First qualified rise reads position 1. Subsequent rises advance modulo 4. | Decoded counter, first-event inhibit and delayed aperture |
| sense | Front | Terminate incoming cables | Compare external edges and isolate modulation | Tip shunts, limit resistors and clamps, hysteresis on gates |
| hand | Front | Play the contour | Align two heights in a column by eye and listen for JOIN. | Local reference, linear faders and isolated lamp currents |
| route | Front | Trade voltage between the outputs | W=(B−A)X/10 V, trade=2W, LEFT=A+trade, RIGHT=B−trade. JOIN samples unblended equality. | Two banks, one differential multiplier, shared ×2 stage, sum and difference drivers |
| out | Front | Drive patched loads | LEFT, RIGHT, JOIN | Split feedback for voltage, local feedback for logic |

## Hands and ports

| Key | Legend | Role | Use | Range | Normal or idle | Load | Up / down or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | Advance on rise. Patched low stops. | 0–5 V rising edge | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | input | Hold high to rewind and inhibit | 0–5 V level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| sA1 | A1 | unipolar fader | Starting LEFT height in column 1 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 1 |
| sA2 | A2 | unipolar fader | Starting LEFT height in column 2 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 2 |
| sA3 | A3 | unipolar fader | Starting LEFT height in column 3 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 3 |
| sA4 | A4 | unipolar fader | Starting LEFT height in column 4 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 4 |
| sB1 | B1 | unipolar fader | Starting RIGHT height in column 1 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 1 |
| sB2 | B2 | unipolar fader | Starting RIGHT height in column 2 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 2 |
| sB3 | B3 | unipolar fader | Starting RIGHT height in column 3 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 3 |
| sB4 | B4 | unipolar fader | Starting RIGHT height in column 4 | 0–5 V up | physical, no detent | 10 kΩ linear | Lit throughout position 4 |
| iX | X | input | 0 preserves, 5 exchanges. Half travel at 2.5 V | 0–5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oJOIN | JOIN | output | Source pair differs by less than nominal 100 mV | 0 or 5 V logic | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oLEFT | LEFT | output | A plus common trade | 0–5 V | live first position | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oRIGHT | RIGHT | output | B minus common trade | 0–5 V | live first position | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Operating limits

| Condition | Proposed behavior |
| --- | --- |
| timing | First qualified rise reads position 1. Subsequent rises advance modulo 4. Accept ≤50 Hz, each level ≥1 ms. Hold RST ≥2 ms and allow 5 ms low before restart. |
| startup | Require established supplies and 500 ms quiet with RST high. Rewind before play. Rail ramps and short outages unqualified. |
| reset | Select column 1, no JOIN. Blend remains live unless held. Suppress further clock actions while high. |
| simultaneous | RST wins. Consider the last stable control at the decision. Do not hot insert a clock during a performance. |
| clipping | Respect the stated spans. Overdrive can rail the driver, invalidate thresholds and distort pulse length. No pitch or overvoltage guarantee. |
| inactive | No advance on a stopped clock. The selected analog row remains live. Only the specified level outputs may change. |
| failure | Multiplier offset affects individual endpoints even when the shared error cancels in the sum. |
| recovery | Return within range, clear RST only after supplies stabilize, then test the first two arrivals. Power cycle after a latched fault. |
| impedance | One load ≥100 kΩ, ≤500 pF per output. Sources ≤100 Ω. Gate tips 100 kΩ plus hysteresis path, analog tips 1 MΩ. |
| depth with cable | Two boards, estimate 43.3 mm to socket plus 10 mm bend, allow 53–60 mm. Confirm jack shoulder, connector engagement and ribbon bend. |

RESET combines cold start or RST with Qn wrap. The 100 kΩ × 1 µF READY ramp has a nominal 100 ms time constant. Discharge into the falling rail via the steering diode. The cross-coupled Schmitt NAND pair arms only after both raw and delayed CLK are low. Delay the rising step with 10 kΩ × 1 nF. WAIT rises for nominal 0.7 × 37.4 kΩ × 10 nF = 262 µs. Only WAIT AND VALID clocks pin 14. A D register sets SEEN on the falling WAIT edge via SAMPLE. The 10 µs VALID network prevents a first-event race. Hold Q0 on the first accepted rise, advance on the next one. Qn through a Schmitt RC resets the wheel but leaves SEEN set. Each lane requires Q and its own delayed copy. Deassert directly, assert after delay.

For each 10 µs RC, assuming thresholds between 0.25 and 0.75 of supply and ±1% R, ±5% C, rising delay spans 2.70–14.71 µs. Require <2 µs disable plus decode skew, wrap including reset within 60 µs, final bank valid by 100 µs and WAIT 200–350 µs. Verify all limits at actual temperature and rail including CD4017 drive resistance. Counter reset and the flip-flop clear must release ahead of another rise. Cold startup, short outages and coincident edges need bench testing. A transition during reset can truncate the current output.

The falling WAIT edge generates SAMPLE locally to clock the decision register and starts OPEN (100 kΩ, 10 nF, nominal 700 µs). WINDOW = OPEN AND RC-delayed OPEN. Require 0.50–0.90 ms effective pulse and stable register before opening. Validate recovery at both edges. True timer outputs are pins 13 and 5. Low RUN clears timers and state. For each falling-edge trigger drive A directly and Schmitt B through its own 10 kΩ and 1 nF from the same source. B rises only after A is high, stays high through the falling edge and returns low before reset release. Check B setup and hold, and require no event on release of clear (SCHS166F p. 2). Schmitt NAND equations use Y = NOT(A AND B). A register's unused complement stays open. Controls must be steady for 0.5 ms either side of arrival, and levers must finish bouncing ≥5 ms beforehand. Other arrivals can resolve either way. Reject a runt, double selection or extra event.

The SOIC multiplier takes B and A at differential X1/X2 and the blend voltage at Y1 relative to ground. Z is zero. Doubling its output in a noninverting stage permits a 0–5 V weight without a 10 V drive. LEFT doubles the mean of A and trade. RIGHT subtracts trade from B via B/2 on plus. Use four equal nominal 51 kΩ ratios where a difference is needed. For |trade|≤5.4 V, independent 0.1% weights can perturb each output by about 22 mV before offset. Cancellation requires the same product and matched paths. Measure both sum and individual errors. Reject excessive feedthrough even with perfect sum. The valid endpoints are input limits. Beyond them the multiplier extrapolates and can saturate, with no guaranteed sum.

For the match detector, compare (A+0.02×5)/1.02 with B/1.02, then exchange A and B. Both must pass. The 20 kΩ and 1 MΩ ratio gives 100 mV nominal with about ±2 mV ratio tolerance per bias, plus common-mode ratio mismatch, bias current and comparator offset. Capture before the weight changes can affect the output. Verify over the whole common range.

## Calculations for one instrument

| Constraint | Calculation | Result | Unit | Basis |
| --- | --- | --- | --- | --- |
| Trade error scenario | 2 × 10 V × 0.02 | 0.4 | V | Rated-rail error scale alone can exceed target. Lower supply needs measurement. |
| Positive rail | 42.1 + 2 + 20 + 6.6 + 4 + 0 | 74.7 | mA | Dual supply devices, comparators, 5 V including overhead, reference, drive and processor input |
| Negative magnitude | 42.1 + 4 | 46.1 | mA | Dual supply devices and drive |
| Hot margin | 96 − positive − 12/1.485 | 13.219 | mA | One saturated grounded short at 50 °C |

Use 6 quad packages at 6 mA each, 2 switches at 0.05 mA per package and 1 multiplier at 6 mA. Add 1 mA per comparator package to VCC. The 6.6 mA reference allowance includes 8 tracks at 5.1 V / 8 kΩ, reference overhead and bias. Reserve 4 mA per rail for signal drive. The 20 mA regulator envelope bounds dissipation by 240 mW at 12 V. Check hot current and acceptable cable load as detailed in the evidence.

## Rejection test · NOT RUN

Multiplier offset affects individual endpoints even when the shared error cancels in the sum.

Set 1 and 4 V, sweep X through 0, 2.5, 5 V. Then clock offsets of 0, 50 and 150 mV between the rows.

After 2 ms require each tip within 0.25 V of ideal and total within 60 mV of 5 V on the sweep. JOIN only at 0 and 50 mV in the second run.

## Channel audit

| Package | In service | Parked | Bypass |
| --- | --- | --- | --- |
| supply.ic | 1 logic | — | supply.ic.input, supply.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.Front.amp.1 | 1/2/3 hand/reference invert +REF to −REF, plus grounded · 7/6/5 sense/iX sense follower, local feedback · 8/9/10 out/oJOIN plus audio, unity feedback before limit · 14/13/12 out/oLEFT plus CV, split feedback at tip and driver | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 out/oRIGHT plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| wheel | 3 position 1 · 2 position 2 · 4 position 3 · 7 position 4 · 10 wrap Qn | 1 isolated · 5 isolated · 6 isolated · 9 isolated · 11 isolated | wheelBy0 |
| cross | 7/8/1/2/4/5 B / A / X / ground / ground / product | — | crossBy0, crossBy1 |
| timenand1 | 1/2/3 INV RST → /RST · 4/5/6 READY, /RST → INIT · 9/10/8 INV INIT → RUN · 12/13/11 INV WRAP → /WRAP | — | timenand1By0 |
| timenand2 | 1/2/3 RUN, /WRAP → RESET · 4/5/6 INV CLK → /CLK · 9/10/8 INV LATE → /LATE · 12/13/11 /CLK, /LATE → NOTLOW | — | timenand2By0 |
| timenand3 | 1/2/3 INV NOTLOW → LOW · 4/5/6 RUN, LOW → /SET · 9/10/8 /SET, /ARM → ARM · 12/13/11 RUN, ARM → /ARM | — | timenand3By0 |
| timenand4 | 1/2/3 INV /LATE → DELAYED · 4/5/6 ARM, DELAYED → /TICK · 9/10/8 INV /TICK → TICK · 12/13/11 INV WAIT → SAMPLE | — | timenand4By0 |
| timenand5 | 1/2/3 WAIT, VALID → /ADV · 4/5/6 INV /ADV → ADV · 9/10/8 Q0, late1 → /L1 · 12/13/11 INV /L1 → L1 | — | timenand5By0 |
| timenand6 | 1/2/3 Q1, late2 → /L2 · 4/5/6 INV /L2 → L2 · 9/10/8 Q2, late3 → /L3 · 12/13/11 INV /L3 → L3 | — | timenand6By0 |
| timenand7 | 1/2/3 Q3, late4 → /L4 · 4/5/6 INV /L4 → L4 | 9/10/8 both inputs ground, output isolated · 12/13/11 both inputs ground, output isolated | timenand7By0 |
| timeC1339541 | 13/1/2/3/14/15 WAIT / ground / TICK / RUN / WAIT CX / WAIT RXCX | 5/9/10/11/6/7 A/B/clear ground, outputs and timing open | timeC1339541By0 |
| timeC67611 | 1/2/3/4/5/6 RUN / 5V / SAMPLE / 5V / SEEN / open | 13/12/11/10/9/8 clear, D, clock ground, preset +5, Q and complement open | timeC67611By0 |
| routenand1 | 1/2/3 INV WAIT → SAMPLE · 4/5/6 OPEN, DEFER → /WINDOW · 9/10/8 INV /WINDOW → WINDOW · 12/13/11 Aok, Bok → /CLOSE | — | routenand1By0 |
| routenand2 | 1/2/3 INV /CLOSE → CLOSE · 4/5/6 MATCH, WINDOW → /JOINtip · 9/10/8 INV /JOINtip → JOINtip | 12/13/11 both inputs ground, output isolated | routenand2By0 |
| routeC1339541 | 13/1/2/3/14/15 OPEN / WAIT / OPENB / RUN / OPEN CX / OPEN RXCX | 5/9/10/11/6/7 A/B/clear ground, outputs and timing open | routeC1339541By0 |
| handC20573271 | 1/2/3 bufA1 / bufA1 / A1 · 7/6/5 bufA2 / bufA2 / A2 · 8/9/10 bufA3 / bufA3 / A3 · 14/13/12 bufA4 / bufA4 / A4 | — | handC20573271By0, handC20573271By1 |
| handC20573272 | 1/2/3 bufB1 / bufB1 / B1 · 7/6/5 bufB2 / bufB2 / B2 · 8/9/10 bufB3 / bufB3 / B3 · 14/13/12 bufB4 / bufB4 / B4 | — | handC20573272By0, handC20573272By1 |
| routemux1 | 3/1/2 AS1 / L1 / rawA · 14/16/15 AS2 / L2 / rawA · 11/9/10 AS3 / L3 / rawA · 6/8/7 AS4 / L4 / rawA | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 BS1 / L1 / rawB · 14/16/15 BS2 / L2 / rawB · 11/9/10 BS3 / L3 / rawB · 6/8/7 BS4 / L4 / rawB | — | routemux2By0, routemux2By1 |
| routeC20573271 | 1/2/3 A / A / rawA · 7/6/5 B / B / rawB · 8/9/10 trade / tradeM / tradeP · 14/13/12 LEFT / LEFTM / LEFTP | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 RIGHT / RIGHTM / RIGHTP | 7/6/5 plus ground, local unity feedback, OUT isolated · 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573272By0, routeC20573272By1 |
| routeC28697771 | 1/2/3 Aok / AM / AP · 7/6/5 Bok / BM / BP | — | routeC28697771By0 |
| routeC67611 | 1/2/3/4/5/6 RUN / CLOSE / SAMPLE / 5V / MATCH / open | 13/12/11/10/9/8 clear, D, clock ground, preset +5, Q and complement open | routeC67611By0 |

## P124-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iCLK.panel, iRST.panel, iX.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iX.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iX.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | iX.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oJOIN.panel, oLEFT.panel, oRIGHT.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oJOIN.limit, oLEFT.limit, oRIGHT.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oLEFT.sense, oRIGHT.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oLEFT.fast, oRIGHT.fast | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket | assembly, manufacturer evidence |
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
| Front | pulse charge | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | OPENR | assembly |
| Front | pulse storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | OPENC | assembly |
| Front | delayed falling-edge qualification | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | OPENArmR | assembly |
| Front | delayed falling-edge qualification | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | OPENArmC | assembly |
| Front | allow latch to resolve | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateGateR | assembly |
| Front | allow latch to resolve | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateGateC | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sA1 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sA1LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | AIso1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sA2 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sA2LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | AIso2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sA3 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sA3LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | AIso3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sA4 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sA4LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | AIso4 | assembly |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | ABleed | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sB1 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sB1LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | BIso1 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sB2 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sB2LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | BIso2 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sB3 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sB3LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | BIso3 | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sB4 | assembly, lamp |
| Front | step lamp | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | sB4LED | assembly |
| Front | overlap isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | BIso4 | assembly |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | BBleed | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | crossBy0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | crossBy1 | assembly |
| Front | cross · route | four quadrant product, 10 V scale | 2% of full scale at rated conditions, ±15 V | ±8 to ±18 V operating | Analog Devices | AD633ARZ | 8-SOIC | 505-AD633ARZ-ND | unresolved | 1 | cross | assembly, error |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | tradeP0 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | tradeM0 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | tradeM1 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | LEFTP0 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | LEFTP1 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | LEFTM0 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | LEFTM1 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | RIGHTP0 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | RIGHTP1 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | RIGHTM0 | assembly |
| Front | ratio weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | RIGHTM1 | assembly |
| Front | match window | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | APSum | assembly |
| Front | match width | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | APBias | assembly |
| Front | match window | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | AMSum | assembly |
| Front | match width | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | AMBias | assembly |
| Front | open collector pull | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | AokPull | assembly |
| Front | match window | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | BPSum | assembly |
| Front | match width | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | BPBias | assembly |
| Front | match window | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | BMSum | assembly |
| Front | match width | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | BMBias | assembly |
| Front | open collector pull | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | BokPull | assembly |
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
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeC1339541By0 | assembly |
| Rear | timeC1339541 · time | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timeC1339541 | assembly |
| Rear | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeC67611By0 | assembly |
| Rear | timeC67611 · time | dual positive edge D register | logic levels per 4.5 V table | 2–6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | standard | 1 | timeC67611 | source reviewed |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand1By0 | assembly |
| Front | routenand1 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routenand2By0 | assembly |
| Front | routenand2 · route | quad Schmitt NAND | threshold window per supply | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | routenand2 | assembly, application |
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
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC28697771By0 | assembly |
| Front | routeC28697771 · route | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | routeC28697771 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC67611By0 | assembly |
| Front | routeC67611 · route | dual positive edge D register | logic levels per 4.5 V table | 2–6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | standard | 1 | routeC67611 | source reviewed |

Proposed fitted total 191

- Separate finish · 3 × black jack nut and silver washer
- Separate finish · 3 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
