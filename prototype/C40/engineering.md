# Contact resonance · design screens

Plonk distinguishes an exciter from a resonating object. Here a finite rebound, slip, bead collision, sheet contact or retained clapper decides when excitation ends or can be heard again. The SMR’s pitched impulse response provides a comparison for independent rails.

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

## P196

Can a roll come to rest without a final burst? Set SIZE 220 Hz, SLOPE one, BOUNCE .5 and RING 2 s. Pulse DROP and follow OUT.

DROP creates one unit-speed impact, replacing any pending flight. IN separately drives the first rail. Advance a fractional rail address modulo three, striking floor(address) at ratios 1,1.4,1.8. For incoming speed v and restitution e retain ev and inject .5v√(1−e²). Cap the struck magnitude at √(old energy + injected energy) after addition. Next gap is 200ev ms. Stop when ev<.01. Read the mean.

P046 selects a place once. P198 has independent bead clocks. Here a single decreasing flight interval owns the rhythm.

### P196-Core

Follow the first three bounce gaps after DROP. The gaps halve and the occupied rail cycles.

Keep for an accelerating roll with a finite end. Require 100,50,25 ms and exactly seven impacts at .5. Reject any event after termination or growing total energy.

### P196-A

Hold TILT +5 V and monitor HIT. Clip stride to two, emit one auxiliary click per accepted impact before the rail mix.

Keep for triggering a separate rhythmic comparison. Require indices 0,2,1 and seven clicks. Reject any extra click when the speed threshold suppresses a flight.

### P196-B

Set FELT .1 and send CATCH after 90 ms. Subtract felt before bounding restitution to .05… .8. Catch wins over DROP and removes only flight energy.

Prefer to lift the marble while retaining the struck rails. Expect impacts at 0 and 80 ms, none at 112 ms and uninterrupted rail loss.

## P197

Can a stationary hand silence friction without muting the bowl? Set BASE 220 Hz, GRIP .125, SPEED one turn/s and DEC 2 s. Hold RUB and monitor OUT.

IN drives one axis. Under RUB accumulate travelled turns. On threshold subtract one threshold, rotate the two complex states by π/6 and add a .1 bounded impulse along the current rim angle. Modes use ratios 1 and 1.013. Average both. Clear strain on lift. A stationary contact supplies no work.

P049 applies a bow to a mode. P187 rotates a pickup. Here each slip changes the stored polarizations.

### P197-Core

Stop SPEED during sustained RUB. Eight slips per second stop as soon as motion stops.

Keep for a controllable transition from rubbing to free decay. Require zero slips from rest at zero speed and no energy growth after motion ceases.

### P197-A

Add RATE +2.5 V and monitor SLIP. Clamp speed after offset and tap the slip event before injection.

Prefer for measuring the cadence independently of pitch. Require 16 clicks per second at two turns/s and no click for partial strain.

### P197-B

Set WET .075 and apply BRAKE at 350 ms. Increase threshold to .2 turns. Brake clears accumulated travel and blocks rubbing while held, leaving stored sound.

Keep for interrupted wet-finger gestures. Require one slip at 200 ms and a full .2 turn before another after release.

## P198

Can a dense shake leave the same decay as a sparse one? Set ROOT 220 Hz, DRAG 10 ms, DENSE four and TAIL 1 s. Pulse SHAKE and monitor OUT.

Schedule four rebounds per selected bead j=0…N−1. At shake latch N. For each event update seed u=(17u+43) mod 256 from default 1. Schedule round k at (8k+j+u/512)×DRAG ms. Inject .4×.6^k into ratio 1+.13j. IN also drives bead zero. Read all eight at fixed 1/8 weight. New SHAKE replaces pending events.

P048 sustains other bodies by coupling. P196 follows a single flight. This curtain schedules many independent finite sequences.

### P198-Core

Double DENSE to eight and repeat. Event count doubles while individual post-impact decay stays fixed.

Keep to separate impact density from decay. Require 16 then 32 events and −60 dB after one second on an isolated tail. Reject queue growth on retrigger.

