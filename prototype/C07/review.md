# Sensitivity and rejection limits

These calculations apply to Core, A and B in each section unless a change is named. Run `python3 -B -m prototype.C07.test` from the repository root to repeat the checks in [review.py](review.py) alongside the population audit. Calculations describe the proposed circuits. All bench tests remain **NOT RUN**. Component qualification, fit and assembly remain on hold.

## P031

The old collector drove four counter clocks, a tied pair of inverter inputs and the dry switch. Even omitting the switch and wiring, six 10 pF inputs give a possible 10–90% rise of ln(9) × 4.7 kΩ × 60 pF = 620 ns. The counter allows 500 ns at 4.5 V. A low clock frequency alone cannot cure that edge.

Only one Schmitt input now sees EXT. Hold its other input high. Allow 10 pF input plus at most 20 pF for the collector, interconnect and test capacitance. The 4.7 kΩ +1% pull gives 313 ns to traverse 10–90% under this RC model. Require a monotone swing past both Schmitt thresholds. The regenerative output **fall** clocks both release registers and drives one input of each of two separate Schmitt inverters. One drives **countClock** to all four HC161s. The other drives **dryClock** only to the analog switch. DRY continues during START, and CHOP reads a registered bit.

| Node | Maximum input sum | Additional budget including probes | Check |
| --- | ---: | ---: | --- |
| fall | 2 × 10 pF HC74 + 2 × 10 pF NAND | 10 pF | 50 pF |
| countClock | 4 × 10 pF CLK | 10 pF | 50 pF |
| enable | 4 × 10 pF CLR | 10 pF | 50 pF |
| dryClock | One switch, capacitance to verify | Include all parasitics in 50 pF | No shared clock load |

At 4.5 V and 50 pF the specified −40…85 °C transition limit is 19 ns for both drivers. Use 31 ns per NAND and 44 ns for clock to Q. Allow 1 µs additional differential delay through input conditioning, recovery and skew. Even reserving both NAND delays leaves 20 − 1 − 0.062 − 0.044 = 18.894 µs for clear release before the next count after a valid low phase. Require ≥18 µs measured, both clock phases ≥18 µs at the counters, edges ≤100 ns and no extra crossings at all four receivers. Test at minimum high and low input durations separately, including START coincidence and 10 kHz. Reject if the capacitance allocations, differential delay or loaded rail limits fail. Charging three 50 pF nodes at 5.25 V and 10 kHz adds about 8 µA average, excluding internal switching and startup.

