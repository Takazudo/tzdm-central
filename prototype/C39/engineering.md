# Tuned banks · design screens

The SMR’s scale-related bands, pitch rotation and locking offer a comparison for six-way resonance. Here the pitches can stay fixed while a travelling loss, local fatigue, selective sustain or a unitary transfer acts directly on stored motion. The prime ladder changes ratios subject to an explicit upper bound.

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

## P191

Can felt travel over a chord after drive stops? Set ROOT 220 Hz, RATE zero, WIDTH one and RING 3 s. Send a burst to IN then STEP while monitoring OUT.

Excite six modes in ratios 1,1.25,1.5,2,2.5,3. Start at index zero. STEP advances before applying a .25 amplitude multiplier to WIDTH consecutive voices. Wrap indices modulo six. External edges reset the free timer and win a coincidence. Read the mean.

P048 relies on sympathetic injection. P193 wears out busy neighbours. This mechanism can remove energy from an occupied pitch without redistributing it.

### P191-Core

Send three steps a tenth of a second apart. Only indices 1,2,3 lose an extra 12.04 dB.

Keep for subtractive chord rhythms. After factoring out RING reject any change outside the selected set or any rebound on the next step.

### P191-A

Pulse RST and give six STEP edges. Monitor WRAP. RST returns to zero without damping and wins a tie. Only a natural crossing emits a click.

Prefer to mark an exact six-step cycle. Require one click on step six. Reject a false wrap or extra damping at reset.

### P191-B

Select REV then send SKIP instead of STEP. Move backwards twice before dropping the felt. SKIP suppresses a simultaneous regular advance.

Keep for an intentionally uneven walk. Starting at zero require only index four to be damped. Reject an intermediate hit on five.

## P192

Can the upper voices vanish gracefully while the floor holds? Set ROOT 880 Hz, PRIME zero and LOSS 1 s. Pulse TRIG or feed IN and listen at OUT.

Interpolate ratios 1…8 toward 1,2,3,5,7,11,13,17. Keep a fixed 14 kHz ceiling, with linear amplitude fade from 12 kHz to zero at 14 kHz. Use that extra guard before the shared limit. Excite each available mode equally. Retire faded states at zero. Read the weighted sum divided by eight.

P046 changes a bar spectrum by position. P183 stretches physical partials. This arithmetic ladder deliberately deletes high voices.

### P192-Core

Sweep PRIME slowly to one. At 880 Hz the top reaches 14960 Hz and disappears.

Keep for changing harmony under a strict ceiling. Require weights 1,.5,0 at 12,13,14 kHz. Reject any undamped 14960 Hz component.

### P192-A

Set PRIME .5 then feed MORPH +5 V. Compare HIGH and OUT. Clip blend and isolate the last four components with the same guard and divisor.

Keep for isolating the most mobile part of the chord. At maximum require 6160,9680,11440 Hz on HIGH, no low root and no top.

### P192-B

Set PRIME to one, select FOLD and set BASS zero before a new trigger. For each mode approaching the ceiling, use half the normal phase increment after a fresh strike. Latch octave selection at strike above 13 kHz. Suppress the original if folded.

Reserve for retaining high events as lower notes. At maximum require a 7480 Hz return and no 880 Hz fundamental. Reject a duplicate high voice or retuning of a sustained folded note.

## P193

Can repeated notes dull themselves? Set BASE 220 Hz, WEAR .5 and HEAL 1 s. Send two equal narrow bursts at BASE to IN. Use HIT for a broad reference. Monitor OUT.

Six rotations at f×1…6 isolate occupancy. Inject IN or HIT and estimate local dose q by squared normalized filtered excitation averaged over 10 ms. Update age a=min(1,a exp(−.01/HEAL)+WEAR q) per window. Multiply each mode’s ordinary 2 s radius by exp(−8a/fs). Read the mean.

P049 converts friction to drive. P191 selects by cursor. This loss remembers local input energy.

