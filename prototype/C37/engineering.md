# String bodies · design screens

Rainmaker documents a short feedback path as a pitched string. Each string here has a specific boundary condition. A sliding bridge conserves total length, stiffness retunes one loop and two different obstacles act only on contact. Plonk’s separate exciter motivates the independent rake.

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

## P181

Can a bridge bend two pitches in opposite directions? Set TUNE 220 Hz, NOTE zero, LOSS 2 s and BRIDGE .6. Pulse PLUCK and monitor OUT.

Split total round-trip samples T=fs/f into L=xT and S=T−L. Add PLUCK or IN equally to two clipped writes. Use linear fractional reads and independent r^L and r^S returns. Pick up both reads equally. Both include all transit samples.

P047 plucks a charge chain. P177 blends tube reads. Both string intervals ring independently under one total length.

### P181-Core

Move BRIDGE from .6 to .75. Playing frequency drops from 366.67 to 293.33 Hz while the short string rises from 550 to 880 Hz.

Keep for contrary motion without extra CV. Reject |L+S−T| above 10⁻⁹ samples or S below 6.39 samples at the highest allowed root.

### P181-A

Apply +5 V MOVE at .6 and compare SHORT to OUT. Clamp x after adding .15. Take the short read before mixing.

Prefer for splitting the two lengths across a stereo field. Require 880 Hz on SHORT and reject long-string leakage above −50 dBc.

### P181-B

Set FELT ten per second and hold PEDAL during the second pluck. Multiply only the short return by exp(−FELT S/fs) unless the pedal lifts.

Keep to articulate the afterlength independently. After 100 ms require short amplitude ratio .368±.01 damped versus lifted. Reject any change in long loss.

## P182

Can pressure turn a quiet string into a buzzing one? Set BASE 220 Hz, FRET 1.5, PRESS .5, NOTE zero and TAIL 1 s. Drive IN with calibrated bursts and follow OUT.

Inject IN on the velocity axis of a complex fundamental. When displacement exceeds the gap, rotate at the stopped ratio for that substep. Couple the first axis to a second axis at 3f via an orthogonal rotation of angle .3×excess radians, then damp both. Read their mean.

P047 has a fixed release. P185 moves the contact point continuously. This fret abruptly selects one fixed stopped distance.

### P182-Core

Compare normalized peaks .4 and .8. Only the louder pass touches the fret.

Keep for a discontinuous dynamic threshold. Reject any contact below .5 or a missed first positive .8 crest. With excitation removed require nonincreasing norm.

### P182-A

Feed HAND +3 V at the quieter peak. Listen at BUZZ. Reduce the gap to .2. Subtract pre-contact from post-contact upper displacement before decay.

Prefer as a contact detector for external playing. Reject a silent contact monitor at .4 or any monitor feed at zero pressure and .4 peak.

### P182-B

Begin with LIFT down. Sweep SOFT to .05 loss, then select UP on LIFT. Use a contact-only multiplier 1−loss×excess after rotation. UP bypasses contact, DOWN enables it.

Keep as a way to withdraw the obstacle mid-note. At .8 peak and gap .5 require .985 amplitude gain in the soft setting, unity when lifted, before common loss.

## P183

Can a wound string grow brighter without moving its root? Set ROOT 110 Hz, VOCT zero, TIME 2 s and WIND zero. Trigger PLUCK and check OUT.

Use four dispersive travelling components. Mode n has effective round trip fs/[nf√((1+Bn²)/(1+B))]. Accumulate the corresponding phase in complex coordinates, with r per sample. This compensates the fundamental and avoids interpolation loss. PLUCK plus IN enters with sin(nπ/5) weights. Average the four displacements.

P047 changes a charge path. P192 relocates entire bands. This string stretches only upper partials by a stiffness law.

### P183-Core

Move WIND to .004 during decay. The fourth rises while the root holds.

Keep for changes in perceived stiffness without bass drift. Reject root shift above .1 Hz or a fourth outside 452.96±.2 Hz at 110 Hz.

### P183-A

Set WIND .002 and patch −5 V WINDV. Monitor AIR. Clip B before compensation and isolate the fourth component on DAC R.

Keep for separating upper string motion. Require 440 Hz on AIR and no fundamental above −50 dBc. Reversing CV must restore stretch.

### P183-B

Set PICK halfway. Set DAMP to +5 V before the second strike. Replace fixed pick position by the selected fraction. Apply the damper before propagation, including freshly injected energy.

Prefer for alternating palm and harmonic attacks. At midpoint require no new even energy and −60 dB over the next 100 ms on an isolated odd component.

## P184

Can the hand change tuning halfway through a chord? Set ROOT 220 Hz, RATE 50 ms, DAMP 2 s and PEDAL zero. Pulse STRUM and monitor OUT.

Launch a six-position rake over ratios 1,9/8,5/4,4/3,3/2,5/3. At each impact latch that string’s pitch, adding PEDAL on odd positions only. Inject one impulse plus IN into the selected string, keep its feed until next step, and average the six rotations. Restart the cursor on a new STRUM without clearing tails.

P048 relies on sympathy. P176 schedules air impulses. The harp stores separate tuning decisions for already struck strings.

### P184-Core

Change PEDAL to +2 semitones at 75 ms. Strings 3 and 5 rise. String 1 retains its old pitch.

Keep for mid-chord harmony changes. Reject movement of string 1 before it is struck again or any pedal shift on even positions.

### P184-A

Send CLK 30 ms after STRUM and every 30 ms thereafter. Count STEP. First clock suppresses automatic stepping until the next STRUM. STRUM wins a coincident clock.

Prefer to align the finger with an external clock. Require six clicks at 0…150 ms, no automatic strike at 50 ms and no seventh click.

### P184-B

Select REV then pulse STOP at 110 ms. Latch direction at STRUM. STOP cancels the cursor and drive without clearing the existing states.

Keep for a descending partial rake. Require only indices 6,5,4. Reject either a fourth strike or truncated prior decay.

## P185

Can the pitch bend only at a crest? Set TUNE 220 Hz, NOTE zero, CURVE .2, BREAK .5 and LIFE 1 s. Send a burst into IN and follow OUT.

Drive a complex string and detect positive excess e=max(0,x−gap). Rotate at f/(1−CURVE e²). Couple to a 2.5f jaw with orthogonal angle .3e and loss 1−.05e. Use two half-frame contact steps, halve angle and use square-root loss. Read a 3:1 string/jaw mix.

P049 continuously feeds a bow. P182 has a fixed stop. Here the effective length varies quadratically only during contact.

### P185-Core

Compare positive .9 and negative −.9 crests. Only the positive side reaches the jaw.

Keep for a pitch arch within each cycle. Require positive ratio 1/.968 and negative ratio one. Reject increasing joint energy on any unforced substep.

### P185-A

Set CURVE .125 and add SHAPE +5 V. Monitor EDGE. Clip curvature to .25 and route jaw displacement before summation.

Keep to inspect the grazed component alone. At .9 crest require .96 length fraction and a jaw contribution. Reject a jaw response to a fresh subthreshold burst.

### P185-B

Set MASS for .1 and raise PUSH to +5 V. Clamp gap to 0…1 after subtracting .05 per volt. Heavier contact rotates less at the same displacement.

Reserve for pressure-controlled grazing on quiet material. At .45 crest require .02 rad total for a frozen step and no transfer at zero push. Reject excess energy.
