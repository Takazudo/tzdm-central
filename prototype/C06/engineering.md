# Tone sources · component decisions

**27 December 2026 · calculated proposals · physical hold.** Tests on hardware, listening tests, assembly qualification and measurements are **NOT RUN**. No PCB, procurement, firmware, commercial availability or width conclusion follows. Each report links its own populated groups. Read its CSV for the individual node functions, pin assignments, voltage screens and source records behind each part. The same population serves both panels.

## P026

**Can two resets preserve their place in a two-cycle phrase?** Use the [common pitch engine](#pitch-engine) with one timing saw and two independent triangles. The root collector rises when the saw falls below VCC/3. At 110 Hz, one wrap takes 9.091 ms. At 350 Hz, even half a period is 1.43 ms. A 10 kΩ and 1 nF Schmitt delay puts the strobe behind the D outputs. Require 3…20 µs to the delayed rise, then a 15…40 µs strobe. The 37.4 kΩ and 1 nF pair predicts 26.2 µs at K = 0.70. Verify K, loading and the first rising edge after clear. Qualify the comparator before clocking either the steering registers or the delay. See [arming](#arming).

| State at Beat | Destination after edge | State on next Beat |
|---|---|---|
| Even low | A | Even high, select B |
| Even high | B | Even low, select A |
| ALL sampled | Both, same instant | Toggle Even anyway |
| A version, sampled SKIP high following low | Neither | Toggle Even and remember high |

ALL and SKIP enter separate D registers. SkipLast takes the previous SkipNow. A high already seen passes subsequent assignments. A short event entirely between samples is missed. Require stable inputs at least 5 µs either side of Beat and low for a sampled edge before re-arming. Use the phase register even during a skipped event. Gating its clock would repeat the wrong destination.

A 2 V ratio command adds 10 µA through 200 kΩ and nominally doubles a slave. A-CV and B-CV enter separate equal legs. At 110 Hz use 2 V and 4 V to request 220 and 440 Hz before sync. In ALT each restarts every 18.18 ms. [Blend](#gain-cells) then mixes the two. In B, two spare gain cells take opposite centred triangles, each into 51 kΩ with 51 kΩ current recovery. CROSS sets both loss commands to 0.51(5 − CROSS) V. At full scale the 1 MΩ legs put ±1.88 µA into opposite pin-13 inputs against 9.42 µA nominal bias. With 10% amplitude error, 1.04 gain and opposite 1% resistors the ratio grows to 23.4%. Check at temperature. Require at least 75% of undisturbed bias on the negative swing.

## Arming

P026, P027 and P028 each have one explicit low-before-rise memory. The [TI CD74HC221](https://www.ti.com/lit/ds/symlink/cd74hc221.pdf) SCHS166F, October 2003, index 1 printed p. 2, truth table and reset sequence, allows a pulse on release with A low if B was low then high during reset. Masking the output after that pulse could leave the odd divider one cycle ahead. Keep B itself low.

| Condition | Armed and trigger | Result |
|---|---|---|
| RUN low | Clear Armed and one-shot. Ready discharges. | Clear steering and packet history. B low for either raw input. |
| RUN rises, raw already high or goes high during recovery | Ready rises after a second 10 kΩ, 1 nF Schmitt delay. The idle clock stays low. | No launch, even if an earlier delay was high. |
| Ready high and raw low in either arrival order | Rising Ready AND NOT raw clocks a one into Armed. | B remains low. Subsequent idle edges just reload one. |
| Next rise | Armed AND raw yields Beat for P026/P027 or FreshReset for P028. | Beat clocks the duet directly. Beat AND delayed Beat drives the duet or packet timer. FreshReset drives the scanner timer directly. |
| RUN falls during any state | Asynchronously clear history. Discard the truncated event. | Discharge fully before judging the next sequence. |

Raw means the squared wrap RawBeat or the conditioned RESET level. The time spent waiting for a low can be indefinite for an external gate. In P028 the saw runs throughout. A held RESET cannot launch until released low and raised again. For P026/P027 use a root period long enough for the late node to discharge every cycle. Require RUN low for at least 100 µs at valid logic levels for the 10 µs nodes, plus a full power-on reset discharge between trials. The RC is no brownout supervisor. Screen Ready at 3…20 µs after RUN and demand a 50 µs low interval following Ready for a qualified first edge. Probe recovery, runt clocks and metastability separately by sweeping a rise through Ready. Conclusions about clean edges exclude this aperture, fast rail recycling and unstable contacts. Each added gate and D package has its own bypass. Even charging both 1 nF delay nodes at 350 Hz and 5.25 V would draw 3.7 µA average by CVf, within the 2 mA dynamic planning allowance. Verify total HC switching and transients separately.

## P027

**Can the formant move while packet times remain fixed?** Add a 499 kΩ reference leg to the [carrier](#pitch-engine) for about one octave, then sum VOWEL and V-CV through separate 200 kΩ legs. At BASE 55 Hz and VOWEL 2 V, target 220 Hz unloaded. Start every accepted timing wrap with the same [arming and delay](#arming) as P026. Hold the gain command off until Seen clocks high on the first falling Clear via its complement. Check off-bias settling during power-up. The 100 kΩ and 10 nF monostable predicts 0.70 ms. It ignores triggers while busy. The intended maximum BASE is 350 Hz, leaving 2.16 ms after clear. The packet can truncate earlier than the knob suggests.

| Phase | Age and carrier | Gain |
|---|---|---|
| Clear | Synchronize carrier and discharge 100 nF through 1 kΩ and TMUX | Route 2.5 V to loss filter |
| BeforeEnd and enabled | Charge through 100 kΩ toward +REF | Route max(0, ATTACK/2 − Age) |
| End, or even packet in ODD | Age keeps charging | Route 2.5 V |
| Another wrap before end | Cancel remainder and discharge again | Repeat clear |

With a 350 Ω switch allowance and 105 nF maximum, five time constants need 0.71 ms. Even at nominal clear width allow about 35 mV residual from 5 V, plus about 67 mV from the still-connected charge resistor. Sweep 0.55…0.85 ms clear explicitly. For initial voltage V0, age = 5 − (5 − V0) exp(−t/10 ms). The threshold is (LENGTH/51 + L-CV/200 + 5/499) / (1/51 + 1/200 + 1/499 + 1/100), using kΩ. At half travel with grounded CV this gives 1.613 V and about 3.90 ms from zero. At ATTACK 5 V, zero loss takes 6.93 ms. Thus a short packet can deliberately stay quiet. The command switches have individual 10 kΩ isolation to limit overlap and drive 10 nF. Approximately seven 0.1 ms constants are available before reopening. The 1 MΩ return to Off leaves about 25 mV loss at the loud end. Expect around 0.92 nominal gain there. Check the precision diode follower for saturation recovery and audio leakage.

A opens the normal after a separate 1.5 kΩ resistor. A zero plug never means “use the carrier”. The carrier still runs to avoid a restart delay on unplugging. With a plugged source, 51 kΩ in and 51 kΩ feedback, the current receiver inverts per [SSI2164](https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf) Rev 3.4, index 3 printed p. 4. With 25 mV residual loss, settled BURST/INSERT ≈ −10^(−0.025/0.66) × 100/101.5 = −0.903 V/V into 100 kΩ. A +4 V crest therefore produces about −3.61 V. Check sign and absolute gain separately, well away from the opening and closing edges.

In B reset clears Phase, Thin and Seen. The first accepted Clear toggles Phase high and samples ODD. At its end Seen permits playback. The second Clear toggles Phase low. Repeat this sequence after a late release with the wrap high. No partial packet is eligible during startup. Keep ODD settled for 50 ms before the first test wrap. Both change during the gain blank. Phase high permits launch even in ODD, Phase low requires ALL. The monostable resets the **ramp**, so the contour can restart before it finishes without relying on a retriggerable 221.

## P028

**Can a single raised height stay in its own interval?** The [saw](#pitch-engine) drives a half-level follower. Five open collectors compare it against a six-section 100 kΩ string driven from buffered VCC/3. Each output sinks when its threshold is passed. At 11.3 V the intervals are 628 mV. A ±0.1% string mismatch gives about 1.9 mV centre error. Even 50 nA input bias acting through 150 kΩ produces 7.5 mV per isolated middle tap. Sum all loading before calibration. A 5% span error can shift the last boundary by about a quarter-slot, so measuring the raw span takes priority over resistor grading.

| Boundaries passed | Active highest input | A2 A1 A0 before inversion | Address | Height |
|---|---|---|---|---|
| 0 | 0 tied low | 111 | 000 | H1 |
| 1 | 1 | 110 | 001 | H2 |
| 2 | 2 | 101 | 010 | H3 |
| 3 | 3 | 100 | 011 | H4 |
| 4 | 4 | 011 | 100 | H5 |
| 5 | 5 | 010 | 101 | H6 |

Use Schmitt inversion after the encoder. Tie its enable low, 6 and 7 high. Ground spare 4051 throws. At 5.005 V, worst divider fraction 100.1/(100.1 + 9.9) gives 4.56 V, inside an assumed 4.75 V minimum logic supply. Disable operation on rail loss. The [Nexperia PW order row](https://www.nexperia.com/chemical-content/74HC4051PW.html) maps 74HC4051PW,118 to 935187480118, TSSOP16 SOT403-1. The [primary sheet](https://assets.nexperia.com/documents/data-sheet/74HC_HCT4051.pdf), Rev. 12, 21 March 2024, indices 1 and 3–7 printed pp. 2 and 4–8, gives common 3, enable 6 low, VEE 7 grounded, selects 11/10/9, Y0…Y7 at 13/14/15/12/1/5/2/4. At 4.5 V, VEE zero and 1 mA, peak ON resistance maxima are 180 Ω at 25 °C, 225 Ω through 85 °C and 270 Ω through 125 °C. Use 270 Ω as a screen. At the high resistor corner 10.1 kΩ parallel 100.1 kΩ is 9.18 kΩ. With an assumed 50 pF, ln(1000) × 9.45 kΩ × 50 pF gives 3.27 µs to 0.1%. Add comparator and logic delays. A preliminary 8 µs total occupies 1.7% of a 476 µs slot at 350 Hz. Inspect even short wrong-code spikes at 011 → 100. A static truth table cannot bound them. Check the actual load, switch resistance, charge injection and timing at minimum supply. The stated 1 mA condition differs from this buffered readout.

A selects half-saw or full triangle with isolated 10 kΩ paths. A 1 MΩ bleed adds approximately 1% loss. One end plateau crosses the triangle peak and another spans the wrap. The four inner plateaux each occur twice. RAMP stays a centred **inverted** copy of the forward saw, with the step up marking wrap. RESET triggers the shaped hard input on a positive transition after [arming](#arming). Characterize how soon the full amplitude returns after a partial cycle.

B has an independent five-comparator MARK encoder. Its reference spans 0…5 V. Each positive input sees 10 kΩ from MARK and 1 MΩ from its own collector. The approximate rising boundary is 1.01 times the tap, the falling one 50 mV below it. Invert to active low. Three XNORs and an AND select WRITE only on exact equality. Each bit uses the four-NAND XOR identity and one inversion. Apply the same height divider to WRITE. Replace **after** the scanner with two isolated TMUX paths so an out-of-contract negative WRITE never directly reaches the 4051. A 1 MΩ bleed makes a gap between throws defined at DC. Probe the gap and boundary chatter separately.

For all three, 1 µF and 100 kΩ reject DC at a nominal 1.59 Hz. A bias-reduced 0.5 µF doubles it. The front 1 kΩ plus 0…100 kΩ EDGE rheostat and 10 nF give about 15.9 kHz down to 158 Hz. At +20% track and +5% capacitor the low corner falls to 125 Hz. Only equal **effective** heights give a constant scanner stream. In B set H1…H6 to 2.5 V and MARK to sector four. Empty WRITE substitutes 0 V every cycle. Assuming equal throws with 350 Ω on resistance, the other five slots at Merged each measure approximately 2.5 × 100/110 × 1000/1010.35 = 2.249 V before DC removal. Relative to their six-slot mean the ideal deviations are +0.375 V and −1.875 V in the selected slot. This is periodic even with six identical panel settings. Patch 2.5 V at WRITE for the constant control case. Inspect Merged first, then residual ripple, switching spikes, actual slot lengths, high-pass droop and EDGE attenuation separately. A 22 pF compensation capacitor elsewhere is no substitute for this reconstruction pole.

## P029

**Can the harmonic follow a clean note without locking to its partials?** Bias AUDIO through two equal 100 kΩ arms to +REF and compare to its buffered half. A 1 MΩ feedback path gives about ±0.25 V referred hysteresis at a 5 V collector swing. Smaller signals may never trigger. Use a ±2 V sine initially. Pin 14 sees positive edges. A 5 V CD4046B runs with R1 = 51 kΩ and C1 = 10 nF, R2 open. Pin 13 sources when the reference leads and sinks when feedback leads. The high-impedance interval holds charge. Comparator I is idle.

| Divider Q1 Q0 | ×2 successor | ×3 successor |
|---|---|---|
| 00 | 01 | 01 |
| 01 | 00 | 10 |
| 10 or 11 | 00 | 00 |

Q0 supplies one rising feedback edge per two or three clocks. At 110 Hz, period 9.09 ms requires TRACK periods 4.55 ms or 3.03 ms. Logic delay at hundreds of hertz is a small fraction of a period. A switch near the clock may add one cycle of uncertainty. Test for recovery through 00. The [TI curves](https://www.ti.com/lit/ds/symlink/cd4046b.pdf) in Fig. 4 suggest a mid-control frequency of several hundred hertz. A first-order 0.3/(R1 C1) estimate gives 588 Hz. The plotted ±30% part variation at 5 V dwarfs the timing tolerance. Sweep 0.1…4.5 V and check 110…495 Hz coverage on each candidate before closing the loop. This estimate does not predict lock.

GLIDE and G-CV sum with +REF through three equal 100 kΩ arms. Thresholds 2 and 3 V switch out successive 100 kΩ legs below summed commands of 1 and 4 V. The same continuous GLIDE stroke still slows the chase, with G-CV moving both transitions. This conditional proposal quantizes the filter response to three regions, with no detents or implied continuous timing law. The minimum 20 kΩ is never shorted. With 100 nF in series with another 20 kΩ to ground and 1 nF across the branch, the dominant driven times are roughly 4, 14 and 24 ms. The zero is near 80 Hz. The smaller capacitor limits fast steps. Initial charge current is bounded by 5/19.8k = 253 µA. Check hunting and chatter at the two region boundaries. Measure lock time separately from filter time. Reject if increasing the gesture fails to slow the audible chase, produces chatter or loses capture. Region order, capture and dwell remain unqualified.

The active follower drives the top of RANGE. Its lower end sees CENTER. For normalized range r the pin-9 request is about 0.909[(1 − r) CENTER + r LoopReturn]. A 10 kΩ/100 kΩ divider and BAT54S limit the input. Full range gives the widest correction while sacrificing centre influence. At zero, CENTER sets free tuning. ERROR is 2.5 − LoopReturn in volts. TRACK is 2.5 minus the CMOS output voltage. Split the square before any shaping.

A holds the interpolated value upstream of the divider. A 1 kΩ leg, switch and 100 nF C0G store need about 0.98 ms to settle within 0.1% at 350 Ω assumed switch resistance. At 1 pC, a 95 nF minimum gives 10.5 µV. At 5 V and 5 GΩ the capacitor alone may use 1 nA of a 1.9 nA room budget. Warm leakage, switch charge and surface contamination are open. Reject any pause specification until measured at temperature. A held voltage cannot freeze the phase detector behind it.

| During a rest with continuing feedback | RANGE zero | RANGE full | ERROR at either stop |
|---|---|---|---|
| Core, B or A with HOLD low | 0.909 CENTER at pin 9 | 0.909 LoopReturn falls | Positive toward +2.5 V internally |
| A with HOLD high | Keep the sampled centre if acquired here | Keep the last acquired correction if acquired here | Still live toward +2.5 V |
| A under STOP | Acquisition forced, follow CENTER | Acquisition forced, filter pulled toward Middle | Near zero once parked, subject to detector state |

With AUDIO edges missing and divided feedback continuing, comparator II sinks. A drop in LoopReturn from 3.5 V to near zero moves ERROR from −1 V to about +2.5 V, or +2.46 V into 100 kΩ. Changing RANGE under HOLD changes the value waiting at acquisition, while the store remains isolated. At CENTER 2 V and full-range acquisition at 3.5 V, expect approximately 1.82 and 3.18 V respectively at pin 9. Check both release steps and drift separately. If feedback also stops, detector history and leakage matter. No exact endpoint, rest pitch or hold time is guaranteed.

**B keeps TRACK direct.** The monitor and clean voice retain 2.5 V minus TrackLogic, about +2.5 V and −2.25…−2.75 V for rail-to-rail logic. A separate reference does not cancel actual logic mean. Direct coupling to a −10 DC gain integrator at 495 Hz and 50% duty would leave the weaker signed excursion at 5 × Vlogic × tanh[1/(4f × 0.01)] − 10 abs(2.5 − Vlogic/2). At 4.75, 4.85, 5.15 and 5.25 V that gives −0.052, 0.474, 0.549 and 0.075 V. All miss at least one ±0.65 V trial knee.

Insert one nonpolar 10 µF X5R **only** between TRACK and the 10 kΩ Slope input. The summing resistor returns the coupled side to virtual ground. The mean blocked at the capacitor is 2.5 − VOL − D(VOH − VOL) for logic high fraction D. This removes the reference error and the steady duty offset. Keep the 100 kΩ feedback with 100 nF and 22 pF in parallel. For period T and swing V = VOH − VOL including TRACK gain, set a = Rin Cin and b = Rf Cf. For each time constant τ, define H(τ) = [1 − exp(−DT/τ)]/[1 − exp(−T/τ)] and L(τ) = H(τ) exp[−(1−D)T/τ]. The periodic Slope at each transition is V(Rf/Rin) a/(a−b) × [X(b) − X(a)] for X = H then L. The two inversions give a positive excursion at the end of logic high.

| Hz | Nominal peak at 5 V and 50% duty | Smallest signed reach in grid | Largest magnitude in grid |
|---|---|---|---|
| 110 | 5.57 V | 4.23 V | 6.27 V |
| 220 | 2.83 V | 2.18 V | 3.16 V |
| 330 | 1.89 V | 1.47 V | 2.11 V |
| 495 | 1.26 V | 0.98 V | 1.41 V |

[Arithmetic grid](revision_tests.py) uses logic rails 4.75, 4.85, 5, 5.15 and 5.25 V, total logic swing loss 0 or 0.4 V, duty 40…60% in 5-point steps, TRACK gain 0.998…1.0021, Rin ±1%, Rf ±0.1%, feedback capacitors ±5% and effective coupling 4.7…12 µF. These are screening assumptions. Verify actual duty, loading, capacitance under bias, dielectric absorption, leakage and offsets. Allow another 50 mV output error initially, including up to 10 mV from 100 nA through 100 kΩ. This leaves about 0.28 V above the trial knee and 3.67 V to a ±10 V rail at the large end. Check headroom downstream with simultaneous dry input. The slowest coupling time is 121.2 ms. A 5 V mean step times ten attenuated for 1 s leaves about 13 mV in the simple high-pass estimate. Initial saturation, rail loss, stalled clocks, duty jumps and real recovery need separate tests. Judge the grid only after steady operation.

A 10 kΩ limit and opposing BAV99 junctions load the slope. A second inverter gives Bent = Slope − (100/51) Limited. Central slope is about −0.96, outer slope approaches +1. Sweep diode current and temperature. Two SSI sections add g(Bent − TRACK) to TRACK before blend. Simply limiting the square would not give a returning slope.

## P030

**Can the neighbours change rate without taking control of the integrator?** Use a 100 nF C0G integrator per voice with an OTA current directed by its own Schmitt comparator. Mid follows half the local logic rail. Shift = Mid − triangle. Threshold = (Mid + Q)/2 nominally. Each comparator's 10 kΩ pull sees two paths back to Mid, (100 + 100) parallel (100 + 10) = 70.97 kΩ. With 5 V logic and Mid 2.5 V this gives QH = 2.5 + 2.5 × 70.97/80.97 = 4.691 V. Assume QL = 0.2 V. Thresholds are 3.596 and 1.350 V. The rising triangle reaches +1.150 V at the low threshold, switching Q high. Positive OTA current then drives the inverting ramp down to −1.096 V. Differential drive (Q − Mid)/11 is +199 or −209 mV. Leave linearizing diodes and optional buffers unused.

The resistor grid uses 4.75 and 5.25 V, 0…0.4 V low, Mid ratio 0.4995…0.5005, 100 kΩ ±0.1% and 10 kΩ ±1%. QH spans 4.453…4.930 V. Upper and lower threshold ranges are 3.412…3.780 and 1.185…1.515 V. Traversal spans 2.024…2.468 V rounded outward. Worst low sink is below 0.568 mA including the Mid network. The additional low current from Mid is in the analog network allowance. Drive magnitudes exceed 177 mV in this grid. Check actual OTA input current, steering efficiency, offsets, Mid drive, Shift resistor mismatch and release delay. The grid assumes unloaded comparator and differential inputs and ideal Shift.

| Path | LINE | LOOP | Special condition |
|---|---|---|---|
| A → B | Active | Active | Independent of return |
| B → C | Active | Active | B version reverses only this source in NEG |
| C → A | Grounded | Active | A version substitutes BREAK when patched |

Bias commands are A + 0.2004 A-CV, B + 0.2004 SKEW and C − 0.2004 SKEW, in volts. Set Iabc ≈ (command + 11.3 − 1.4)/200 kΩ. At centre the result is 62 µA. At minimum bias with negative skew allow 44.5 µA nominal. Each loop takes two traversals of 2.2456 V. With full steering, 62 µA/(2 × 2.2456 V × 100 nF) gives 138 Hz. A 5% timing tolerance alone gives about 131…146 Hz at nominal centre. Equal dial positions need not agree. The chip pair shares one package across two oscillators. Park the fourth OTA with zero bias. Independent calibration is by ear.

Set Loss = 0.51(5 − PULL − 0.2004 TUG) V with a 10 kΩ isolator, clamp and follower. At +1 V TUG and maximum PULL allow −0.102 V, approximately 1.43 gain. With PULL down and TUG centred the nominal 2.55 V command attenuates by 77 dB. Internal triangles inject about 5.75 µA peak at unity through 200 kΩ before switch losses. At the grid's 1.316 V peak allowance even 1.43 × 1.04 gain gives about 9.89 µA through 198 kΩ. Compare with 0.95 × (10 − 1.6 − 1.03)/202 kΩ = 34.7 µA for a weak skewed voice.

**A fails the proposed 20% reserve screen under degraded supply.** For a plugged BREAK let Ri be the series isolator plus switch resistance, R the cell input and Z the return bleed. Current is g × BREAK/(R + Ri + R Ri/Z). With nominal resistors, zero switch resistance and 1.43 gain, ±5 V gives 33.73 µA. Minimum A and −1 V A-CV give (11.3 − 1.4 − 0.2004)/200 kΩ = 48.50 µA restoring, about 30.5% remaining. With 198, 9.9 and 990 kΩ respectively for R, Ri and Z, 4% extra gain gives 35.43 µA. At 10 V rail magnitude, 1.6 V bias drop, −0.205 V command and 95% transfer the 202 kΩ leg restores only 38.54 µA. Reserve = 1 − injection/restore = 8.1%. These are illustrative stresses, without offset, temperature law or current-transfer guarantees. At that restore and gain the 20% target would need BREAK below about 4.35 V peak. Retain the ±5 V test and physical hold. Measure both reversal slopes through temperature before accepting a range or changing return attenuation. Do not promise capture or a particular phase. Two 10 kΩ isolation resistors in B limit changeover current. The linearized triangle sum is −0.374 times each input. COLOR uses the EDGE law only on this sum. Check that no voice changes period when SUM is shorted.

## Pitch engine

P026–P028 adapt the [_pitch, _vco and _power sections](https://github.com/Takazudo/tzdm-osc/blob/2e0950b3a1c04dd80961a5caf01032ab18595d7f/hardware/shared/gen/spec.py) for fixed audio range. Keep the scale, temperature, high-frequency and base adjustments on each physical core. The CSV assigns each internal trim separately. Use a current-limited fixture and external probes in a future qualification. Verify N5 before installing an oscillator. Adjust RZ toward the Scale 2 current, set base around 27 Hz, trim 1 V/octave over two octaves, then minimize high-end residual and repeat warm. The owner uses 5.76 kΩ where ALFA suggests 5.72 kΩ. This changes nominal current by 0.7%. Verify that RZ = 24…34 kΩ and RS = 1.5…2 kΩ span the actual part, including ±25% trim travel. No guaranteed pitch follows from these values.

The [AS3340AD sheet](https://www.alfatriode.lv/eng/sc/AS3340.pdf), 2020 v.7 indices 0–3, printed 1–4, shows virtual grounds, 1 nF timing, sync polarities and the +15 V characteristic table. With 100 kΩ giving 10 µA per octave, target f = f0 × 2^(PITCH + FREQ/2 + TUNE/24.9). The maximum at 27 Hz is about 351 Hz. Limit test patches to 350 Hz by trimming FREQ. A −0.201 octave excursion goes below 27 Hz. Typical saw and triangle spans are projected as 2VCC/3 and VCC/3. At 11.3 V these are 7.53 and 3.77 V. Subtract the signal from half its span in the monitor amplifier. The triangle drives 100 kΩ directly. Even 150 Ω source impedance loses 0.15%. Neither amplitude nor supply current at these new conditions follows directly from the +15 V curves. Verify a stable measured VCC ≥10 V at hot load.

Hard sync uses a positive strobe, 1.5 kΩ charge limit and one BAV99 junction feeding 1 nF with a 100 kΩ drain. A follower then drives 15 kΩ and 1 nF in series to pin 6. For a 4.3 V peak and 6.3 kΩ typical input, the initial excursion is about 1.27 V relative to internal bias. Its series RC is 21.3 µs. A slow 100 µs release seeks to avoid a negative retrigger. The maker shows both polarities, without a threshold guarantee for this shape. Require a single phase change, including the long packet-clear case. Check master pitch at full slave load before assuming isolation.

## Gain cells

The [SSI2164S-TU](https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf), Rev 3.4 pp. 2–5, uses open MODE for class AB. For each used input retain the 499 Ω and 560 pF series branch to ground from [mix4 cell_input](https://github.com/Takazudo/tzdm-mix4/blob/a24906b5b331c93e070d04627c90f950235e4f4f/hardware/shared/gen/spec.py). At 5 V into 51 kΩ the signal is 98 µA peak. Return current into a virtual ground. Use 22 pF feedback compensation with 51 kΩ, nominal pole 142 kHz. Verify stability with the selected amplifier. Ground idle cell terminals. No V2164 substitution or associated rail-loss qualification is assumed.

Use g = 10^(−VC/0.66 V) as a typical transfer estimate. In the blend, two diode followers produce positive portions of BLEND − 2.5 and its negative. One side remains at unity as the other fades. Both reach unity at the middle. Current summation gives −0.51 times the weighted sum. This preserves centre loudness for correlated equal inputs. Uncorrelated inputs and opposing phases will sound different. Unlike the mix4 servo this law concentrates the overlap near the middle. Check that a player can find the balance point. Reject unstable diode recovery, unequal level at centre or excessive control feedthrough.

## Common interface, stress and service

Two board roles share a stack. The front owns the precision reference, controls and isolated outputs. The engine keeps the logic, high-impedance timing nodes and negative regulator where required. Use the listed mate pairs in contact order. Keep GND common with short returns. Measure the drop between reference and pitch sum with all lamps moving. The initial 10 mm shoulder, 12 mm posts and keyed cable suggest about 53 mm total plugged depth. Keep 5 mm provisional allowance. An 11.70 mm nominal mate stack may foul on tolerance. Confirm wipe and cable bend. No fit or part density claim is made.

Use the [common candidate evidence](../circuit-tools/research.md) and [owner register](../circuit-tools/candidates.json) for power, protection and interfaces. The shrouded 10-pin supply, SS14 and 1206L016WR on each polarity precede 10 µF reservoirs. The PTC 96 mA screen is 80% of a provisional 120 mA hold at 50 °C. The exact primary remains open. Verify resistance, both rail sequences and inrush before proceeding. At 20 mA logic feed, 100 Ω loses 2 V. With 11.3 V protected, 9.3 V remains. At 115 °C/W the 240 mW conservative regulator allowance adds 27.6 °C. The [negative regulator](https://www.ti.com/lit/ds/symlink/mc79l.pdf) SLVS011D pp. 1–3 rates −4.75…−5.25 V under 1…40 mA and −7…−20 V input. For three cores budget 24 mA plus 6 mA bias. At 12 V magnitude, (12 − 4.75) × 24 + 12 × 6 = 246 mW, about 24 °C rise at 97 °C/W. Check effective 1 µF ceramics, startup and package temperature. Quiescent negative VCO draw is a design allowance.

Count every installed amplifier. Budget 6 mA per OPA4197 and 3 mA per OPA4991 using full-temperature no-load limits, plus 6/8 mA positive/negative network and output reserves. LM393B gets 0.8 mA per dual package. Each local pull to 5 V costs up to 0.54 mA. Each gate pull costs 1.13 mA. Reserve another 2 mA for logic switching and threshold. Check real dynamic consumption including simultaneous capacitor charging. Allow 8 mA per SSI, 5 mA per dual OTA and 50 µA per TMUX package. Reference consumption includes 1.2 mA IQ separately. Check 10 µF effective output capacitance and 1.2 Ω ESR resistor against the 1.5 Ω total limit. A rack heat calculation is a planning envelope, never a junction guarantee.

Each input uses the recipe's tip, normal and grounded sleeve. An empty tip is 0 V except the named switched normals. At 1 V from a 100 Ω source the 1 MΩ shunt loses 0.1 mV. At 1 kΩ allow about 1.2 cents before offsets. A 1% gain error on a full octave would add 12 cents. Check trim, click error and temperature separately. Gate CREF is 5/3 V nominal. With 100 kΩ input and 1 MΩ feedback, thresholds are about 1.83 V rising and 1.33 V falling. Switch sense uses a 10 kΩ pull and 100 kΩ/100 nF filter. Allow 50 ms for changes. Confirm polarity, bounce and clamp currents with ±12 V accidental input. No power-off tolerance claim.

All output jacks are monitors, including ERROR. The 1.5 kΩ driver outside feedback into 100 kΩ transmits 98.52% at DC. With 2 nF cable the estimated pole is 54 kHz. A 12 V ground short gives 8.08 mA and 97 mW at minimum resistance. Opposing rails give 388 mW versus a 500 mW resistor rating. Scope overload recovery and assess the driver and PTC separately. The live budget excludes fault currents. Remove faults and restart before judging tracking.

Slider lamps follow the physical wiper with B positive and E sensed. P026, P028 and P030 use a locally counted 4.7 kΩ return in place of the 2.2 kΩ meter. The 5.01 V worst command gives 1.077 mA through 4.653 kΩ. The isolated wiper buffer avoids putting pitch control current into E. P027 and P029 use the original 2.2 kΩ return. Try the dim setting in daylight before accepting. Separate finish lists include knob, washer, nut, spacers, panel, posts, screws and cable. Integral lamps need no rod. No socket, DNP, alternate, programmer, separate debug header or processor is required. Use high-impedance probes on accessible terminals for proposed tests. Solder access and test access are both unverified.

## Evidence decisions and reusable checks

The research question is whether one complete instrument can preserve its played behaviour with the listed parts and ±12 V power. Exact role, pins and electrical envelope come first. Prefer standard JLCPCB assembly including the front, then Global Sourcing and consignment. No line has confirmed process acceptance. The AS3340AD service listing gives the package but a service brand. Resolve lot traceability and a pre-fit −5 V test with the assembler. If staged assembly is impossible, manual last fit needs specific approval. The [Thonk listing](https://www.thonk.co.uk/shop/ssi2164/) identifies a family SKU, not the tube suffix. Do not convert that SKU to an exact order code. Never substitute a different 2164 automatically.

[Local identities](identities.json) point to the exact owner sources for added passives, trims, switch, regulators and amplifiers. They retain the mirror status of earlier receipts. Current independent primary evidence for the negative regulator and the PW scanner supersedes those two mirrors for this study. The scanner order row confirms the suffix. Other unresolved recipe fields remain open. The [usage pins](../../catalog/usage.json) describe comparison designs only. The installed inventory and integration rules remain separate. See also [common module comparisons](../circuit-tools/research.md#evidence-and-admission).

| Reference at the usage pin, hardware/shared/gen/spec.py | Decision and falsifier |
|---|---|
| [minmax](https://github.com/Takazudo/tzdm-minmax/blob/e4cbd41417194f55783ba00cd7ca932cfe52af89/hardware/shared/gen/spec.py) sections and supplies | Local slow and summing amplifiers use OPA4991IPWR. Confirm 750 µA per channel no-load maximum and check recovery of the diode followers. Keep the faster OPA4197 on P028 reconstruction and shared recipe interfaces. |
| [scopes](https://github.com/Takazudo/tzdm-scopes/blob/304419a3587ee3b50678c59cdf14b3cecc79dafb/hardware/shared/gen/spec.py) MUX_Y | Retain the throw order. New signals use 5 V logic and attenuated heights. Reject ADC settling estimates copied across domains. |
| [ar](https://github.com/Takazudo/tzdm-ar/blob/dd86868c7ba8e03e56fef7b8ef21479731575e82/hardware/shared/gen/spec.py) _logic | Use HC positive-edge registers and Schmitt gates. Test externally held signals at power-up and switch transitions near the aperture. |
| [sh](https://github.com/Takazudo/tzdm-sh/blob/cd80d5b71c517e49486c0c9917c98f1d19bfe731/hardware/shared/gen/spec.py) _signal and _control | Keep storage local. Recompute leakage and acquisition for 100 nF. The pulse width cannot substitute for hold time. |
| [fold](https://github.com/Takazudo/tzdm-fold/blob/b596fdf611a311e560cc1772e1f7b0b1bd314581/hardware/shared/gen/spec.py) _lamps | Preserve the reverse path and test lower drive separately. The meter shows travel, even when an external jack overrides its result. |
| [vcf](https://github.com/Takazudo/tzdm-vcf/blob/15f1b52fbbfab224eea35e2113ea3c004e3ee043/hardware/shared/gen/spec.py) _power | Retain keyed protection. A different VCA family would reopen the missing-rail decision. |
| [sel-v](https://github.com/Takazudo/tzdm-sel-v/blob/924f8f98da7cef77defb708403d6263d37a05cd1/hardware/shared/gen/spec.py) exact_output and [b-mult](https://github.com/Takazudo/tzdm-b-mult/blob/855633fca7ed7482081aec8048e0c6250c60bbce/hardware/shared/gen/spec.py) _buffer | These outputs are not pitch references. Use isolation outside feedback and report the loss. Never share a raw jack with an internal normal. |

The [encoder](https://www.ti.com/lit/ds/symlink/sn74hc148.pdf) is SN74HC148DR, SCLS109H pp. 3–5 and function table, [C6819](https://www.lcsc.com/product-detail/C6819.html). The PLL ordering row is [296-14109-2-ND](https://www.digikey.com/en/products/detail/texas-instruments/CD4046BPWR/525911). Both are dated supplier comparisons. Exact specifications, assembly gaps and alternate investigations are attached to the rows. Coil, flash, ADC, DAC, software scheduling and programming assumptions are inapplicable to these analog and fixed-logic designs.

**First decisions for review.** Verify alternate edge polarity, envelope restart, 4051 glitch width, loop acquisition and worst injected slope in that order within their own studies. Do not replace any test with an ideal oscillator waveform. Share the low-current lamp result and temperature-dependent capacitor leakage limits only after their own evidence exists.
