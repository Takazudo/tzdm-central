# Mode shapes · design screens

Plonk separates a strike from its sounding object. Here a moving load changes an already occupied mode, even with the jack silent. The SMR supplies the useful counterexample of six selectable bands. These intervals belong to a single object.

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

## P171

Can one gong pulse without detuning its centre? Set BASE 440 Hz, SPLIT 4 Hz, LOSS 1 s. Pulse HIT with IN quiet and listen at OUT.

Inject equal impulses into the even and odd axes. IN adds to both. Clamp separation d to 0…12 Hz. Rotate at f±d/2 with equal decay, read the mean. No carrier shift.

P046 moves the mallet along a bar. P187 rotates a sensor between reeds. Here pressure separates two frequencies under a fixed sensor.

### P171-Core

Double SPLIT mid-tail. The envelope speeds up from four to eight cycles per second.

Keep for a single-finger tremor with a pitch reference. At 438/442 Hz the absolute analytic sum must return in 250 ms and cancel at 125 ms. Reject >1 ms period error or centre movement above 0.2 Hz.

### P171-A

Feed BEAT +5 V, compare EVEN with OUT. Add 6 Hz before symmetric tuning. Route the lower axis separately to the second DAC.

Prefer for measuring a moving pair against one branch. Require 435 Hz on EVEN and ten maxima/s on OUT. Reject leakage of the upper tone above −50 dBc.

### P171-B

Set SOFT 20 ms and raise KILL with the next HIT. Latch the ramp length, scale both states linearly to zero. Inhibit input until KILL falls.

Keep as a hand choke when a hard cut clicks. Reject new energy while high or residual above −90 dB at 21 ms. Repeat at 1 ms.

## P172

Can a single partial survive a heavy load? Set TUNE 220 Hz, TIME 2 s and LOAD halfway. Send TRIG to excite OUT.

TRIG or IN excites three equal-amplitude modes in ratios 1, 1.59, 2.14. At x the extra loss rate is 12 sin²(mπx) per second for index m=1…3. Use equal pickup weights.

P046 changes strike amplitude by position. P191 moves a discrete mute. This mass changes continuous loss after impact.

### P172-Core

Drag LOAD off centre after 250 ms. Mode two leaves its node and starts losing energy faster.

Keep for drawing a hole in a tail. At centre divide out TIME after 250 ms. Require second amplitude 1 and neighbours below .051. At .25 require second below .051.

### P172-A

Set SIZE .25, hold POS at −2.5 V. Average loss weights at clipped x=.25 and x+SIZE=.5. The broad shoe straddles the node.

Keep when modulation must blur narrow nodes. Reject if second-mode extra rate is outside 6±.02 per second or fails to double with SIZE zero.

### P172-B

Raise WASH 100 ms into a strike. Monitor HIGH. Bypass only the extra losses without resetting state. Tap m=3 before summing.

Reserve for patches that need to recover the remaining bright tail. Over the next 100 ms HIGH must fall by 3±.1 dB and never jump up. Check absence of m=2.

## P173

Can touch alone change the pitch attack? Tune 220 Hz, BEND 100 cents, TIP midway and DEC 1 s. Alternate HIT peaks of 3 and 5 V into OUT.

Sense a HIT edge and take h=peak/5 from its buffered peak unless FORCE replaces that scan. Add h to both unit discs. Rotate ratios 1 and 2.76 about the pitch-CV root with excess cents BEND × squared lower magnitude. TIP crossfades pickups.

P046 changes colour on a bar. P185 shortens a segment on contact. This tine glides smoothly with stored strain.

### P173-Core

Alternate soft and hard strikes after full decay. Tension follows energy down to the same unbent root.

Keep for an accent that settles into tune. Initial offsets must be 36 and 100 cents within 3 cents. Reject either above 1 cent at 0.5 s.

### P173-A

Repeat identical 5 V HIT pulses after full decay, stepping FORCE from 0 to 5 V between them. Monitor ROOT. Replace peak estimate by 0.2+0.16 FORCE. Isolate the lower mode before TIP.

Prefer for sequenced accents independent of trigger shape. Require offsets of 4 and 100 cents. Reject a TIP-dependent level on ROOT.

### P173-B

Turn SAG to 120 ms and bring STOP high at 200 ms. Peak-follow squared magnitude with an exponential release floor. STOP clears discs and memory before accepting any strike.

Reserve for notes whose pitch should outlast their loudness. At 100 ms expect 43.46±1 cents after a full strike. Reject any held pitch residue after STOP.

## P174

Can the rim stay bright when the vessel tips? Set BASE 330 Hz, TAIL 1 s, FILL .5 and TILT centre. Strike HIT and monitor OUT.

Inject HIT or IN equally into two wall modes and lip. Low-pass tilt to u with 100 ms time constant. Wall ratios 1 and 1.46 multiply by 1−.2F±.06Fu. Lip ratio 3.1 stays fixed with half TAIL. Average the three.

P050 changes a pipe termination. P176 changes a cavity neck. Liquid inertia instead delays the wall tuning.

### P174-Core

Move TILT fully clockwise then return. Walls diverge with opposing slopes under a fixed lip.

Keep the delayed lean for one-handed phrases. After one time constant require u=.632±.005. Reject a first wall outside .74…1 times BASE or lip motion above .1 Hz.

### P174-A

Apply +5 V to FILLV and set WAVE 300 ms. Add fill before clipping, change the relaxation coefficient without resetting u.

Keep for independently timing fill and rocking. Fully loaded at 100 ms require u=.2835±.005 and first wall near 269.6 Hz for a positive tilt step.

### P174-B

Raise GRAB as a second HIT lands and monitor RIM. Zero the two walls and block their drive while leaving the separate lip feed live.

Prefer when the rim must answer through a palm mute. Reject wall residue above −80 dB or failure to retrigger 1023 Hz on RIM.

## P175

Can a single rim split into long and short petals? Set NOTE 220 Hz, RING 2 s and CUT zero. Pulse TRIG twice 100 ms apart into OUT.

Distribute TRIG plus IN over four discs spaced by 90°. Ratios 1+d×(−.06,−.02,.02,.06). Odd petals retain RING, evens shorten to RING/(1+3d). Average the four signed readings.

P048 connects separate sympathetic bodies. P171 splits a pair at common loss. These sectors acquire different lifetimes.

### P175-Core

Set CUT to one before the second strike. Four rotations preserve the first tail while even petals die sooner.

Keep for a chord whose inner balance changes after impact. Measure from the post-hit state. Over 250 ms require losses of 7.5 and 30 dB within .1 dB in their respective groups.

### P175-A

Set CUT .5 and patch +5 V to CUTCV. Listen to ODD separately. Clip depth after modulation. Feed petals 1 and 3 to the second DAC before the overall mix.

Prefer to split sustained and mixed decays between channels. Reject a missing 206.8 or 224.4 Hz line or either even petal above −50 dBc on ODD.

### P175-B

Set ANGLE 90° and hold MUTE over TRIG. Use nonnegative cosine weights (1+cos(θ−sector))/2 before injection. MUTE zeros even sectors first and vetoes their feed.

Reserve for a directional single-petal attack. Expect weights .5,0,.5,0 under mute. At zero degrees only petal 1 may respond.