See TI [HC132 SCLS034H](https://www.ti.com/lit/ds/symlink/sn74hc132.pdf) electrical and switching tables, [HC74 SCLS094F](https://www.ti.com/lit/ds/symlink/sn74hc74.pdf) timing and switching tables and [HC161 SCLS297D](https://www.ti.com/lit/ds/symlink/sn74hc161.pdf) pp 6–7. The 4.5 V data are screening points. Verify the actual rail and load across temperature.

## P032

The original limiter acted too strongly relative to the slow rotation. At combined pitch 2 V, a 1 MΩ startup path and 10 kΩ loss path give **9.08% THD** at 342 Hz in the model below. Four series 1 MΩ resistors and 51 kΩ loss per axis reduce growth and instantaneous clipping together. At 250/s growth an initial 100 µV reaches 3 V in about 41 ms before limiting. Test real startup within 250 ms including a cold start from silence.

With p in volts, ω = 10^(−0.2(5−p)/0.66) / (51 µs). Use dX/dt = ωY + F(X) and dY/dt = −kωX + F(Y). For each buffered sixth and opposed junction pair use F(x) = [x/Rstart − sign(x) max(0, |x|/6 − Vf)/Rloss] / 1 nF. This is a piecewise-linear sensitivity model. It omits diode curvature, VCA offsets, finite bandwidth and control feedthrough. Start X at 100 µV and Y at zero. Integrate by fourth-order Runge–Kutta at 128 steps per ideal period. After 100 ms, take ten more ideal periods and resample the final full positive-crossing cycle at 256 phases. Remove DC and the fitted fundamental. THD is residual RMS divided by fundamental RMS. Phase uses the two fundamental coefficients.

| Combined V | Calculated Hz | X peak V | X / Y THD % | Phase |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 382.09 | 3.94 | 2.206 / 2.210 | 90.00° |
| 3 | 771.71 | 3.94 | 1.099 / 1.100 | 90.00° |
| 4 | 1552.52 | 3.94 | 0.547 / 0.547 | 90.00° |
| 5 | 3120.36 | 3.94 | 0.273 / 0.272 | 90.00° |

Repeat the 0.55 V, k = 1 case at (0.45 V, 0.995) and (0.65 V, 1.005). Maximum modeled distortion stays below 2.24%, but peaks span 3.23…4.65 V. Do not assume 4 V at PROD. Measure and set both multiplier inputs for B's sideband test. Retain **<5% THD** on both bases, quadrature within 5°, <1 dB imbalance and the original TURN sweep criterion, including both HALF positions after settling. A model cannot certify start, residual distortion or real junction current at the low end.

## P033

The [NOISE2 white output](https://electricdruid.net/datasheets/NOISE2Datasheet.pdf) is a fast binary sequence. A 4.7 µs pole alone preserves frequent rail excursions. The former 3.5 − 100u/499 V comparison, u = (SPARKS + S-CV)/2, put all three test points at the quiet timer ceiling. Keep this bright path for COLOR and GRAIN. Average only the detector through a buffered 20 kΩ × 10 nF pole. A takes this signal through the WHITE normal. A plugged SOURCE bypasses that averaging and still triggers internal noise.

The offset stage sums 2.5 V, 5 × 100/1000 V and 5 × 100/2000 V with inversion. The next stage restores polarity and subtracts 100u/1499 V. Thus T = 3.25 − 100u/1499 V. With the 10 kΩ input and 1 MΩ feedback at the positive comparator input, a fresh crossing needs detector voltage above 2(1.01T − 0.01Vlow) − 5. For 0.11 V low the three thresholds are 1.563, 1.226 and 0.889 V. The 4.98 V high model lowers rearm by 97.4 mV. Two Schmitt inversions clock BUSY. S-CV follows SPARKS when unplugged. A grounded plug halves the panel's range.

Use independent equiprobable bits, constant for one bit period. Solve the buffered 4.7 µs low-pass, 100 ms high-pass and detector pole by parallel exponential terms sampled at bit ends. Discard a second, then count 20 s of fresh comparator rises. No queued edges. Midpoint WIDTH and REST give a group exclusion of 105.1 ms × ln(2) + 70 µs. B adds 15.1 ms × ln(2) for mid PAIR and the second window. Each B count is one group. Include A's 1 kΩ normal into 1 MΩ. Entries are starts/s at **0 / 2.5 / 5 V**.

| Seed, rate, swing, detector RC, threshold error | Former Core | Core | A normal | B |
| --- | --- | --- | --- | --- |
| 31, 100 kHz, 5 V, 200 µs, 0 | 13.70 / 13.70 / 13.70 | 0.25 / 7.10 / 12.70 | 0.25 / 7.10 / 12.70 | 0.25 / 6.65 / 11.20 |
| 71, 98 kHz, 4.9 V, 212 µs, +15 mV | 13.70 / 13.70 / 13.70 | 0.10 / 5.05 / 12.30 | 0.10 / 5.05 / 12.30 | 0.10 / 4.70 / 10.85 |
| 107, 102 kHz, 5.1 V, 188 µs, −15 mV | 13.70 / 13.70 / 13.70 | 1.10 / 9.40 / 13.05 | 1.10 / 9.40 / 13.05 | 1.10 / 8.25 / 11.50 |

Demand a modeled increase above one group/s at each step. These are sensitivity cases, not exhaustive component corners. The 1% offset divider alone can shift T by 25 mV. Actual bit correlation, short peaks between samples, saturation recovery, AC bias and gate delay need measurement. Repeat five 60 s windows per setting on each version at midpoint timing. Reject indistinguishable rates, shortened quiet or any repeated start from a held SOURCE. With external material the rate depends on the peak distribution. At long REST the intentional ceiling falls.

## P034

A small differential error is large beside an 8 mV carrier input. TI [LM13700MX/NOPB, SNOSBW2F §6.4 and Figs 1, 2, 9](https://www.ti.com/lit/ds/symlink/lm13700.pdf) uses ±15 V, 25 °C and 500 µA unless specified, diodes open and unused buffers grounded at input and open at output. The offset row over temperature gives 0.4 mV typical and 4 mV maximum. Offset current is 0.1/0.6 µA, input resistance 26 kΩ typical and 10 kΩ minimum, gm 6.7…13 mS at that bias. Common bias drops largely cancel in the matched ≈998 Ω sources. Differential bias does not. Even the 3 mV maximum offset change for 5…500 µA cannot be carried over to these protected rails and higher operating currents.

For sensitivity, model input resistance across the differential pair. The unloaded 1/500 tap becomes 1/D, where D = 500(1 + 1996/Rin) with resistances in ohms. A differential error e shifts the other integrator's equilibrium by approximately D × e before limiting. A 0.5 mV example including 0.1 µA × 1 kΩ gives **269 mV** at 26 kΩ. Combining 4 mV and 0.6 µA gives **2.76 V** at 10 kΩ. The resulting asymmetric limiting can stop oscillation. These are scales of sensitivity, not predictions of the final mean. For instance a 0.5 mV error at 9.6 mS initially injects 4.8 µA or 4.8 V/ms into 1 nF.

Each of the four axes now has its own 20 kΩ service pot between ±REF, wiper through 499 kΩ to the 1 kΩ reference foot. Endpoints give about ±10 mV unloaded, over ±8 mV allowing 4.99 V, high injection R, low foot and 10 kΩ differential loading. This checks travel only. Verify adjustment resolution, contact stability and drift. Four tracks at 15 kΩ minimum require about 2.67 mA from each reference at 10 V total. Trim the opposite axis centre while monitoring both I and Q. Alternate trims after warmup, then cycle power and sweep both biases. Require equivalent residual ≤0.1 mV and both centres within 100 mV with sustained clean startup. Reject any setting that requires repeated service during a sweep.

With 20 kΩ alone the 4/4.2 kHz witness needs 4.195/4.900 V at typical loading and 5.803/6.588 V at 10 kΩ. The left drive stops at 5 V. Parallel each bias resistor with 100 kΩ for 16.67 kΩ effective. The witness now needs 1.846/2.433 V or 3.186/3.840 V respectively. At typical loading 3.5…5 kHz requires 0.378…4.782 V. At 10 kΩ the upper endpoint still needs 6.457 V. Reject pairs unable to reach the intended band. The 17.41 V maximum nominal bias drop at minimum resistances requests about 1.054 mA per arm. Reserve 4 × 1.1 mA on both rails for all four paths. The resulting 118.526 mA positive allowance leaves under 1.5 mA at the 50 °C hold point. Verify warm current under simultaneous loads before accepting this combination. Actual gm, effective input resistance, compression, trimming range and warm drift remain selection risks. Check the entire intended tuning range, including unison. Do not infer compliance from the example.

### Where the old carrier offset came from

The series capacitor stops the oscillator's DC. It cannot stop input current generated **after** the capacitor from flowing through the return. [AD633ARZ-R7, Rev K, table 1, p 3](https://www.analog.com/media/en/technical-documentation/data-sheets/ad633.pdf) gives 0.8 µA typical and 2.0 µA maximum X/Y/Z bias, 10 MΩ typical differential resistance, ±30 mV maximum X/Y offset and ±50 mV maximum W offset at ±15 V, 25 °C and load ≥2 kΩ. These are sensitivity inputs. Neither the bias limit nor the accuracy transfers automatically to ±11.3 V.

The old 100 kΩ returns also shared a 200 kΩ path through the spill arms. For equal bias the link carries no current. For opposite bias each node sees another 100 kΩ to the virtual midpoint. In A the ALT follower fixed the far end of the link regardless of insertion. The table gives absolute node shifts with the other X pin grounded, neglecting leakage and spill follower bias.

| Former connection | Effective return | 0.8 µA | 2 µA |
| --- | --- | ---: | ---: |
| Core and B, same sign | 100 kΩ ∥ 10 MΩ | 79.21 mV | 198.02 mV |
| Core and B, opposite signs | 100 kΩ ∥ 100 kΩ ∥ 10 MΩ | 39.80 mV | 99.50 mV |
| A, left input | 100 kΩ ∥ 200 kΩ ∥ 10 MΩ | 52.98 mV | 132.45 mV |

### Keep the bias current off the returns

Each 100 nF block now has a 51 kΩ return and one dedicated OPA4197IPWR follower. Only that noninverting input sees the return. The two spill arms and all multiplier inputs take **buffer outputs**. The right path has a second block after scaling because even a centred X signal can leave offset at the first multiplier's W output.

| Buffered node | Source before 100 nF | Destination |
| --- | --- | --- |
| leftFeed | leftI | RAW X1 and spill top |
| rightFeed | rightI in Core and B, ALT follower in A | DRIVE multiplier X1 and spill foot |
| scaledFeed | DRIVE multiplier W | RAW Y1 |

A still buffers rightI through 1 kΩ to the RIGHT normal. Plugging ALT replaces only this source. Placing the block after the jack follower treats both choices alike. Use centred ±5 V maximum carrier inputs, mute during insertion and allow 100 ms after the last change. Contact steps may overload the path briefly. Never count the unblocked internal I pins or the first multiplier W as centred feed nodes.

The [OPA4197IPWR owner facts](../../.claude/skills/component-ti-opa4197ipwr/facts.json) for [SBOS737C §6.7, pp 7–8](https://www.ti.com/lit/ds/symlink/opa4197.pdf), source `src-opa4197ipwr-ds`, give 20 pA at 25 °C and 15 nA for PW over −40…125 °C (`fact-opa4197ipwr-bias-current`), 100 µV maximum at 25 °C, ±18 V, midrail (`fact-opa4197ipwr-offset-voltage`) and 1.5 mA/channel over temperature at no load (`fact-opa4197ipwr-quiescent-current`). At the proposed rails require the following **qualification limits**, including temperature, even where the data sheet test conditions differ.

- Hold aggregate capacitor and surface leakage at each tap to 25 nA, amplifier bias to 15 nA and follower offset to 0.25 mV. With a 51.051 kΩ maximum return, (25 + 15) nA × 51.051 kΩ = 2.042 mV. Reject leakage above this assumption. Screen with both polarities of residual DC.
- Require effective closed-loop source resistance ≤10 Ω, including the path to each load. Allow 2 µA multiplier bias, 0.5 µA at 5 V across 10 MΩ, 10 V across 199.8 kΩ of spill arms and 15 nA spill bias. Screen the sum at 55 µA maximum including other leakage. This adds ≤0.550 mV. The scaled path has no spill load but uses the same bound.
- Require effective C within 90…110 nF at working voltage. With ±0.1% R and 0…10 Ω upstream source, τ spans 4.585…5.617 ms. The largest corner is below 35 Hz. At 3.5 kHz the two high-pass stages together retain ≥0.99950 of voltage before amplifier and multiplier errors. For two coincident ≤10 V steps and unity or lower interstage step gain, bound residual by 10(2 + t/τmin)exp(−t/τmax) V. At 100 ms this is below 5 µV. Clipping, a moving control, dielectric absorption and contact bounce require a fresh settling check.
- The resulting conditional bound is **2.848 mV per feed** including rounding. The spill follower adds up to 15 nA × 50.05 kΩ, 0.25 mV and 3 µA × 10 Ω, keeping its output below 3.89 mV of DC. As fault tests, applying 0.8 µA directly at the return, allowing 200 nA leakage or raising the source resistance to 200 Ω each breaks the 10 mV screen independently. Verify the original **≤10 mV mean** separately on all three feeds, with downstream loads attached. Take whole carrier cycles after settling at zero and full DRIVE, both LEAK extremes, both ALT states and both SUM loads. Repeat warm with either bias polarity. Reject if a bound fails. This checks pin voltages. Internal multiplier offset and feedthrough still require the original spectral tests.

### Tuning, current and product headroom

The average of BASE and B-CV now drives the left bias arms directly through its follower. The right noninverting input receives that drive through 100 kΩ, GAP and G-CV through separate 499 kΩ arms and TRIM through 1 MΩ. Match the minus-side conductances with 100 kΩ feedback and the other three arms grounded. The weighted average times 1 + 2 × 100/499 + 0.1 gives exactly left + 100/499 × (GAP + G-CV) + TRIM/10 nominally. Pair the 22 pF capacitors across the two 100 kΩ arms. At nominal matching the left contribution tracks and the added controls roll off near 72 kHz. Check stability and fast CV separately. All 256 resistor corners at 16 control endpoints give ≤40.37 mV error relative to the buffered left drive. With another 10 mV allowed for active error, peak drive remains below 7.56 V and each bias arm below 1.1 mA at the assumed bias drop. Recheck unison and the 5 kHz endpoint.

Two tuning sections replace five, freeing the three followers even in B. The separate reference package remains parked except for the inverter. Each variant retains eleven quad amplifiers, seventeen ICs and the 118.526/111.080 mA rail allowances. The three returns, three buffer loads and eight summer resistors draw under 0.77 mA in the screen (5 V per return, 55 µA per buffer, 10 V per summer arm at minimum R). Reserve 0.8 mA **inside** the existing 8 mA signal allowance. For sine operation allow 4 × 0.45 mA for the integrators and sustain paths, 0.4 mA for three low-pass poles, 0.55 mA for both B high-pass poles, 0.25 mA for DIFF summing, 0.6 mA for the three 100 kΩ ∥ 1 nF loads through 10 kHz and 0.6 mA for controls and normals. This totals 5 mA including isolation. Verify the remaining 3 mA covers parasitics, distortion and dynamic demand. Keep the 1.474 mA hot hold margin separate. Reject excessive simultaneous loads.

At full DRIVE the ideal RAW is 0.05XY. At measured 4 V peaks it reaches 0.8 V instantaneously, 0.4 V per sideband. A 10 mV error on a source feed contributes 2 mV of the other carrier. The same error after scaling contributes 4 mV. For a conditional ±0.2 V aggregate error per multiplication, require scaledFeed and deliberate leak within 2.2 V peak. RAW then screens at 4 × 2.2/10 + 0.2 = 1.08 V and DIFF at 1.08 × 51.051/19.8 + 2.2 × 51.051/99.9 = 3.91 V. Verify actual RAW and B SUM within ±1.25 V and DIFF within ±4.5 V including DC and feedthrough. The multiplier error budget needs verification at the actual supply. At two 5 V peaks RAW already reaches 1.25 V ideally. Reduce DRIVE if necessary and reject failure at the witness. AC blocking cannot repair a stalled oscillator or remove the intended DC product at exact unison.

## P035

With a 10 kΩ pull and a 10 kΩ + 20 kΩ divider to ground, the former open collector reached only 3.75 V high and 2.50 V at VC. Even 110 mV low would leave 73 mV at VC, about 2.2 dB unwanted attenuation. Separate direction detection from analog gain.

1. **Detect.** The 10 kΩ pull now drives one Schmitt input. Compare [LM393BIPWR, SLCS005AH §5.5](https://www.ti.com/lit/ds/symlink/lm393b.pdf) with the HC132 tables linked above. At the 4.5 V screening point even a 1.05 µA leakage allowance through 10.1 kΩ leaves 4.489 V versus 3.15 V maximum rising threshold. At 5.25 V, 9.9 kΩ draws ≤0.531 mA. The 0.55 V low limit at ≤4 mA and −1 V overdrive to 85 °C clears the 0.9 V minimum falling threshold. Neither the specified overdrive nor the tabulated 5 V comparator supply matches the slow crossing exactly. Check both levels, delay and chatter at actual common mode and supply.
2. **Regenerate.** SIGN is high in reverse. The second inversion drives forward high for positive travel. It feeds pin 18, the feedback resistor and a switch control. The [SSI2130 rev 2.4](https://www.soundsemiconductor.com/downloads/ssi2130datasheet.pdf) gives typical upper/lower thresholds 1.55/1.0 V. The [TMUX6112 SCDS383F §6.5](https://www.ti.com/lit/ds/symlink/tmux6112.pdf) needs ≥2/≤0.8 V. Require total drive ≤4 mA, loaded high ≥3.7 V and low ≤0.4 V. Verify actual input loading and same-rail sequencing. At ≤20 µA the 4.5 V logic figures improve to 4.4/0.1 V. Measure SIGN after the follower and series resistance.
3. **Set hysteresis.** For signed rate s, level = (s + REF)/2. At the transition, s ≈ 2[M + (M − forward)Rs/Rf] − REF, with M the buffered midpoint plus comparator offset. Nominal thresholds are +5 mV rising and −5 mV falling. With Rs = 1 kΩ ±0.1%, Rf = 1 MΩ ±1%, loaded logic and maximum 0.5005 sense slope, the static window remains ≥6.52 mV. The centre can shift by about 10 mV from opposing divider errors, 8.1 mV from ±4 mV comparator offset and about 1 mV allowing 0.2 mV error per follower and 50 nA bias. Allow another 1 mV for unequal output swings. These estimates start at the signed node. A 0.2 V depth multiplier error alone could move it by 392 mV. Verify one SIGN change per monotone crossing and continuous phase against the actual magnitude zero, including feedback centred and frozen negative release. Reject repeated transitions or visible dwell beyond the measured offset and delay budget.

**Reverse level.** Forward closes the reference switch. Reverse opens it, letting the 20 kΩ arm pull the tap to zero. The divider follower, 1 kΩ × 100 nF smoothing and second follower isolate the control port. With +REF ≥4.99 V, 1% resistors, switch ≤360 Ω and two assumed 0.2 mV follower errors, mute VC ≥3.264 V. With ≤10 nA total off leakage and the same follower errors, pass |VC| ≤0.602 mV. The switch table uses ±15 V for dual supply and lists 1.5 pF typical digital input capacitance. Verify both resistance and leakage at ±11.3 V and temperature. At 100 µs nominal a transition from mute retains about 0.15 mV after 1 ms. P033 uses the same reference switch with a tenfold faster envelope.

[SSI2164 rev 3.4](https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf) gives typical −33 mV/dB after warmup, +0.30 dB gain accuracy at unity and temperature-dependent slope. Screen ±0.30 dB as an assumption, plus 0.019 dB from pass VC. The ideal mute law gives about 99 dB. Neither figure guarantees residual output. For a centred 2.5 V span, FULL peak = 1.25 × 51/20 = 3.1875 V, or 3.153…3.223 V with resistor limits. REV peak = FULL × (gate feedback/input) × VCA gain × BACK/10 × (restore feedback/input). Allow 0.1% on 51 kΩ, 1% on 10/20 kΩ and BACK = 4.99…5.01 V. The resulting **2.967…3.424 V** spans the 3.19 V target before series loss. Including a ±0.2 V multiplier allowance before restoration expands it to **2.575…3.832 V**. [AD633 rev K](https://www.analog.com/media/en/technical-documentation/data-sheets/ad633.pdf) specifies accuracy at ±15 V. Actual error at ±11.3 V, triangle span, centre error and control feedthrough need tests.

For all versions set DC, BACK full, BAL centred or FREEZE tracking where present. Hold reverse, then forward, each for several periods. Require centred reverse peak within 10% of 3.19 V before the driver, and retain <100 mV forward residual after 1 ms and the 50 mV reversal-step limit. Check BACK zero separately. The multiplier allowance alone exceeds the residual target. Reject failures even when the control voltage passes.
