# C27 electrical contract

**Proposal only, 29 December 2026 UTC. Physical hold. Hardware, listening and firmware tests NOT RUN.** All ranges are design choices or calculated screens. No fitted inventory, stock, process, safety, layout or release claim follows. [Historical evidence](history.md) describes the machines. The per-key BOM, CSV and source objects describe these new instruments.

## Boundaries and component evidence

One population spans a front board with controls, jack protection, followers, lamp current and line drivers, and an engine with rack entry, references, power conversion, control logic, conversion and optional tanks. Stack order in each report is electrical pin order, one plug and one socket per link. Short local return for every pair of continuous signals, gate, output bundle and normal. GND contacts join the same reference. Keep switching, lamp and cable currents out of the ADC reference drop and verify under full load. The shared reference inverter has its local feedback and compensation. Park −REF on the engine without an external load. Ground the panel separately. No loose socket, extra LED, display, rod, trim or optional population. Count host enclosure, one front, loose mounting items, rack, debug and patch leads outside the fitted ledger. Depth is an allowance. Reject interference, cable strain, misaligned shaft or unavailable nut engagement at mock-up review.

Use [the retained candidates](../circuit-tools/candidates.json), [C01 allocation](../C01/parts.py), [C09 amplifier evidence](../C09/parts.py) and [C19 converter evidence](../C19/parts.py) without changing their access dates. New use of a retained MPN still needs the application tests below. No new ordering identity. The central rule list is empty. Every line stays assembly-unresolved. Confirm exact package and suffix with JLCPCB, then Global Sourcing or consignment, without treating a listing as a manufacturing decision. Check BAV199-7-F clamp order, BAT54S,215 suffix, jack TN and header orientation, keyed ribbon stripe, both stack mates and hot PTC hold before interpreting any electrical result. The CSV keeps role, manufacturer, full MPN, suffix, package, supplier, code and field-specific gaps separate. The processor recipe's RUN and BOOT buttons are internal service items.

