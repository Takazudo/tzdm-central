# Conversion, timing and risk ledger

**Physical hold. No firmware. Bench, listening and hardware tests NOT RUN.** Read the signal path in the option report with its instance CSV and [receipts](receipts.json). Use the two-board [C28 derivation](../C28/engineering.md) through Power and heat for the unchanged input, load, clock, coupling, converter, protection and thermal models. No switched scan, dynamics, external storage or signed ADC inputs here. The spare −REF contact stays insulated at the front. Count both mating halves for every three conductors including supplies. Return all grounds to engine common. Keep lamp and switching currents away from scan ground. Reject >1 mV differential ground error.

## Physical limits

Supply at ±12 V, protected ±11.3 V required. Reject if either falls below magnitude 11.3 V. Use C28's 38 mA VA and 58 mA pre-LDO allocations through two 80% efficient bucks, 52.75 mA combined rack demand before direct loads. Require 4.50…5.30 V VA and 3.10…3.35 V digital. Budget 50 and 69 mW buck loss and 90 mW LDO loss. Reserve 1 mA per OPA4191 quad and comparator pair, 1.2 mA reference idle, 2.31 mA lamp, 7/8 mA dynamic sourcing/sinking and the option's reference load. Require <96 mA each rail at 50 °C (80% of a provisional 120 mA hold), verify start surge and simultaneous converter, lamp, full-rate and load stress. Thermal resistance of the installed assembly, exact PTC curve, startup and processor current are unresolved. No compensating removal of active or parked parts.

Every unpatched input grounds through TN. Source ≤100 Ω. Use 1 MΩ and 4.7 kΩ plus BAV199 before analog followers. Gate collectors instead use the C28 LM393B network, nominal thresholds 1.83/1.51 V. Require ≤0.5 or ≥3 V with 1 ms high and low minimum. Qualify two 8 kHz samples, rearm on two lows. Contacts require eight agreeing scans. POS.1 is isolated high, POS.3 grounded low, labels in this order. Wiper pin 2 rises toward pin 3 on upright tracks, pin 1 grounded, B positive, E sensed through 2.2 kΩ, L open. Check unpowered injection, clamps and faults separately. At 12 V the input arm alone can inject 2.58 mA. A 24 V opposed source dissipates 0.388 W into a minimum 1.485 kΩ. Remove faults immediately. No continuous short rating.

All outputs have local feedback and 1.5 kΩ series into ≥100 kΩ and ≤1 nF. At 100 kΩ expect 0.98522 gain. AC uses PCM3060PWR in hardware slave mode with dormant inputs AC grounded and dormant outputs zero words and open pins. ADC at 3 V peak gives 0.4 FS nominal with 10 kΩ internal load. Normalize by that measured gain. Use converter decimation with 39.8 kHz input RF pole and reconstruction with 82 kHz feedback pole. DAC negative multiplier 15/22, AC recovery −2.2 gives +3 V peak unloaded. Calibrate each leg at 1 kHz. Require ≤2% loaded residual, verify stop-band rejection and DC recovery. Analog poles alone cannot guarantee rejection. Suppress new sines above 16 kHz, interpolate a 2048-point sine table with uint32 wrap, smooth gain changes over ≥32 samples. Sweep worst modulation and reject folded components above −60 dBFS. No guarantee for arbitrary wideband inputs.

DC inputs use dedicated 10 kΩ pairs, 10 nF reservoirs and BAT54S clamps. Maximum ideal input 2.5 V. One nominal 12-bit step represents 1.57 mV input but 9 ENOB implies about 12.5 mV. Use endpoint calibration, average steady channels and reject >20 mV error or saturation. Direct settling estimate 5.05 kΩ × 10.5 nF × ln(8192) = 478 µs. At 48 MHz ADC clock take a discarded 2 µs conversion, 16 µs idle and another 2 µs conversion per pin every ms. Verify charge memory <1 code over channel permutations. Hold CV stable 2 ms before an edge. Inputs use last complete scan.

DC outputs bypass the codec. Gate GPIO high drives gain two, nominal 6.416 V open. CV uses 120 MHz / 1024 PWM, two isolated 4.7 kΩ × 10 nF poles and gain two. At 117.19 kHz attenuation is 1/(1+(2πfτ)²) ≈0.000834. First harmonic bound 3.42 mV peak and total harmonics <4.2 mV under ideal edges. Step 6.27 mV nominal, 0.1% step settling within 0.45 ms. At 100 kΩ nominal 5 V needs 0.791 duty. Trim zero and slope at actual load, verify ±20 mV including ripple, jitter and rail movement. A changed load can lose 74 mV at 5 V, so reject without recalibration. Check edge slew, startup and PWM intermodulation. GPIO labels and converter slots are in the option diagram and package ledger.

