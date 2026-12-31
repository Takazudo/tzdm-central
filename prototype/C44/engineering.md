# Nonlinear comparisons

Follow the [electrical and fault budget](../C41/platform.md). No return recirculation. Use DC-free bipolar ramps, irregular bursts of unequal height, one impulse, opposed legs and silence. Compare equal RMS shapes after removing only declared delay. Drive at low level first. Peak saturation is a failure if sustained at nominal settings.

Use 4× for P216, P217, P219 and P220 through two 2× Blackman-windowed 47-tap halfbands in each direction. Coefficients and stopband test in test.py. Interpolation gains ×2 each, decimation unity. Limit programme comparison to 15 kHz. Delay the dry and clean references by 2 × (23/2+23/4)=34.5 input frames using the matched linear bank, additional 0.736 ms. Maintain running filter state across switch changes. Crossfade alternate nonlinear terms for 5 ms with shared filters. Use a 5 Hz DC servo after fixed subtraction where needed. A sampled stopband maximum .000155 at ≥.34 cycles/sample cannot prove absence of nonlinear foldback. Compare folded bins to a 16× reference sweep. Reject >−50 dBc at nominal operation, report harsh endpoints separately, and withdraw settings that exceed input crest or deadline limits.

Symmetric halves use 12 paired noncentre products plus centre per polyphase evaluation. Charge 6 ×13 ×6 cycles =468 per active leg for the two rate changes both ways. Reserve another 468 for a reference or stereo leg. Use a bounded lookup for tanh. Remaining frame allocations cover transitions, state, summation and auxiliaries. Six stages of 47 words per channel plus guards fit 1024 words. Keep extra programme memory absent on P218. All timing limits require implementation and measurement later.

## P216

With u=GAIN·x plus bias, each stage subtracts sign(u)·max(0,|u|−T)·(1−KNEE) times fractional engagement. Thresholds .75, .50, .25. STAGE + ACC/5 is clipped to 0…3. Use 32-bit fractional accumulation with 4 integer magnitude bits. Subtract the same transfer at silence. PRE is GAIN·x/4. Keep input small enough to avoid clipping the untamed path. Allow 924 cycles after conversion filters including duplicate evaluation under bias and even curvature.

| Active stages at KNEE .5 | .10 | .30 | .55 | .80 |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | .5 |
| 2 | 1 | 1 | .5 | .25 |
| 3 | 1 | .5 | .25 | .125 |

The table samples local slope at the input magnitudes shown. Negative half mirrors positive without bias. With EVEN subtract the resulting long-term mean. Require idle below .001 after 250 ms.

## P217

Low is a one-pole at SPLIT, high = x−low. Use a rectified KEY envelope e with 2 ms attack and 80 ms release. Form ASH × (1−SAG·e) × [tanh((1+2e)high)−high]. At zero key explicitly bypass the nonlinear term so GRIT is zero. Mix into low plus CLEAN × high, CLEAN unity except in KEEP. A low-only control test isolates the linear branch. High harmonics can still intermodulate into bass. Reject measurable key bleed. Allocate 844 cycles beyond rate conversion for crossover, trajectories and summation.

## P218

512 cells at 1 kHz give 512 ms recurrences. Debit .2 × WEAR × min(1,DRIVE × peak) × (1+WORN/5), cap .8. On each visit decay prior damage by exp(−elapsed/HEAL). Apply HEALV factor 2^(V/5). WASH quarters time and prevents new debits. Include ±GAP neighbours with wrap. Interpolate two adjacent gain cells every audio frame and smooth over 2 ms. Gain 1−damage can never generate a signal at zero input. Store 512 16-bit losses and 512 32-bit last-update counters. Handle elapsed counter saturation as full recovery. No oversampled drive stage. Detector only. Check modulation sidebands with a 15 kHz input. Allow 17 updates ×48 cycles with decay table plus 424 scan and slew.

## P219

Threshold T=.75−.1·FOLD volts interpreted as a normalized threshold with FOLD supplied in volts. For a magnitude m>T map excess z to z(1−SOFT)+SOFT·z²/(z+.1). Mirror signs after folding the adjusted magnitude into a triangle between ±T. Subtract the same adjusted linear magnitude. Keep exactly zero when m≤T. Scale by .2 × DEPTH before rectification and DC removal. DIFF precedes the one-pole TONE. Outside a gap wait for filter decay before testing the null. Allow 924 additional cycles for triangle, shaping, subtraction and tone.

## P220

IN dry to L, AUX dry to R. Max absolute input drives a 1 ms attack and REL release peak, clamped to unity. BIAS multiplies left detector only. Rail = 1−SAG × peak. Saturated wet per leg is rail × tanh(DRIVE·input). Moving LINK crossfades two detector gains, never the programmes. At 60% depth a full left attack lowers right gain to .4 of unloaded. RAIL high at rest is intentional. Reject direct left waveform with right unplugged. Allow 1074 cycles beyond rate conversion for simultaneous attack, link and two saturators.