### P193-Core

Repeat one full-dose window immediately, then wait one second. Age rises from .5 to .995 in one band and recovers to .366 at rest.

Keep for a memory of repeated pitch. Reject a silent neighbour ageing by >.01 under isolated dose or any growth at rest.

### P193-A

Patch RUST +5 V and listen to AGE after one full-dose band. Clip wear at one and map mean age to pilot amplitude independently of pickup.

Prefer to hear recovery after the excitation disappears. Require initial pilot amplitude 1/6, falling by factor e in one second. Reject a sixfold reading.

### P193-B

Set SKEW 1.5 and pulse CLEAN over a repeat. Linearly scale dose from unity to 1.5 across the bank. Clear age and discard the coincident dose without clearing resonant states.

Keep for restoring brightness mid-phrase. Require .5 and .75 on the ends for unit doses before reset. Reject a remaining age or lost tail immediately after CLEAN.

## P194

Can a ringing note climb without another strike? Set ROOT 220 Hz, GIVE 45°, LOSS 3 s and STEP one. Pulse IN once then send CLK only. Monitor OUT.

Inject IN at cursor zero initially. Six modes use ratios 1,1.125,1.25,1.5,1.667,2. On CLK apply [c −s, s c] to the complex pair at cursor and destination, c=cosθ and s=sinθ. Advance by STEP modulo six. Every free rotation also loses r. Read the mean.

P048 couples bodies continuously. P178 trades pressure at a fixed neck. This bank rotates only on commanded transfers.

### P194-Core

Repeat CLK over the decaying chord. The first isolated source splits power equally. Occupied destinations can interfere but total energy falls.

Keep for a clocked melodic tail with no retrigger. Reject any increase above 10⁻¹² in squared norm after excitation stops over 10000 transfers, including full and zero angle.

### P194-A

Set GIVE 90° then pulse RST with CLK. Monitor LAST. Reset to zero and invalidate the last tap before handling any clock. RST vetoes the coincident transfer. Subsequent clock taps destination after rotation.

Prefer to track the transferred pitch alone. Reject a reset click, changed stored energy or LAST feed before the next clock. Expect index one after it.

### P194-B

Select REV and set LAG 20 ms. Latch a backward pair and apply θ/N per frame for N rounded frames. Ignore clocks while busy. Advance after the final increment.

Keep for a gradual backward handoff. At 48 kHz require 960 rotations ending on index five for STEP one. Reject any gain during a second clock inside the ramp.

## P195

Can one note ignore a fresh hit while its neighbours ring? Set BASE 220 Hz, DEC 1 s, PICK index two and BLUR zero. Feed IN, raise HOLD then repeat the burst. Monitor OUT.

Drive six modes at harmonic ratios 1…6. On HOLD capture a clipped interval about PICK. Locked modes keep phase motion at radius one and reject injection. Others decay and accept IN. Divide the sum by six. Falling HOLD resumes loss. Restore captured magnitude against numerical drift without exceeding it.

P048 passes new energy into neighbours. P200 arrests one clapper. This island keeps phase moving and excludes new drive only inside its boundary.

### P195-Core

Move PICK while holding through the next burst. The original mask stays locked until release.

Keep for protecting a note over changing material. Reject changed locked magnitudes above 10⁻⁶ or failure of an unlocked neighbour to accept input.

### P195-A

Patch PICKV +5 V before HOLD and listen to FREE. Clamp shifted centre to five. Route the unlocked sum separately at the same gain.

Prefer to process only incoming notes. Require no sixth harmonic on FREE while held. Reject any change of the mask under later CV motion.

### P195-B

Set FADE 100 ms and apply DROP while HOLD is still high. DROP wins, disarms recapture until a new edge and ramps loss and drive from zero to full over FADE.

Keep for dissolving a sustained band without an abrupt hit. Halfway through require half injection and half log-loss. Reject immediate full release or recapture before rearm.