## Scheduling contract

Retain 120 MHz and 46,875 frames/s from a common 12 MHz reference, GP0/1/2 = 12 MHz, 3 MHz and frame clock. GP3/4 in/out, GP5 reset. One synchronous PIO with two 32-bit slots per frame, 24 significant bits. Use one core. Gross deadline 16 samples = 341.333 µs = 40,960 cycles. Reserve 1,600 DMA and I²S service, 3,200 event and scan scheduling, 2,400 latch and release, 4,800 stalls and interrupts each block. Allocate four cycles per scalar arithmetic, branch or lookup including associated traffic as a screening hypothesis. Slice batch work across all blocks of the next hop. Double buffer state, commit atomically, permit only one pending update, retain older complete result until then. A missed deadline invalidates output and restarts qualified-low acquisition. These are operation ceilings and rejection budgets, never measured execution times. Profile worst branch, bus conflicts, hot restart and lock loss before relying on the result.

Reserve stripe A (256 KiB) for 64 KiB hot code, 8 KiB tables, 8 KiB stacks, 8 KiB latches and seeds, 8 KiB transition voices plus listed work area. Stripe B (256 KiB) holds 32 KiB secondary code, 16 KiB parameter tables, 8 KiB alignment, 8 KiB queued transitions and listed history. Two separate 4 KiB banks hold stereo DMA (2 directions × 2 buffers × 16 frames × 8 bytes = 512 bytes plus descriptors) and interrupt stack. Cap the flash image at 512 KiB of 2 MiB, no live writes.

## Oscillator ledger

Every active oscillator uses 32-bit modular phase, linearly interpolated binary32 sine values and continuous ramps. Derive frequency from ROOT or FREQ × 2^VOCT when present. Hold pitch inputs within the calibrated envelope. Twenty millivolts at 1 V/oct already corresponds to 24 cents. Reject as a precision source if settled pitch error exceeds five cents (4.17 mV), even when the coarse scan passes. Test above the highest intended note and suppress over-band voices. For the orbit axes choose a band-limited table with only harmonics below 16 kHz at the highest speed in its octave. Hold the last pair until replacement is ready. P242 gates can merge at rates over 500 Hz. Keep the 1 ms high timer non-retriggering and require 1 ms low before the next pulse, discarding faster laps. For FM limit changes of the complete phase displacement as well as depth. On a ratio or skew change fade depth down before applying the new orbit.

P241, P243–245 use at most eight 64-byte voice states in stripe A and 64 event records of 32 bytes in B, with the balance reserved for glide and pending relationships. P242 keeps two 256-point complex transform scratch planes, coordinate tables and cumulative lengths in A. Two generations of two binary32 axes and indices occupy less than 12 KiB in B. One complete table build can take two 512-frame hops including latch delay. Phase lock and glide acquire over the stated time constants.

## P241

Can I keep a common tone still while the chord changes?

Cycle (0,4,7), (7,0,5), (9,5,0) semitones. For each of six permutations minimize sum of absolute semitone moves, ties by original destination indices. Apply SPREAD to the greatest target before matching. Interpolate from current pitches by BRAID and slew each phase increment. MAX chooses largest cost instead. FOLD scales distance to median by 1−FOLD. BASS takes the lowest glide target through a separate sine.

P015 divides clocks and P235 remembers measured intervals. This preserves oscillator identity across permutations.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 480 operations (6 permutations × 60 plus 120 tie and commit operations). Add 128 operations per frame (four sine voices × 28 plus 16 gain operations). Reserve 8 KiB in stripe A and 8 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Step once while opening BRAID. | Prefer for common tones because two voices need no movement. | Minimum one semitone instead of thirteen. |
| A | Clock HOME on the second chord and monitor BASS. | Choose for bass anchoring because its output follows minimum pitch. | Destination zero and bass at root. |
| B | Set MAX and sweep FOLD to full. | Reserve for exaggerated movement because the minimum guarantee is intentionally removed. | MAX cost at least fixed and full contraction gives unison. |

## P242

Can an asymmetric orbit keep moving at constant speed?

Sample 256 points of (cos t + SHAPE cos 3t,(1−ECC)sin t). Clamp total ECC to 0.8. Shear then rotate and normalize by maximum radius. Close with point zero. Accumulate Euclidean chord lengths and use a monotone cursor to invert that table at 256 equal distances. Reverse phase direction only in REV. Crossfade an antialiased pair of tables after construction.

P028 draws a one-dimensional ramp. P245 modulates a carrier. This exports both coordinates of a constant-distance trajectory.

