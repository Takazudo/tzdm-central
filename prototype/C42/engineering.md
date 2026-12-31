# Rooms · ceilings and windows

The [carrier](../C41/platform.md) sets electrical limits, calibration, gain, fault handling and per-frame reserves. Feed ≤.2 peak for comparisons. Dry is converted and aligned. P209 adds a mandatory wait to both legs. The other rooms leave dry undelayed beyond conversion. Control events alter future writes or crossfade old/new reads. An open clock retains the last beat, default 150 BPM. See [pulse acceptance](../C41/engineering.md#p201).

## P206

Each bank reads a pair of odd-spaced taps (near 821/1151, far 2063/3251 frames). Average them with one polarity reversed on the far bank. Write a shared state per pair. Apply the exchange matrix with rows (1−c,c) and (c,1−c) to the two averages. Then scale by NEAR and FAR before adding fresh excitation on near only. Read before writing. The mixing eigenvalues 1 and 1−2c never grow in magnitude. The largest row sum including gain ≤.85, valid even with delay differences and changing doors. Across a full longest-line turnover the silent-state peak contracts by at least .85 as a multiplier. A minimum FAR of zero deliberately mutes the far bank. Gate slew 5 ms. LOCK released returns to live gate. Allocate <8k words of 12k. Allow 8 taps ×90 cycles, 540 routing, envelope and guard plus 640 monitor cycles.

## P207

Quarter pulse at 80/120/150/200 BPM gives 750/500/400/300 ms. Last delay D=.10… .25 quarter. Early taps .2D, .45D and D with weights .4, −.3 and .3. Each new sample contributes to an impulse response weighted by age. Apply the descending splice weight to each early tap at its own age. Prime the diffuse send with a delayed copy rising across eight taps spanning the splice, weighted by adjacent differences of the rising cosine. Their sum is unity. Feed a 911/1361-frame half-sum with DEC ≤.75. LATE takes the resulting field. Thus sustained input has no gap in the late excitation. A constant-field crossfade test isolates the gain law, not perceived matching of unequal fields. Start with 4 ms width. On movement crossfade complete previous and next tap sets. Latest request waits. At most 1.25 ×187.5 +4 ms of history plus room and guards fits 30k words. Up to 26 integer taps ×32 +718 cycles control and mix. Reject audible steps, unbounded reader or rate-changing pitch on settled taps.

## P208

SIZE sets last floor time F. Read at .5F on L and F on R, then F+8+72h and F+11+72h ms respectively. Add opposite sway or common wander up to 3 ms. Minimum excess 5 ms. Latest 116 ms fits 7k words. Each output is .5 floor + .5 ceiling. ABS interpolates ceiling towards a 2 kHz one-pole low-pass. A sums L and R at .5 per wet output. For wind constrain lag slew to 2π × .3 × .003 = .00566 s/s. Limit source to 16 kHz and check interpolator images. Allow 8 reads ×90 plus 480 filter and mix plus 640 monitor cycles.

## P209

Require 20 ms prefix in RAM before the earliest swell. WAIT−RISE ≥20 ms. Use the prefix backwards in repeating 20 ms windows with complementary 2 ms overlap and a rising half cosine ending at WAIT. A 2 ms exit joins the delayed strike. Wet echoes every 60 ms starting after the strike with gain ≤.65 each pass. Capture events while busy are ignored through WAIT. Disarm removes only the swell in 5 ms. RST invalidates wet events and vetoes the present trigger. Re-arm on low then high. Change WAIT only by crossfading two dry reads when idle. 300 ms history plus two prefix windows and short echo fits 32k. Budget 6 reads ×100 plus 620 cycles contour and arbitration. Check the reverse seam separately with a bipolar ramp.

## P210

Use complementary 800 Hz one-pole low and exact difference. Peak command from SIDE with immediate attack and exponential 120 ms release, or AIR. High transmitted fraction clamp(POROS × envelope,0,1). WALL gets the remainder. Keep low at .3 through an independent bank. Low loop DEC, high .6 DEC. Each bank averages taps ROOM and 1.3 ROOM with opposite signs. No cross-feed. 2 ×52 ms fits 12k words including handover. Allow 8 reads ×90 plus 960 cycles for three filters, detectors, crossfades and limiting. Compare low/high recovery at matched starting RMS, then mute IN and require silence after the decay.

## Extra audio monitor

P206-A and P208-A need a third line. The [monitor budget](monitor.md) also applies to the C43 stereo alternatives.
