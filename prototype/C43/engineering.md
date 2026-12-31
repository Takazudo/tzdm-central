# Offset, displacement and hold

Use the [converter, loading, test levels and fault model](../C41/platform.md). P211 and P214 A include a [third monitor](../C42/monitor.md). No feedback except P211. Trim wet and dry to equal RMS at the test frequency, then inspect shape, I/Q sign and mono cancellation. For variable readers, band-limit to 16 kHz before the ring. Use 16-tap interpolated sinc with both guard ends checked. Require moving aliases below −50 dBc. Timing reserves include simultaneous changes. Real response is unmeasured.

## P211

Use a 383-tap odd Hilbert FIR centred at sample 191. For odd positive i use 2/(πi) × (.42+.5 cos(πi/191)+.08 cos(2πi/191)), negative mirror with sign reversed. Zero elsewhere. Align I and dry by 191 frames (4.075 ms). Upper = I cos θ − Q sin θ, lower with plus. Advance continuous θ by 2π × clamp(SHIFT+2·RATE,−30,30)/46875. Use 32-bit phase, ≤.000011 Hz increment. Snap calibrated detent to zero only within .05 Hz. At zero modulation and zero initial phase both match I. Returning to zero holds the reached phase. Require ≥45 dB image suppression over 440 Hz…16 kHz. Bass is outside that claim. A 440 Hz single-bin test gives opposite image ~−87 dBc. Absolute FIR sum 3.504. Bound scalar feedback by .2 × (1+3.504) < .901 even before clipping. Feed mean after crossfade through 20 ms delay. Circulation weight is DEEP × (1−cos phase)/2 (DEEP unity ordinarily). Exchange the weights between outputs. Start phase at zero. Dissolve RST or SWAP over 10 ms. Allocate 96 pairs ×8 cycles plus 582 for shifts, delay and crossfeed plus 640 monitor. History <1500 words before guard.

## P212

Quarter CLK at 80,120,150,200 BPM is 750,500,400,300 ms. Each accepted edge advances a log phase by RATE × STEP. See [dropout rules](../C41/engineering.md#p201). Hold the last notch through a missing edge. Re-lock period on two credible intervals. Short doublets never start a second glide. Advance over 5 ms, or GLIDE. Wrap phases p and (p+.5) mod 1. Each bank is two first-order all-passes at f=200 × 32^p Hz. Use a=(tan(πf/fs)−1)/(tan(πf/fs)+1), H=(a+z⁻¹)/(1+a z⁻¹). Interpolate coefficients inside |a|<1. Weight the first bank by sin²(πp), second by the complement. Blend PEAK/2 of that result with the remaining live reference. Retire at zero weight. Worst possible hidden-state seam against the preceding sample on ±1 bounded inputs is 2sin²(π × .375/234.375)<.000051. Compare squared error to an exposed ±1 replacement. HOME dissolves between full pairs for 10 ms. Budget eight sections ×100 cycles +820 for transitions and mixing. No long history.

## P213

Use an exponential low-pass with retention exp(−2π·SPLIT/fs). XCV multiplies frequency by 2^(V/5). Bound final 100…4800 Hz. Compute high = input − low before storage. Read both at 6 ms plus LOW·sin θ and minus HIGH·sin(θ+LAG) respectively. LOCK changes minus to plus over 10 ms. Delayed dry uses the same interpolator. At zero travel bypass split quantisation with one common read. Reject residual over one output LSB. Maximum lag 8 ms and slope 2π × .002 × 3 = .0377. Three 410-word guarded stores fit 2000. Allow three interpolations ×260 +560 cycles split and blend.

## P214

Apply SIZE as sinusoid amplitude. Rate spread clipped 0… .5. SYNC sets the target relative phase to zero along the nearest arc at ≤2 cycles/s. Suspend drift until coincident then resume. Rejoin within 250 ms. PHASE likewise ramps at ≤2 cycles/s instead of simultaneous correction. Maximum lag 13 ms (~610 words). Limit instantaneous displacement rate to 0.067 frame/frame even while resizing, costing additional settling time. Mono mean weights .25/.50/.25 or .5/0/.5 in PAIR. DIFF before MIX is .25 of first minus last in TRIO. Compare unequal physical bursts separately from unison. Allow three interpolations ×260 plus 530 slew and mix plus 640 monitor.

## P215

Use the same FIR and aligned dry as P211. Left = I cos φ + Q sin φ and right at φ+π/2. Step on each RATE-th quarter. Above tempo grid, hold and doublet rules apply. Predict step interval from last accepted quarter × divider. Commit a partial transition to completion before taking one queued step. On dropout complete then park. Phase advances π/2 in the selected direction over the non-dwell fraction with curve (1−cos(πu^BEND))/2. Minimum transition .1 ×300 =30 ms. No amplitude interpolation between opposite signs. SMEAR multiplies DWELL by 1−SMEAR. Test equal settled RMS within 1% using complete periods above 440 Hz, not arbitrary bursts. Budget 768 FIR +652 interpolation, clock and blend cycles.