Window 256 and hop 512 frames. At 46,875 frames/s the update rate is 91.553 Hz. The worst hop allows 90000 operations (256 points × 120 plus four transforms × 12288 and 10128 staging). Add 160 operations per frame (four interpolations × 28 plus 48 for rotation and gains). Reserve 32 KiB in stripe A and 24 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Raise ECC while sweeping SHAPE. | Prefer for motion studies because the turn does not stall. | Close within 1e−9 and equal target distances within 1e−9. |
| A | Add full ECCCV and observe LAP at 55 Hz. | Choose for synchronized scans because the extra pulse distinguishes full circuits. | No false LAP and vertical radius remains at least 0.2 before normalization. |
| B | Set REV and SKEW 50%. | Reserve for mirrored motion because handedness changes independently of the shear. | Unit shear determinant, orientation reversed and same first point. |

## P243

Can a counter change a single partial even on wrap?

Advance n modulo 2^BITS. Compute g=n xor (n shifted right by one), then m=g xor previous. For each set bit retrigger the corresponding harmonic at bit index plus one with a 32-frame attack and 50 ms release. BIN uses n directly. SLEW overrides release. Normalize by BITS. First external edge selects clocked mode until SEED, suppressing free ticks.

P018 accumulates charge and P251 grows cells. Here transition bits select pitched partials and a Gray cycle changes one.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 480 operations (8 mask updates × 48 plus 96 rearm operations). Add 216 operations per frame (8 phases × 25 plus 16 for normalization). Reserve 8 KiB in stripe A and 8 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Sweep BITS then leave a whole cycle. | Prefer for sparse articulation because adjacent masks are one-hot. | Every Gray xor has population one. |
| A | Patch CLK and use CARRY as a downbeat. | Choose for phrase endings because missing edges stop advancement. | One CARRY on resumption and none during the pause. |
| B | Choose BIN and raise SLEW. | Reserve for clusters because a carry enables multiple harmonics. | Eight changed bits and normalized peak ≤1. |

## P244

Which reference wins when two pulses disagree by half a turn?

Timestamp positive crossings with ±0.05 hysteresis on decoded audio and accept 55…1760 Hz. Extrapolate phases for two periods. Form z=(1−w) exp(iA)+w exp(iB) at the selected ratio. If magnitude below 0.05 decay correction toward zero. Else wrap angle(z)−phase and clamp correction to ±10% of ROOT (PULL replaces limit). Low-pass with LAG. Use a sole surviving reference at full weight, free-run after both expire.

P012 predicts clock events and P248 measures tuning. Here an oscillator steers by circular phase disagreement.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 720 operations (two predictor updates × 200 plus 320 circular lookups and saturations). Add 132 operations per frame (crossing checks and interpolation 92 plus 40 sine and slew). Reserve 8 KiB in stripe A and 8 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Sweep LOCK through halfway. | Prefer for duelling clocks because contradictory targets have an explicit dead zone. | Correction tends to zero without a discontinuity. |
| A | Reset at the second edge and monitor ERROR. | Choose for debugging phase because the magnitude tap exposes disagreement. | ERROR clears after two stale periods. |
| B | Set HOLD and PULL to zero. | Reserve for manual capture because HOLD deliberately ignores new targets. | Reclamp retained correction immediately to zero. |

## P245

Can the orbit sharpen while the mean note stays put?

For inner phase u = ratio × carrier phase use m = sin(u + e sin u), e=0.3 by default. TWO averages m with its π-offset partner. Add Dm to unwrapped outer phase. Limit D to min(request,0.8/(ratio(1+e))) and slew depth by ≤0.05 carrier increments per sample. Decay D after GATE. MOD exports the bounded orbit before depth. Suppress modulator products above the guard band by reducing depth to zero above carrier × ratio = 4 kHz.

P211 shifts incoming audio and P242 draws a planar path. Here a second phase bends a newly generated pitch.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 512 operations (two orbit bounds and envelope LUT ≤512). Add 172 operations per frame (five sine lookups × 24 plus 52 slew and phase operations). Reserve 12 KiB in stripe A and 12 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Raise depth during regular gates. | Prefer for pitch-centred attack because the periodic displacement averages to zero at constant depth. | Mean increment equals carrier within 1e−9 and minimum stays positive. |
| A | Apply DEP 5 V and monitor MOD separately. | Choose for phase reference because MOD is present before gating. | Peak phase step ≤1.85 carrier increments. |
| B | Set TWO and increase SKEW. | Reserve for asymmetry because opposite orbits cancel at zero eccentricity. | Opposite sum nulls below 1e−12 at zero and stays bounded at maximum. |
