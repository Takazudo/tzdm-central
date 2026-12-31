# Moving pickups · design screens

The SMR separates bands across its stereo outputs. These instruments leave resonant energy in place while evaluating a spatial observation. Plonk’s separation of exciter and object also leaves room for a third choice, where to listen.

## Shared physical proposal

One front plus engine on the ±12 V bus. No placement or fitted-inventory change. Physical, bench and listening tests NOT RUN. Arithmetic screens apply to individual variants, including every fitted but parked channel. The detailed circuit and connector tables belong to the linked option, including the order codes and dated gaps. Count external power ribbon, enclosure, removable SWD lead, panels, posts, knobs, nuts and patch cords separately. A and B each start from Core.

Follow [C28](../C28/engineering.md) for the protected power entry, converter corners, reset, crystal, unused GPIO, bypass and REF5050 inversion. The alternatives in this family share that physical platform. An analog bank or insert is unnecessary. Every scan has its own reservoir and every event comparator its own tip. On the front the 10 kΩ fader runs from pin 1 ground to 3 +REF, wiper 2 high at top. B anode and E cathode use a follower servo to 2.2 kΩ with reverse bypass and L isolated. At 5.01 V and 2178 Ω allow 2.31 mA. Knobs are 100 kΩ without detent. First switch state is the upper isolated throw 2–3 with pull-up, second grounds 2–1. Require eight equal 1 ms samples. Check polarity and continuity. A turned switch changes no past events unless explicitly stated.

Route the front and engine grounds together through the named mates. Keep clock, lamp and return currents away from ADC bias. Reject >1 mV reference shift with simultaneous lamp and output load. Park the front −REF contact isolated. Each mapped follower has local feedback. All open TN inputs ground to zero through the switched contact. Unpatched outputs keep the tip signal available and isolate TN. Gate input has 100 kΩ shunt and 100 kΩ sense with 1 MΩ positive feedback, 10 kΩ pull-up and TRIP=5/3 V. Threshold ≈1.1 TRIP − .1 collector gives nominal 1.83/1.51 V. Require ≥.17 V hysteresis. HIT peak where present samples the protected parallel branch at 8 kHz after two high samples, retaining the maximum through 0.75 ms from first high. Drive the jack with high and low intervals of at least 1 ms each. This is a source requirement. Two consecutive samples at 8 kHz accept a high and two lows rearm, so the detection delay from a clean threshold crossing is 125…250 µs before block scheduling. A 0.30 ms pulse can fire. A 0.20 ms pulse may fire depending on phase. Short pulses are outside the patch specification and have no guaranteed rejection. Ignore a held high on startup until two low samples.

Scan signed CV with 20 kΩ feed, 20 kΩ and 100 kΩ bias from +REF, 10 kΩ shunt, 10 nF reservoir and BAT54S clamp. Ideal (Vin+6)/4.2 V. Wipers and positive amplitude use 10 kΩ over 10 kΩ. Require ±5 V input coverage before clamping pitch to ±1 V. Verify reference 4.99…5.01 V. Fit independent endpoints with sources ≤100 Ω, verify zero and sweep both ways. Two signed inputs add ≤.608 mA to TRIP .169 and inverse reference .099 within the 1.30 mA allocation. Recheck with actual loads. At 3.35 V one ideal code covers 3.44 mV input or 4.13 cents on pitch. Average 16 samples for static pitch and reject >10 cents absolute or >3 cents jitter. This is a difficult open target at 9 effective bits. Require ≤20 mV on other CV. Dedicated 8 kHz scans need at most 8×2×8000 = 128 k conversions/s including a discarded sample per channel. Budget 2 µs per conversion, stagger control reads and allow 0.48 ms analog settling, 2 ms pitch averaging and 2 ms coefficient smoothing. Verify charge kick and leakage at temperature.

## Converter, clocks and overload

