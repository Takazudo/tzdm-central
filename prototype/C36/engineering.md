# Resonant air · design screens

Rainmaker makes feedback time playable. Here a vent or radiating mouth removes part of each return. The four cavities and coupled jars also borrow Plonk’s distinction between exciter and object, with continuous external pressure available after the pulse.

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

## P176

Can one puff trace four pitches? Set ROOT 220 Hz, BORE unity and LEAK 1 s. Pulse PUFF and follow OUT.

Use equal volumes and fixed effective neck length. Radius ratios 1, 1.25, 1.5, 2 scale Helmholtz frequency through √area. PUFF launches four equal impulses 40 ms apart. IN feeds the selected cavity. Restart the finite queue on another puff, retain ringing states and average pressures.

P050 selects an overtone by pressure. P178 exchanges pressure continuously. These cavities hand off excitation in time.

### P176-Core

Widen BORE to 1.3 during the row. All peaks move up 30 percent while their order persists.

Keep for one-trigger rising gestures. At unity require 220,275,330,440 Hz and 120 ms total onset spread. Reject reversed peaks or a faster tail when only bore changes.

### P176-A

Clock STEP at 30 ms spacing after PUFF and monitor END. First STEP cancels automatic timing before advancing one cavity. PUFF resets to the first cavity before a simultaneous STEP.

Reserve for a manually interrupted row. At 30,60,90 ms step to cavities 2,3,4. Reject early END or a fifth step wrapping without PUFF. Use first STEP before the automatic deadline.

### P176-B

Set GAP 100 ms and raise VENT at 150 ms. Vent clears the queue and stored pressures before accepting more air.

Keep as a breath-length cutoff. Reject an onset at 200 ms or a tail after the vent. With the vent low require 300 ms to cavity four.

## P177

Can a vent shorten a tone without a trigger? Inject a short noise burst at IN. Set LEN 220 Hz, PITCH zero and LOSS 1 s. Listen to OUT.

Use positive return length L=fs/f including a two-sample end correction. Read a second tap at .6L. Apply r^L to the long read and r^(.6L) to the short one before crossfading with OPEN x. Return fraction 1−.25x of this sum. Add IN, clip write to unity. Read the return before injection. At intermediate x pitch follows the combined phase, not a linear tuning scale.

P050 adds drive to overblow. P180 changes radiation at one end. This shunt blends two paths.

### P177-Core

Sweep OPEN from sealed to full. The short path takes over while some energy leaves at the hole.

Keep as a continuous fingering exercise. At 48 kHz require effective delays 218.18 and 130.91 samples within .02. Reject loop gain above (1−.25x)[(1−x)r^L+x r^(.6L)] or unity under modulation.

### P177-A

Feed +5 V to HOLE from mid travel. Compare VENT to OUT. Clamp x then route .25x times the loss-weighted blend to the second DAC before the return split.

Keep for separately amplifying the side aperture. At x=0 VENT must be silent. At one require 1:3 vent to reflected magnitude for the same lossy read.

### P177-B

At sealed aperture select CLOSED and increase TRIM to four samples. OPEN retains positive return. CLOSED negates it for a half-frequency fundamental. Add trim after nominal end compensation.

Prefer for a register jump without changing the bore. Require 48000/(2×222.18) ≈108.02 Hz. Reject an unchanged sign or a second application of default correction.

## P178

Can air pass between differently tuned jars? Set BASE 220 Hz, DEC 2 s and DIFF 10 Hz. Send TAP to the near jar and monitor OUT.

Near drive is TAP plus IN. Evolve the vector in the eigenbasis of the symmetric frequency matrix [[f,g],[g,f+d]]. Rotate each eigenmode for one sample and transform back before the next update. Equal loss and an orthogonal basis preserve the energy bound. Read near pressure.

P048 couples a bridge to strings. P194 steps through isolated pitches. This neck makes a continuously tunable avoided crossing.

### P178-Core

Sweep DIFF through zero first with LINK closed then at 30 Hz. Eigenfrequencies f+d/2±√((d/2)²+g²) separate.

Keep for a two-note crossing without a clock. At unison require zero far response when closed and a 60 Hz split at full coupling. Reject growth with both drives removed.

### P178-A

Take FAR and add +5 V LINKV to a 15 Hz setting. Modulate off-diagonal coupling before diagonalization. Read rear pressure independently.

Prefer to expose both sides of the neck. At unison require first complete near-to-far exchange at 1/120 s. Reject an instantaneous copy of TAP.

### P178-B

Set LINK zero and apply a +5 V step to BACK while turning FAR halfway. Add 0.5 normalized drive to the far axis through the control scan, then reopen LINK.

Reserve for slow pressure pushes independent of TAP. With the neck shut require zero near pressure. Reject any rear response at full attenuation or failure to transfer on reopening.

## P179

Can a reed keep speaking below its starting pressure? Hold GATE high, ROOT 220 Hz, REED .6, DRAG 1 s. Monitor OUT.

Low-pass gated AIR with 40 ms time constant. Open above REED and close below REED−.15. While speaking add .002 times pressure times a phase-locked bounded reed pulse. IN supplies separate acoustic excitation. Rotate pressure axes in ratio 1:2.03 and mix 3:1. No pressure or acoustic input means decay only.

P049 rubs a mode. P197 exchanges polarized motion at slips. This valve remembers its last pressure crossing.

### P179-Core

Sweep AIR to .7 then back through .5 slowly. The valve still speaks at .5 on descent.

Keep to articulate phrases with one sustained gate. Reject speaking at .5 from rest or persistence below .45 settled. With GATE low require passive decay after closure.

### P179-A

Set AIR .3 and drive AIRCV +4 V. Monitor FLOW. Clip the sum then tap the signed drive before pressure integration into the body.

Keep for distinguishing valve onset from cavity latency. Require flow after .6 is crossed at about 78 ms and no pilot at zero drive. Reject pickup leakage into FLOW.

### P179-B

With AIR one, switch PUSH to PULL then open VENT fully. Reverse the source sign after hysteresis. Vent reduces the command before smoothing.

Prefer for reversing breath without clearing the room tone. At .5 settled retain the existing valve state. Reject a new onset there after releasing and reapplying GATE or a failure to invert drive.

## P180

Can a flare shorten a ring by radiating it? Set LEN 220 Hz, WALL 1 s, FLARE .1 and pulse HIT. Follow OUT at the bell.

Add IN plus HIT to the return and limit the write. Read a linear fractional delay L=fs/f including fixed one-sample transit. For radiated power p send √p to the bell pickup and √(1−p) times r^L back to the throat.

P050 changes partial. P177 moves a side hole. Here the terminal alone partitions energy at fixed length.

### P180-Core

Open FLARE to .9 after striking. The next bell emission rises relative to the returning wave.

Keep for shortening a sustained brass response. Reject complementary power sum outside 1±.00001 before loss or any pitch step from flare alone.

### P180-A

Modulate FLRCV +5 V from .5 while comparing THR and OUT. Tap the reflected branch after wall loss on a separate converter.

Prefer when patching the reflected wave separately. At .9 require THR/OUT=r^L/3. Reject a dry hit on THR before the first transit.

### P180-B

Set MOUTH halfway and raise SEAL during HIT. Multiply p by mouth transmission squared. SEAL forces p zero without bypassing wall loss.

Keep to store a muted breath for later release. Reject nonzero bell output while sealed or unity return after wall loss. At .9 reopened require .225 power.
