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

Reserve stripe A (256 KiB) for 64 KiB hot code, 8 KiB tables, 8 KiB stacks, 8 KiB latches and seeds, 8 KiB transition voices plus listed work area. Stripe B (256 KiB) holds 32 KiB secondary code, 16 KiB parameter tables, 8 KiB alignment, 8 KiB queued transitions and listed history. Two separate 4 KiB banks hold stereo DMA (2 directions × 2 buffers × 16 frames × 8 bytes = 512 bytes plus descriptors) and interrupt stack. Cap the flash image at 512 KiB of 2 MiB, no live writes. For spectral analysis reserve 8N bytes for complex FFT, 4N window, 4N feature scratch in A and 8N ping-pong input history in B. Keep extra state within remaining reservation. Binary32 target, float64 synthetic oracle, finite words only.

Use Hann frames after DC subtraction. Use a log-parabolic three-bin peak estimate above 0.001 of maximum bin power. Zero on absent energy. Count persistence and confidence losses in hops after the first committed frame. Apply option-only controls and outputs only when the option lists them. Default to no auxiliary offset, unlocked operation, no inversion or bias, fixed seed one, no extra glide, no added air and all ranks. Reset clears latches, envelopes and oscillator phases. Above two consecutive full-scale blocks inhibit and restart. Reject if a bad burst can force a persistent lock, a reset leaks history, an output is nonfinite or the hot scheduling estimate fails.

## P231

Can a faint drone survive a louder passing hit?

Match at most 16 local maxima to the nearest previous bin within one bin, once each, lower bin first on ties. Score by consecutive frames then magnitude. PICK arms a new set of up to KEEP peaks after three consecutive sightings. Retain each phase accumulator when its frequency moves. Fade missing tracks exponentially with FALL. Odd ranks mean 1, 3, 5 before trimming. GLIDE uses one-pole frequency interpolation.

P036 separates driven harmonics. P234 collapses several tracks into a single inferred root. This one follows independent partial lifetimes.

Window 2048 and hop 1024 frames. At 46,875 frames/s the update rate is 45.776 Hz. The worst hop allows 180000 operations (11,264 FFT butterflies × 12, window and ranking ≤44,832 scalar operations). Add 180 operations per frame (6 interpolated sines × 24 plus 36 for gain and slew). Reserve 48 KiB in stripe A and 32 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Pick after the third frame, raise KEEP through the burst. | Prefer for isolating sustained lines because duration outranks amplitude. | Keep 440 Hz within 3 Hz and never restart its phase. |
| A | Patch HOLD high as PICK arrives and route COUNT to a filter. | Choose for orchestration because rank occupancy stays readable under hold. | Count and identities remain latched within one command code. |
| B | Choose ODD and 100 ms GLIDE. Retune the input slightly. | Reserve for slow clusters because rank thinning omits strong even ranks. | Only ranks 1 and 3 sound and the first step moves less than the full offset. |

## P232

Will a noisy consonant unseat a held vowel?

Find strongest smoothed peaks in 300…900 and 1100…3000 Hz. Confidence is the smaller fraction of band power within ±2 bins of its peak. Require 0.55 in both. Reject one poor update, then freeze centres on two failures. Resume after two good frames. Interpolate accepted centre frequencies toward 750 and 1250 Hz by clamped blend. Weight eight harmonics (the four closest to each target, combining duplicates) by the sum of two Gaussian envelopes of width 180 Hz, normalize to 0.8 peak and add band-limited AIR.

P044 imposes bands on a second signal. P257 transfers an all-pole envelope. Here two measured coordinates control a new pitched vowel.

Window 2048 and hop 1024 frames. At 46,875 frames/s the update rate is 45.776 Hz. The worst hop allows 183000 operations (11,264 butterflies × 12 plus ≤47,832 for band sums, LUT envelopes and window). Add 250 operations per frame (8 sines × 24 plus 58 for noise colour, mix and normalization). Reserve 48 KiB in stripe A and 24 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Sweep VOWEL during a noisy gap. | Prefer for vowel continuity because it separates loss from intentional colour. | Both estimates retain the last valid targets during noise. |
| A | Drive LOCK from a rest gate and CONF into a depth input. | Choose for exposed breathing because the confidence output keeps moving. | CONF reaches zero while the centre target stays fixed. |
| B | Raise BLEND from 0 to 5 V at 75% VOWEL and raise AIR. | Reserve for airy transitions because the end zone saturates. | Blend clamps to one and combined magnitude stays ≤1. |

## P233