Fresh primary reads on 2026-12-29 are recorded in [access.csv](access.csv). Index numbers after printed labels are zero-based PDF positions. Only the named tables support the following decisions. The records retain the earlier supplier evidence separately. The [DigiKey PCM3060PWR listing](https://www.digikey.com/en/products/detail/texas-instruments/PCM3060PWR/1900019) returned an HTTP 403 HTML challenge. Its URL contains the MPN. That response does not verify order code 296-38201-2-ND. Keep the earlier C19 supplier observation dated 2026-12-27 and reopen the exact reel pairing before any route decision. [Existing access exceptions](../parts/access.csv) for the two Nexperia diodes and the 4.7 kΩ, 22 kΩ and plug listings also remain unresolved. No new supplier qualification is implied.

* [RP2350 datasheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf), release 9, build f6dffdf503a8, p. 13 (13), §1.2.1.2 and §12.4 pp. 963, 967 (963, 967). RP2354B QFN-80 has 2 MB integral flash and eight GPIO40–47 ADC inputs. 500 kS/s at 48 MHz and 9.2 effective bits describe the converter, not achieved accuracy. SHA-256 `b048edd5bed92643912697e04c70f3e482c9b7db88375863d21faf1cae09c537`.
* [PCM3060](https://www.ti.com/lit/ds/symlink/pcm3060.pdf), SLAS533B pp. 4, 6, 8, 24 (3, 5, 7, 23), reset timing and Addendum 1 (42). PCM3060PWR single-ended hardware slave, 24-bit I²S, de-emphasis off. Follow the table for VCOM 21 and left output 20. SHA-256 `08c16a77b5fd597df162d30ed234b3929e8a1fd6b1615032d1c32b6f2dee8c7e`.
* [TMUX6112](https://www.ti.com/lit/ds/symlink/tmux6112.pdf), SCDS383F pp. 4, 6–7 (3, 5–6) and Addendum 1 (25). TMUX6112PWR active high, 2 V minimum high, 0.8 V maximum low. The ±15 V figures motivate testing 120 Ω typical and a wider 0…250 Ω sweep. No on-resistance guarantee transferred to ±11.3 V. SHA-256 `3a6c83d0818cde56e701b410557962aa8537107d5d6867f23081e9fc78ef0515`.
* [OPA191 family](https://www.ti.com/lit/ds/symlink/opa191.pdf), SBOS701D pp. 8, 10 (7, 9) IQ and Addendum 2 (39). OPA4191IPWR allowance 4 × 250 µA unloaded. Test its settling separately from the faster OPA4197IPWR on the bridge. SHA-256 `68ba017409991d5ae012ae1a7b608f3e3d24084de870c65b4ea4fceec48f1bd8`.

## Supply and load tests

Assume ±12 V entry, ±11.3 V protected rails, 25 °C ambient and 50 °C hot screen. Follow [common supply assumptions](../circuit-tools/research.md) and [C19 power calculations](../C19/engineering.md). The 96 mA criterion is 80% of a provisional 120 mA hot hold value from a mirror. A missing exact rating blocks approval. Count each OPA4197 quad at 6 mA, OPA4191 at 1, LM393B at 1 and TMUX at 0.1 per rail, pessimistically including single-rail packages on negative. Allow 7 mA per side for eight 0.25 mA divider loads, five 0.5 mA signal paths, normal and output loads and 2.5 mA reserve. Count the lamp separately at 5.01 V / 2178 Ω ≤2.31 mA. Its amplifier may need 7.01 V, leaving 4.29 V before rail and output swing uncertainty. One +REF track at 8 kΩ plus knobs at 80 kΩ, bias legs and inverter stay below 10 mA. Verify endpoint stability and return isolation under full lamp current.

Give PCM3060 analog 36 mA plus 2 mA overhead at VA, digital 12 mA plus RP2354B 42 mA and 4 mA service at the 4.5 V converter. Test these ceilings because the codec table uses 48 kHz and 512 fs. At 4.75 V and 58 mA the 3.208 V LDO dissipates up to about 90 mW ignoring isolation drop. Verify dropout after the diode, 10 Ω ADC isolation drop, both regulated rails and 1V1 under coincident activity. Require 4.5…5.30 V VA, 3.10…3.35 V digital, reference 4.99…5.01 V and effective output ceramics within the converter design envelope 20…68 µF per buck including bias and temperature. The 66 µF nominal CPU bank can exceed that window at positive tolerance. Hold if measured outside it. The per-key charging/ripple rows concern VA. Separately bound CPU ramp, LC input resonance, clock startup, short, hot restart and one-rail loss. The shared CPU coil screen uses steady load, not its full startup waveform. Requalify both inductors and PTCs with actual saturation and pulse data.

Test each output from no load to 100 kΩ ∥ 1 nF. Reject oscillation or gain error beyond 10% at 1 kHz. A 12 V short through minimum 1485 Ω is 8.08 mA. Check each amplifier's dissipation and foldback separately. A 24 V opposed resistor screen barely clears 0.4 W and grants no driver or continuous fault permission. Use current-limited fixtures only after qualification. Remove overload, wait for rails to recover, check DC below 20 mV on idle audio and repeat the quiet-start test. Neither remote cable feedback nor reverse insertion immunity is assumed.

## Capture, normals and timing

A gate sees 100 kΩ to ground and 100 kΩ to comparator plus, with 1 MΩ positive feedback. Nominal trip is 1.833 V rising and 1.513 V falling. Allow reference error, 1% resistors, collector saturation and leakage. Verify rising 1.7…2.0 V, falling 1.35…1.7 V, hysteresis ≥0.18 V for 0…5 V drives. A held high cannot repeat. Ignore pulses that fail qualification. In the ambiguous sub-1 ms region allow one hit at most. TRIG uses GPIO6, DAMP or CHOKE GPIO7. Inhibits win at a simultaneous observation. Assign a new event to the next 16-frame boundary. With a ≤0.25 ms detector, ≤0.342 ms wait and the full-duplex budget, allow 2.5 ms to first response excluding intentional attack smoothing. Test using electrical markers. Delay parallel synthetic attacks by the measured physical capture path where used.

For a knob or unipolar ACC use 10 kΩ/10 kΩ to scale 0…5 V to 0…2.5 V. With 1% arms the 5 V endpoint spans 2.475…2.525 V. P133-B NOISE keeps 20 kΩ each from filtered input and +REF with 10 kΩ to GND. At ±3 V the passive node stays inside 0.475…2.023 V for independent 1% arms and +REF at 4.99…5.01 V.

P131-A PITCH, P132-B BENDCV and P135-A RATIOCV each add a 100 kΩ 0.1% bias resistor in parallel with the 20 kΩ 1% offset arm. Without it, 19.8 kΩ input, 20.2 kΩ offset, 10.1 kΩ ground and 4.99 V reference put −5 V at −27.613 mV. Clipping would start at −4.89119 V and erase information before calibration. With the extra arm, nominal ADC voltage is (Vin + 6)/4.2. At 32 independent resistor and reference corners the node spans 0.21020…0.26626 V at −5 V, 1.40695…1.45042 V at zero and 2.59228…2.64584 V at +5 V. This leaves >0.20 V above ground and >0.45 V below a 3.10 V ADC supply. Verify the actual isolated supply under load. The new arm draws ≤5.01/99.9 kΩ = 50.2 µA within the existing 1.3 mA allowance (both bias arms together <0.304 mA, threshold <0.169 mA). Source resistance stays below 5 kΩ. Allow 0.27 mA at the most negative input for the one signed follower (5.267 V / 19.8 kΩ), using 0.02 mA of the drive reserve above. The nominal inverse alone can miss zero by 92 mV.

Tip followers isolate the 1 MΩ terminator. Unpatched TN is GND except the two explicit replacement normals. A grounded plug is valid data. Verify TN switching during insertion and no false shot. A mispatched +12 V into a 10 kΩ ADC leg could source 0.85 mA toward a 3.5 V clamp before shunt credit. Back-power, negative injection and unpowered inputs remain holds. Pull downstream mute on faults and remove offending leads before restart.

Scan each control at 1 kHz or faster, discard a conversion on channel change and retain only complete scans. Allow passive settling before judging a step. Calibrate ends and midpoint with 256 settled scans through service access, store revision and monotone codes per input in integral flash, reject a missing or inverted map. Default residual limit is 0.5% travel including endpoint snap. Apply the tighter limits below where specified. A 9.2-bit estimate gives roughly 5.5 mV per effective step on a 3.2 V range. Verify noise, loading, drift and actual interval separately. Average eight scans for slow settings, latch ACC from the latest complete unsmoothed scan. Changing ACC after a strike does not change that strike. Values changing within the setup interval can land on either neighbouring complete scan. Scan live controls with a 5 ms slew unless the version explicitly latches them.

For the three signed jacks fit an affine inverse to each unit’s settled −5 and +5 V readings. Use zero as an independent check. Require a monotone sweep without a negative dead zone. At fixed resistances let S be the ADC span (≥2.34587 V), q one ideal code (≤3.35/4096 V) and b = Rin × (1/Roffset + 1/Rbias) ≤1.22241. Quantization contributes at most one code between a reading and the line interpolating the two rounded calibration endpoints. Allow +REF to move by at most 4 mV from the measured calibration value. The input error is bounded by (10q + S × b × 0.004)/(S − q) ≤8.38 mV for the ideal ADC with stable supply. Budget 11 mV more input-referred for source error, followers, component drift, settling, leakage, ADC gain and supply movement, nonlinearity and noise together. Reject above 20 mV total (0.20% of travel) including any snap. An effective noise step near 5.5 mV at the ADC can consume more than this budget referred to the jack. Averaging needs bench evidence.

Check every settled scan after smoothing, including latched values, on a 0.1 V grid and at ±4.99 V, with both 0 and 100 Ω sources. Repeat at 10…45 °C across supply and lamp loading, using a fixture to log +REF and ADC supply. Reject a reference excursion beyond 4 mV from calibration, a saturated endpoint, a missed limit or lost monotonicity of the averaged readings. Recalibrate and repeat the full sweep after any service change. The 4.99…5.01 V population range alone does not qualify drift. No continuous reference monitor is assumed.

## Timing resources and conversion

Use a local 12 MHz crystal, check startup with 15 pF legs, and derive 120 MHz by 12 × 100 / 5 / 2. Supply the ADC with a separate 48 MHz clock. GPIO0/1/2 drive 12 MHz master, 3 MHz bit and 46.875 kHz frame clocks, using divisors 10/40/2560. PIO or equivalent synchronous timing must maintain the one-bit offset. GPIO3 receives and GPIO4 transmits 375000 bytes/s each way. GPIO5 holds codec reset with 10 kΩ default low. Hold low for 50 ms with clocks stable (>2048 frames), wait 100 ms after release for conversion and fade-in. Force zero words on missing synchronization or missed deadlines, drop all excitation, reset and rearm after low. Hardware cannot guarantee silence through a CPU hang. Require an independent downstream mute for power transitions and service.

Use the service header SWCLK 33, GND, SWDIO 34 at target voltage, with RUN 35 held during connection. BOOT grounds QSPI_SS 75 through its series part for recovery. Other QSPI stays internal, USB open. Leave unused GPIO high impedance with digital inputs disabled. Prove readback, recovery, RUN timing and the integrated regulator pins before implementation. No program or stored samples supplied. Reserve 128 KiB hot code, 64 KiB tables, 32 KiB stacks, 16 KiB DMA and 16 KiB state, 256 KiB total of 520 KiB. Two directions × two buffers × 16 frames × 8 bytes = 512 bytes before descriptors. Fit service code and calibration within 2 MB flash. Per-frame targets in order P131…135 are 1320, 1440, 1640, 1780, 1820 cycles. Each includes 400 for IO, scaling and event handling. Remaining caps are respectively 920 for duty and follower, 1040 for phase and shaper, 1240 for two captures plus filtering and auxiliary conversion, 1380 for two oscillators and noise, 1420 for two band-limited square tables, ramps and filter. These are allocations. Reject peak timed blocks beyond 30720 cycles at hot load or any buffer slip.

For physical T capture buffer one 10 kΩ × 10 nF pole (1592 Hz), then drive 20 kΩ into 10 kΩ shunted by 1 nF, AC-coupled through 10 µF to nominal 10 kΩ converter input. Midband attenuation 0.2 and high-pass corner about 0.95 Hz. Verify bias capacitance, ±5 V front swing, converter gain, carrier feedthrough and offset. For each DAC negate the word to compensate the following inversion. The nominal ±2 V output reaches 10 kΩ through 10 µF, then 22 kΩ feedback in parallel with 4 × 22 pF gives gain −2.2 and about 82 kHz bandwidth. Confirm effective capacitance, settling, 50 pF direct load ceiling and out-of-band images. Limit every audio word to ±0.80 FS. At 5.30 V analog supply, +2% gain allowance and 22.22/9.90 ratio even a 0.80 word gives ≈3.88 V peak, leaving >7 V before protected rail swing limits. Reject excessive DC, limiter action on isolated nominal hits or clipping upstream.

## Physical T derivation and rejection tests

P131 and P133 only. The CSV uses Bass, Low or High as prefix. Y is the output of a fast quad section, N the virtual ground and M the junction of Y–C1–M–C2–N. Rb = 1 MΩ from Y to N bridges both arms. Each capacitor is one 10 nF C0G on a shell or three in parallel on the kick. The second section creates −K Y with K = 51/(51+10). Two parallel 1 MΩ feedback resistors feed M from this inversion. P131 gates that return with duty t. P133 connects it continuously. Duty d switches a parallel 2.2 kΩ and 37.4 kΩ shunt (Rs = 2077.78 Ω) from M to ground. A 51 kΩ GPIO feed injects the pulse. All PWM control and strike pins have 100 kΩ idle pulls. In the low-output-impedance approximation define G = 1/51000 + t/500000 + d/(Rs + Ron), g = Kt/500000 and I = Vpulse/51000.

* At N, M′ = −Y/(Rb C2). At M, (C1+C2) M′ − C1 Y′ + G M + g Y = I. Thus the characteristic polynomial is s² + 2αs + G/(Rb C1 C2), with 2α = (1/C1 + 1/C2)/Rb − g/C1. The amplitude envelope falls as exp(−α time). A positive injection initially drives Y negative. Keep this polarity in both channels.
* Solve for d from the **damped** target frequency using equal nominal C. A lone 2.2 kΩ shunt needed more than 0.95 duty in the adverse 306 Hz case. The added parallel branch keeps required duty inside the calibration window including timing allowance. The reports sweep resistor and capacitor extremes, K ±0.4%, effective shunt error ±0.005 duty and Ron 0…250 Ω. The tolerance grid is a sensitivity check. Independently bound damping by (1 + .95/1.05)/1.01 MΩ − 2 × (51/61) × 1.004/.99 µS >0.19 µS in 2αC1 even with the return fully on. The continuous model omits switch charge, off capacitance, op-amp phase and transitions. It cannot prove switched stability.
* For an independent ideal switching check, split each period at the two falling edges. For every constant segment use state (Y,M) and matrix A with rows (−2α, G/C1) and (−1/(Rb C2), 0). Compose exp(A Δt) in time order. For a complex pair the square root of the product determinant gives the amplitude ratio and acos(trace/(2 × ratio)) gives phase advance. This check covers coincident rising edges at quantized nominal endpoint duties. It excludes startup, asynchronous switching and frontend nonidealities.
* Use a common 31.25 kHz period of 3840 clocks for GPIO10/11 tuning and GPIO12 feedback. Quantize by whole clocks. Below 0.04 return duty use zero, otherwise cap at 0.90. Characterize phase delay and fit the measured squared damped frequency versus duty at each return endpoint. Interpolate, validate intermediate duties and store per-tank calibration. Reject if any commanded shunt duty falls outside 0.04…0.95, error exceeds 3% or residual clock lines at OUT exceed −45 dBFS. Test drift from 10…45 °C. Do not infer tuning from component tolerances alone.
* A hit restarts shunt timing and injects into residual state. Live parameter jumps can add energy. Latch pitch and feedback for a strike, with a new hit taking the latest values. Measure cumulative growth with phase-aligned double hits and 2…100 ms intervals. If captured magnitude exceeds the calibrated 4 V equivalent, inhibit further pulses and mute until the tank is below 0.1 V for 20 ms. Disable switched regeneration while inhibited. A converter cannot protect the raw analog peak in time. Reject Y beyond 5 V, slew saturation, sustained growth or failure to recover. After eight time constants park the excitation and switch controls low, fade the monitor to zero and inspect idle pickup. Gate a fresh hit only when powered, calibrated and rearmed.

## P131

Use 40 + 25 BASE Hz at rest, with controls normalized 0…1. At ACC fraction a use gain h = 0.55 + 0.45a. Pulse GPIO8 high for 720h µs. For the first 4 ms multiply frequency by 1 + 0.45a PUNCH. Return to the same calibrated baseline with no second pulse. Set t from 0.90 TAIL. Nominal amplitude time spans 30…121 ms, roughly 0.21…0.84 s to −60 dB. The 4 ms change is independent of that tail. Combine 0.60 × captured Y/3 V with 0.12h times a 0.5 ms unit pulse filtered by a 300…4500 Hz one-pole. Align the attack with capture. A generic swept sine would lose the second-hit phase interaction.

### A

Apply the extension before PUNCH. A multiplies by 2^(0.1 SPAN × PITCH volts) and clips to 40…65 Hz. At full SPAN the 20 mV calibrated jack allowance contributes ≤2.4 cents before clamping. Check the complete pitch limit including SPAN and tank calibration.

### B

B takes GPIO7 priority, drops the regenerative return, fades OUT over 1 ms and closes GPIO13 through 100 kΩ across Rb while high, minimum 20 ms. This increases both damping and pole frequency. Test the transient before accepting the fade. Rectify captured Y/3 V before the fade, clamp to unity and follow peaks with immediate rise and 20 ms exponential release. GPIO14 duty at 120 MHz/1024 drives two buffered 1 ms poles and 1.5× gain. Verify ≤20 mV residual ripple and no false rebound. Releasing DAMP never strikes by itself.

## P132

Sample BASE, BEND, FALL and DEC at TRIG. Reset a voltage-controlled numerical triangle to a rising zero crossing. Its target is BASE × 2^(D exp(−time/FALL)/12), with D = 24 BEND semitones. This lands at the same pitch for all FALL. Use phase increments proportional to frequency over 46875. A fixed-frequency oscillator followed by a pitch-dependent level contour would not meet the phase test.

Round the unit triangle by tanh(d x)/tanh(d), fixed d = 1.5 unless overridden below. Budget a band-limited table bank for drive and frequency, suppress harmonics above 18 kHz and check interpolation images. Multiply by exp(−time/DEC) and 0.55h, h = 0.55 + 0.45 ACC/5 V. Add an independent 0.20h ATT path with equal weights on a 0.65 ms pulse and locally generated 5 kHz low-passed bipolar noise under a 9 ms exponential. On retrigger use a 16-frame complementary handover from the last value while starting new phase and contours together. Phase telemetry separates frequency from vanishing amplitude.

### A

Replace fixed drive with d = 1 + 3 DRIVE. BODY in A takes only the shaped 0.55h branch.

### B

B adds 2.4 × BENDCV volts before limiting D to 0…24. The 20 mV jack limit contributes ≤0.048 semitone before limiting. Check BEND and BASE errors separately in the landing test.

The independent ATT term feeds the second output. CLICK excludes the body.

## P133

Latch 135 + 45 TUNE Hz and a 1.50 upper ratio unless overridden below. Send simultaneous 210h µs pulses on GPIO8 and 9 with h = 0.55 + 0.45 ACC/5 V. Low and High continue from their actual charge. Mix calibrated ADC voltages divided by 3 V with complementary linear TONE weights, scaled by 0.45. Each fixed-return tank has approximately 61 ms nominal amplitude time. A single oscillator with added harmonic would force phase lock and erase independent decay.

Add 0.30h SNAP times bounded high-passed local bipolar noise under a separate 18…180 ms WIRE exponential. Default to 1.5 kHz HP. Start the wire contour with the captured strike.

### A

Replace the fixed upper ratio with 1.32 + 0.38 RATIO. SKIN takes the balanced pre-wire bus.

### B

In B put the free local noise on right DAC at ±0.55 FS, via NOISEBUS and 1.5 kΩ to TN. A cable opens this physical normal. The selected follower sees three buffered 20 kΩ × 1 nF low-pass sections before the biased CPU ADC. Sample at 93.75 kS/s with alternating discarded and retained conversions for NOISE and a rotating slow input, then low-pass and decimate 2:1 before the variable 350…4500 Hz high-pass. Target ≥45 dB decimator rejection from 23.44 kHz and passband through 8 kHz. Verify the 2.67 µs conversion slot, multiplexer kickback, images and nonuniform service jitter. Use ±3 V as unity before filtering and limit filtered noise to ±1. The break contact decides source even for silence.

## P134

At one strike reset two rising zero-phase triangles together. Target lower frequency (130 + 110 TUNE) × 2^(9 BEND exp(−time/7 ms)/12), upper 1.47 times that. Shape each with the rounded table at drive 1.5. Mix 60/40 with DEC and 0.75 DEC exponential times and scale by 0.40h. A 16-frame complementary handover suppresses discontinuities. Noise keeps running across strikes. Use a local nonzero 23-stage shift source with XOR taps 23 and 18 shifted toward stage 23, feedback into stage 1, bipolar last bit. Seed one at reset, monitor zero and reseed on fault. Use this local generator also for P132 and P133 at one step per frame. No period or spectral-flatness claim follows from register length.

Here schedule 24 ksteps/s by default with a fractional accumulator, holding between advances. Both branches read the same bit. Low-pass at 1650 Hz under a 115 ms contour and high-pass at 4750 Hz under a 42 ms contour. Use first-order bilinear poles with prewarping, bound each result to ±1 and interpolate with TONE. Use h = 0.55 + 0.45 ACC/5 V for shell and wire unless overridden below. Multiply the result by 0.35 SNAP × wire accent and add to the shells. One common VCA would defeat this isolation. Check low-rate hold images, tonal repeats and clock coupling at SNAP zero.

### A

A substitutes 2400 − 1500 SPLIT and 3000 + 3500 SPLIT Hz.

WIRE takes the weighted sum after SNAP.

### B

Replace 24 ksteps/s with 6 + 24 GRAIN ksteps/s. B normals ACC through 10 kΩ to ACC2 TN. Sample both at the same completed scan. Use 0.55 + 0.45 V/5 for each accent, independently clamped. An inserted zero means ordinary wire level.

## P135

Use two local 32-bit free phases with band-limited square tables retaining odd harmonics through 15, normalized to ±1. Round the frequency word to the nearest integer, giving ≤46875/2^33 Hz error per source before clock error. Lower = 410 + 230 BASE Hz, upper = lower × (1.25 + 0.40 RATIO). Use a common clock, calibrate the control inputs and verify residual ratio error ≤0.002 for the five-cent target. The original shared bank would require other voices to be present.

For each gate after a 0.5 ms rise use 0.65 exp(−time/fast) + 0.35 exp(−time/slow), with fast 8 and 12 ms and slow DEC and 0.82 DEC. DEC spans 50…380 ms. Restart from the current gain on each hit, targeting h = 0.55 + 0.45 ACC/5 V. Mix at 0.32 per gated carrier. Use unity-centre band-pass with Q 1.2, analogue prototype (sω/Q)/(s²+sω/Q+ω²) bilinear transformed with centre prewarped to 550…1800 Hz by EDGE. Bound the output separately and measure overshoot.

### A

A adds 0.04 RATIOCV per volt to the ratio then clamps to 1.05…1.85. Limit RATIO error to 0.25% travel including snap, and RATIOCV to 20 mV. Their maximum contributions are 0.001 and 0.0008 respectively. Reserve 0.0002 for the remaining interval error including phase rounding. Verify ≤0.002 total for every settled combination including 1.05 and 1.85. Reject on either input limit even if their errors cancel.

PAIR runs continuously at 0.35 × (lower + upper) before gates and filter. Bound each source including interpolation to ±1. Equal coincident extrema reach ±0.70 FS, leaving 0.10 FS below the word ceiling. Opposite extrema cancel. At nominal passband gain that corresponds to ±3.08 V unloaded, about ±3.03 V into 100 kΩ. Check service words, analog reconstruction overshoot and cable loading separately. Reject limiter engagement or upstream clipping.

### B

B uses fast 2…24 ms and 1.5 times that, with CHOKE ramping the entire return to zero in 48 frames, clearing gain and filter memory and holding off until release and a fresh qualified edge. Monitor leakage while both phases still advance.