Follow [PCM3060PWR SLAS533B](https://www.ti.com/lit/ds/symlink/pcm3060.pdf) electrical tables pp3–6, pins pp7–8 and hardware control p24. Single-ended slave I²S, 24 bits in 32, common LRCK. Use the RP2354B at 120 MHz from 12 MHz ×100/5/2. GP0…2 divide by 10, 40 and 2560 for MCLK, BCLK and 46,875 frames/s. GP3 receives, GP4 sends, GP5 holds reset. Synchronize the event timer with DMA timestamps and publish one control snapshot at block boundaries. Two 16-frame windows plus nominal ADC and DAC group delay give 1.481 ms before analog phase. Trigger to DAC plus recognition ≈1.36 ms, add .75 ms for peak capture. Verify ordering at boundary offsets ±1 sample. Start and recover with downstream mute. Loss of sync, nonfinite state, late block or rail fault discards the tail. Repeated limiter action rejects the patch.

Input follower after 4.7 kΩ and BAV199 has 1 MΩ tip shunt. With 10 kΩ typical codec input in parallel with 10 kΩ and 20 kΩ feed, 3 V peak becomes .6 V or .40 FS at 5 V. Divide by .40 and limit to unity. A 1 nF RF pole sees about 4 kΩ (39.8 kHz). Rely on the converter decimator for audio alias rejection, test 24…96 kHz injection. Limit internal modes to .32 fs and suppress new excitation linearly from .28 to .32 fs. Interpolate phase increments, never unstable Cartesian poles. For hard contact test two half-frame steps with energy loss split equally, average the readings and compare with a four-step reference. Reject folded products above −50 dBc or >.5 dB error through 10 kHz. A two-point average alone cannot guarantee rejection. No commercial samples or executable audio.

DAC command −15/22 FS, AC coupling and −22k/10k give +3 V peak nominal. Four 22 pF in parallel give about 82 kHz. Allow 2.488…3.439 V pretrim using ±6% slope, 4.5…5.3 V and 1% arms as in C28. Require loaded calibration within 2% before cable loss over approved rails and 20…50 °C. A 1.5 kΩ tip yields 2.956 V into 100 kΩ, about 108 kHz cable pole with 1 nF. Secondary codec jacks are AC monitors. Event monitors emit one bipolar 2 ms click (equal halves), envelope monitors modulate a 1 kHz pilot. They cannot hold DC. A separately specified GPIO pulse uses its own buffer. Verify residual DC below 10 mV. ±12 V into an unpowered 4.653 kΩ guard could inject 2.58 mA and 24 V across 1485 Ω dissipates .388 W. Reject back-power, latch-up, unstable cable drive or failure of any rail and resistor transient rating. No fault allowance in continuous estimates.

## Stability and resource rejection

Use complex state z for each axis. Inject limited audio or a normalized trigger before rotation. A coincident hit adds to residual state exactly once. Project a driven axis to the unit disc, or an interacting group to the unit energy ball. With drive absent use only unitary mixing, contractions and pickups outside the loop. Remove residuals below 10⁻⁶ amplitude. Silence all retained states on reset. Decay is amplitude T60. Radius r=10^(−3/(fs T60)), loss over L samples is r^L before other losses. Use exact phase increment 2πf/fs. Delay interpolation uses convex neighbours, minimum two samples, no extrapolation. Keep bounded writes even during pitch motion. Pause injection on invalid delay and clear. Verify the analytic 48 kHz reference independently of the 46.875 kHz hardware clock.

Worst-case design ceilings reserve 720 cycles/frame for DMA service, normalization, scheduling, both pickups and coincident strikes, plus 140 per simultaneous branch including updates and substeps. Use a phase table, bounded queues and precomputed loss targets. At most eight branches give 1840 cycles/frame or 29440 per block versus 40960, with 10240 reserved for interrupts and contention. Allow two 4096-word histories per branch and 32 KiB for tables, events and buffers plus 128 KiB stack and code, at most 416 KiB of 520 KiB SRAM. Reject any overrun, substep overflow, history alias, loss of a pending edge or non-decay from coefficient quantization. Measure in SRAM under full traffic. These are budgets with no implementation timing evidence.

Use the last three calculation rows per proposal for continuous positive and negative rails and hot PTC margin. Allow 38 mA at 5.30 V and 58 mA at 4.75 V input-equivalent converter budget, 80% assumed conversion at 11.3 V. Reject >96 mA on either protected rail at 50 °C, any hot foldback or failed start under simultaneous load. Estimate board heating conservatively as 12 times the summed rail amperes. Require measured junction rise below 40 °C above 50 °C ambient and compliance with every lower part limit. The greatest shared risk is effective pitch resolution and control leakage under digital and lamp activity. Repeat the static sweep fully patched before accepting any pitch claim.

## P186

Can a stereo image circulate after one strike? Set NOTE 220 Hz, WALK one turn/s, ROUND zero and TAIL 3 s. Trigger HIT and compare L and R.

Launch travelling modes m=1,2 at f and 2.2f from HIT plus IN. Read Re(z exp(imθ)) at θ and θ+π/2. ROUND sets the upper weight with a complementary lower weight. Use an unwrapped angle accumulator and wrap only at observation.

P046 moves a strike. P187 projects two polarizations at one point. This pair follows spatial phase around a ring.

### P186-Core

Walk through one revolution while holding tuning. Quadrature readings exchange signs, then realign with the stationary trajectory.

Keep for a stereo orbit independent of damping. For mode one require L²+R²=|z|² within 10⁻⁶. Reject any rotation-dependent state change or residual angle after one second.

### P186-A

Add RATE +5 V and listen to LAP. Clip the speed after summation. Detect completed turns on the unwrapped accumulator and trigger the GP12 2 ms pulse through a 4.7 µs pole and separate buffer.

Keep for marking the moving listening point. Require two pulses in (0,1] s and none at zero speed. Reject a duplicate wrap at a block boundary.

### P186-B

Select REV and pulse HOME halfway around. Set θ zero before evaluating the pickups. Reverse only the phase advance on later samples.

Prefer to cue a fixed location during a reverse sweep. Require immediate home alignment then decreasing phase. Reject any restart of the underlying decay.

## P187

Can the missing energy in one reed be recovered from its partner? Set BASE 220 Hz, SPLIT 8 Hz, DAMP 2 s and ANGLE zero. Pulse HIT and monitor OUT.

Inject IN plus HIT into horizontal and vertical modes in ratio 1:.6. Rotate at f and f+SPLIT. For real displacements a,b read a cosθ+b sinθ. Keep the complementary projection −a sinθ+b cosθ for analysis.

P048 changes which body rings. P186 moves around a circumference. Here the observer pivots between two perpendicular axes.

### P187-Core

Sweep to the upper stop. The reading changes from 220 to 228 Hz through an equal projection.

Keep for a single-hand change of polarization. Reject any lower-mode feed at 90° or upper-mode feed at 0° above −60 dBc.

### P187-A

Add +5 V ROT at ANGLE zero. Compare ORTH and OUT. Clamp θ after adding 45°. Send the perpendicular reading to DAC R.

Prefer for recovering the rejected axis. Reject a squared sum differing from a²+b² by >10⁻⁶ before conversion over a full sweep.

### P187-B

Set TWIST 30° then hold LOCK through an ANGLE sweep. Offset θ by TWIST times the clipped difference of modal energies. Latch the composite angle on the rising edge.

Keep for catching a transient balance. At energies 1 and .36 require 19.2° offset. Reject drift while locked or frozen modal decay.

## P188

Can two microphones erase the same strike? Set SIZE 220 Hz, SPAN .25, NULL .25 and LIFE 2 s. Pulse STRK and follow OUT.

Inject STRK or IN equally at modes 1,2,3 times the root. At station x multiply each displacement by sin(mπx), then average to form p(x). Output .45[p(SPAN)−p(NULL)].

P046 moves excitation along a bar. P190 walks room nodes. This rail cancels by differencing two simultaneously nonzero readings.

### P188-Core

Move NULL to .75 after a matched strike. The first and third remain nulled while the second survives.

Keep to isolate a single symmetry class. Require zero for all modes when matched. Reject residual above 10⁻⁶ for odd modes or second gain below .89 before averaging.

### P188-A

At matched positions add +5 V NULLV and record SUM too. Clamp the shifted position. Route .45 times the sum independently of the difference.

Prefer for simultaneous common and differential pickup. At .25 and .75 reject second-mode leakage into SUM or missing first-mode energy.

### P188-B

Set SKEW 10 percent with SIGN at DIFF, then select SUM. Multiply the second pickup by 1.1 before choosing subtraction or addition.

Reserve for exposing sensitivity to unequal gains. At coincident positions require −.045p then .945p. Reject a null that ignores mismatch.

## P189

Can the lower head arrive after the impact and with opposite sign? Set NOTE 220 Hz, SHELL 4 ms, TAIL 1 s and DEPTH zero. Strike HIT and monitor OUT.

Drive the top at f with HIT plus IN. Split its pressure .8 retained and .6 into a one-way fractional transit with r^L loss. Invert the arriving wave to drive a lower resonance at 1.17f. Apply this split to injected impulses only. Crossfade top and underside readings by depth.

P048 couples in sympathy. P178 permits back transfer. This shell has a delayed one-way path and an inverted pressure impulse.

### P189-Core

Sweep DEPTH from zero to one. Only the underside includes the delayed inverted injection.

Keep for a delayed underside attack. At 48 kHz require first back excitation at sample 192 with negative sign and none earlier.

### P189-A

Set DEPTH .5 and apply +5 V DEP. Compare BACK with OUT. Read back pressure before the depth mix. Clip the displaced observer to the bottom.

Prefer for checking propagation while moving the listener. At full depth reject any pre-DAC difference above 10⁻⁶ or a DEP-dependent change in BACK.

### P189-B

Set VENT .5 and pulse PALM 2 ms after a hit. Halve the feed before transit. Palm clears the top and vetoes new injection. Preserve the wave already travelling.

Keep for separating a queued arrival from the struck skin. Require an arrival of −.3r^L at 4 ms with the top silent. Reject a second wave while muted.

## P190

Can the same pressure node be crossed twice? Set SIZE 220 Hz, SHAPE 1.5, WALL 2 s and PATH zero. Hold a steady IN excitation or pulse PULSE. Monitor OUT.

Drive three modes at ratios 1,h,√(1+h²) with h=SHAPE. Traverse (x,y) from (.2,.1) to (.8,.4) to (.2,.9), linear on each leg with turn at .5. Average displacements times cosπx, cosπy and their product. Keep drive and pickup independent.

P050 moves pitch with a pipe. P188 uses differential cancellation. This listener traverses one pressure node twice along a bent route.

### P190-Core

Sweep PATH slowly and inspect longitudinal phase. The first weight goes positive, negative, positive.

Keep for a double fade with no drive change. At .25 and .75 require nulls within 10⁻⁶. Reject an unchanged sign either side at ±.01.

### P190-A

Hold PATH .25. Apply +5 V POS and compare NODE to OUT. Clamp the position after offset. Isolate the longitudinal projection before averaging.

Prefer for finding the zero amid overlapping modes. Require two isolated nulls and allow transverse energy on OUT. Reject a dry copy on NODE.

### P190-B

Set TURN .25 and raise FLIP on the first leg. Retime the vertex without moving it. Mirror only x to 1−x while high.

Keep for changing traversal rhythm independently of room size. Require zeros at .125 and .625. Reject any change in the transverse projection or missed sign inversion elsewhere.