Can a breath trigger texture while a pitched tone of equal level stays quiet?

For nonzero frames divide geometric mean power by arithmetic mean over positive bins with a 1e−12 floor. Use zero for silence. Multiply RMS by clamp((flatness−0.1)/0.4,0,1). Gate a seeded xorshift32 noise burst with a Hann envelope, interpolate refresh values over RATE, then low-pass at COLOR. TILT adds a high-pass copy scaled by 10^(dB/20)−1 with compensating normalization.

P089 divides high and low energies. P249 emits category events. Here the output is new noise at the measured texture strength.

Window 1024 and hop 512 frames. At 46,875 frames/s the update rate is 91.553 Hz. The worst hop allows 94000 operations (5,120 butterflies × 12 plus ≤32,560 for log LUT, RMS and classifier). Add 120 operations per frame (2 overlapping bursts × 52 plus 16 for shared filter). Reserve 24 KiB in stripe A and 16 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Lengthen GRAIN over alternating triggers. | Prefer as a breath instrument because equal energy alone cannot open it. | Sine flatness <0.01 and seeded noise >0.35. |
| A | Patch HOLD during noise and observe FLAT through the following sine. | Choose for printing one texture onto multiple envelopes because its estimate is latched. | FLAT changes by zero codes. |
| B | Switch FIX to RUN with TILT at 6 dB. | Reserve for repeated grains because fixed seeds can expose periodicity. | FIX words repeat exactly and RUN diverges by the second launch. |

## P234

Does the bass disappear at the right moment when the third harmonic drops out?

Generate candidates from up to eight refined peaks divided by integers 1…6 in RANGE. Count distinct partial numbers within ±4 Hz. Merge roots within 4 Hz. Require VOTE, at least one odd and one even member and at least three hits for a unique solution. Equal best support or an all-even subset with a viable octave is ambiguous. On loss mute and clear lock. B may audition the lower member of the highest supported octave pair at BIAS above half with VOTE two. OCT doubles only after voting. Limit to 1760 Hz. CV = log2(f/55).

P090 separates cycle evidence. P248 reports relative tuning. This voice creates an absent subharmonic from joint support.

Window 4096 and hop 2048 frames. At 46,875 frames/s the update rate is 22.888 Hz. The worst hop allows 362000 operations (24,576 butterflies × 12 plus 48 × 8 × 32 vote operations and ≤54,800 for peak search and window). Add 90 operations per frame (two phase ramps × 30 plus 30 for CV and gates). Reserve 96 KiB in stripe A and 56 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Drop the 660 Hz component while leaving the gate high. | Prefer for bass reinforcement because the octave test can withhold a wrong note. | Recover 220 ±2 Hz, declare ambiguity for the pair and send 2 V ±20 mV only when valid. |
| A | Use HOLD across the dropout and take LOCK to a switch. | Choose for held bass because an operator can bridge weak evidence. | TONE and LOCK go inactive within a 32-sample release. |
| B | At VOTE two raise BIAS above half with OCT UP. | Limit to deliberate audition because a guessed octave can disagree with the source. | Clear root stays 220 Hz before OCT. The ambiguous audition doubles 220 to 440 Hz. |

## P235

Can the player keep a chord shape while changing its register?

Quantize up to eight peaks per hop to round(12 log2(f/55)) mod 12. Sum binary presence over AGE, retain the most frequent three occupied classes, lower class first on ties. CAST subtracts the winning class modulo 12 and retains the intervals. Apply VOCT and DET to the new root and outer voices. Raise the lowest an octave for UP and extend the highest by SPAN before detuning.

P006 sorts supplied voltages. P241 minimizes travel through preset destinations. CAST remembers interval populations from analysis.

Window 4096 and hop 2048 frames. At 46,875 frames/s the update rate is 22.888 Hz. The worst hop allows 354000 operations (24,576 butterflies × 12 plus ≤59,088 for window, peak lookup and 32 × 12 census). Add 200 operations per frame (six voices including release × 30 plus 20 for final gain). Reserve 96 KiB in stripe A and 48 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Pulse CAST and repeat two octaves higher. | Prefer for reharmonization because octave displacement leaves the stored shape alone. | Class bins and ordered intervals agree exactly. |
| A | Simultaneously CLEAR and CAST while FULL drives a clock enable. | Choose for phrase capture because FULL marks the end of the observation span. | No latched intervals and FULL low. |
| B | Choose UP and turn SPAN to 12 semitones. | Reserve for wide spacing because the upper voice can exceed the band guard. | Suppress every oscillator above 16 kHz before summation. |