### P198-A

Apply DENS +5 V and listen at LAST. Clip count at eight. Route only the last selected bead, including its four scheduled strikes.

Keep for contrasting a single bead with the curtain. Require ratio 1.91 at maximum and four direct excitations. Reject monitor reassignment before the next SHAKE.

### P198-B

Set SEED 42 and apply RESET between two shakes. Latch the chosen seed on RESET, clear queue and modal state and veto simultaneous SHAKE. Otherwise advance the generator across shakes.

Prefer for precisely repeating a collision texture. Require identical time lists following equal resets, a different list for 43 and no stale events.

## P199

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT.

Add excitation to the membrane at f. At each half frame measure compression d=max(0,x−gap) before exchange. Until separation d=0, remember the greatest compression m seen so far, initially zero. Rotate the two complex axes by .4 max(0,d−m) radians, then update m=max(m,d). This transfers motion to the sheet at PAPER×f as the membrane pushes deeper. Recession and an unchanged crest transfer nothing. For a calibrated displacement trace the sum of the rotation angles is .4 times peak compression. A free membrane can peak lower after coupling. Dampen sheet four times faster than membrane and average both displacements.

P046 changes the initial spectrum. P182 changes a stopped frequency. This membrane keeps its frequency and hands motion to another object.

### P199-Core

Compare .4 and .8 normalized crests using calibrated 220 Hz displacement traces at the contact input. Only the higher crest excites the paper.

Keep for velocity-dependent paper noise. Require .12 rad total by the .8 crest and none at .4, within .0001 rad at 96 kHz. Reject growth in joint energy or further transfer on recession.

### P199-A

Patch GAPCV −3 V at the .4 crest and take FLAP. Clip shifted gap to .2. Read the sheet separately before mixing.

Prefer for monitoring first contact under quiet drive. Require .08 rad cumulative transfer for a calibrated .4 crest at 220 Hz within .0001 rad at 96 kHz and an isolated 660 Hz free sheet response. Reject feedthrough at a gap of one.

### P199-B

Set FLEX .6 and clamp over a .8 peak. Release without a fresh crossing. Clamp zeros paper and blocks rotation. Mark any contact during clamp as suppressed through release until d=0, even on a rising stroke.

Keep for silently discarding a selected accent. Reject a catch-up tap on release. The next fresh calibrated .8 crest at 220 Hz must accumulate .18 rad within .0001 rad at 96 kHz.

## P200

Can a clapper be caught and released after the hand leaves? Set NOTE 220 Hz, CATCH .6 and TIME 2 s. Pulse HIT then FREE and monitor OUT.

Inject HIT or IN on clapper velocity at f. On a rising absolute displacement crossing store signed displacement, discard velocity and silence the clapper. While held reject new drive unless FREE arrives first. On FREE rotate the pair (stored value, current bell) by π/4 into clapper and bell at 1.6f. Clear storage and inhibit recapture until below threshold. Read both moving axes at half weight.

P048 moves energy through a bridge. P195 holds spinning bands. This catch stores a static displacement and discards velocity.

### P200-Core

Send FREE together with another HIT. Release into both axes before adding the new drive. FREE vetoes capture that sample.

Keep for a deliberate pause between hand and bell. With no new input require monotonically nonincreasing energy including storage. Reject a lost simultaneous hit or release twice from the same store.

### P200-A

Pulse LATCH at .4 displacement below the normal threshold. Monitor HELD. Force capture after injection unless FREE is high. Map absolute stored displacement to pilot amplitude.

Prefer to catch a quiet crossing on command. Require .4 on the monitor until FREE and zero afterwards. Reject a velocity-dependent stored value.

### P200-B

Set BLEED two per second, wait .5 s then apply CLEAR with FREE and HIT. Multiply storage by exp(−BLEED/fs) each sample. CLEAR wins and zeros both axes and storage.

Keep for fading a delayed release to silence. Require .36788 of initial displacement just before clear and zero energy afterwards. Reject any simultaneous retrigger.
