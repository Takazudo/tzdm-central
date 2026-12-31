# Echo motion · operating envelope

Read the [carrier and common conversion budget](platform.md) with each circuit. Use bipolar test ramps and silence alongside a unit impulse and two unequal bursts at offsets 3 and 19. Compare RMS-normalised shape away from the clip limit. A tap after gate or MIX must fail where it should be independent.

## P201

Clock for P201 and P203 is one rising edge per quarter, 80…200 BPM. Intervals 750, 500, 400 and 300 ms at 80, 120, 150 and 200. Divide by 4, 2 or 1 from low to high in equal thirds. At open start use 150 BPM. Ignore edges closer than 300 ms, retain prior period through silence or one ambiguous interval. Accept two intervals within 2%, clip mean to 300…750 ms and crossfade all affected taps. Drop pending interval over 750 ms. A real halving of tempo needs the second consistent interval. A spurious in-band edge may cost an extra interval. Require eventual relock. Delay frames 3516…35156 rounded, reserve three 35,333-word lanes. Old and new readers use the same writes. The three-way cycle gain ≤.7³. Worst coherent peak bound 1/(1−.7)=3.334 before return limiting. Compare settled generations on either side of a change. The transition can briefly produce a double image. CUT affects both pan weights, not LAP or circulation. No pan-dependent dry attenuation.

## P202

Use one 32,000-word store. Nominal separation 3,750…18,750 frames. In 1 ms steps request writer rate .25…1.25, slew over 5 ms or DRAG. Let r be writer speed and h separation. Limit reader rate to min(1,r+(h−64)/(46.875·slew_ms)) during braking. Clamp each actual separation update to [64,31936]. Freeze relative motion if a further step would violate that interval. SLIP holds the reached separation after speed matching. For a smaller target, slow the writer to .75 until aligned. Worst recovery from the lower guard to full TIME costs 18686/.25/46875 + two 80 ms slews <1.76 s. Reject over 3 s. Reserve 32 words per side for interpolation. Restrict wet bandwidth to 3 kHz before slow writing, because .25× effective sampling leaves Nyquist 5.86 kHz. Propose two cascaded low-pass biquads plus 32-tap windowed-sinc rate conversion. Verify folded images at rapid movement. Charge 2 × 32 × 12 cycles + 400 filter and cursor + 392 guard and mix = 1560.

## P203

Two 35,500-word lines plus 1,172-word LATE tap fit 73,000. Skip and fill never enter the loop. The .5 impulse test returns 1, 0 and .25 after 200, 400 and 600 ms at 150 BPM. Even TAP remains .5. Half FILL restores .25 at 425 ms in LATE. RESET invalidates both lines after a 5 ms fade and blocks writes until clear. P201 and P203 budget up to six interpolated reads at 95 cycles each, plus 510 routing and guard, with 170 more for pan and LAP on P201.

## P204

A 500 ms line needs 23,438 frames. SHIFT delays a command, never the dry leg. One deadline, replaced by the latest until active. Widening EDGE cannot exceed half the gap. At closed permission the next write is g·history. A previous .4 peak becomes .2 at .5 feedback despite a fresh .6 attack. Inversion swaps the raised-cosine permission. MASK follows the permission when input magnitude exceeds .01 with 40 ms hold. Budget two readers ×95, 240 timer and taper, 520 feedback, clipping and MIX.

## P205

Six 11,719-word stages plus guards fit 72,000. Clear each filter at onset. Retention exp(−2π·BITE/46875) per sample, with BITE expressed in Hz after the decreasing knob map. Final validity is half-open, e.g. three stages ×120 ms + 80 ms = 440 ms. No value at 440 ms. Each stage envelope applies a 5 ms half cosine ending at its last valid word. Changing TIME, LIFE or cutoff affects the next train. Core and A rearm with a 5 ms retirement, B overrides. Reject a second onset without rearming. Budget 6 × 180 cycles including filtering, validity and taper plus 460 detection, mix and arbitration.
