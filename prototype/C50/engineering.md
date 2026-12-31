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

Analysis only. Leave both DAC pins unused and feed zero words. Window history uses float32, double buffering 8 bytes per sample per input. Reserve another 8N bytes for FFT or lag workspace plus ≤4 KiB decisions in A for P248/249, 2 KiB per other decision ring. Allocate no audio scratch for playback. P248 uses a Kaiser β 5.65 low-pass at 3.9 kHz before reduction. Require ≥55 dB stop from 5.86 kHz. Feed monophonic 120…1000 Hz, reject unresolved mixtures. Validate error after the loaded PWM path separately, ±20 mV adds ±12 cents on 1500-cent span. Period acquisition and clock training can exceed the window bound indefinitely without evidence. Commands use float64 in reference.py. Accept event timing within one decision plus the qualified-edge delay. Keep variant-only offsets at zero, free running without a patched synchronization event and every hold off by default.

## P246

Can a missing kick leave a clock running without a single ghost doubling the tempo?

Take positive mean-absolute-level rises per hop above LOW. Histogram pair differences of the latest 16 rises rounded to hops inside RANGE. Prefer most votes then longer lags. Acquire after three votes. Forecast on last strong-hit grid. Keep until a rival exceeds votes by two. CONF = fraction of last four predicted slots hit within one hop. Coast below TRUST for at most one slot, then drop and clear. HALF first keeps even predictions then SWING delays odd retained predictions by fraction of retained interval.

P012 follows patched clocks and P250 memorizes residuals. This infers an unheard future edge from audio alone.

Window 256 and hop 256 frames. At 46,875 frames/s the update rate is 183.105 Hz. The worst hop allows 11000 operations (120 differences × 40 plus 6200 for confidence and scheduling). Add 24 operations per frame (absolute envelope and edge latches). Reserve 12 KiB in stripe A and 8 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Remove a kick and add one halfway ghost. | Prefer for missing downbeats because votes survive an isolated subdivision. | Stay at original lag ±1 hop with support 0.75 after a miss. |
| A | Reset at the fourth forecast and monitor BAR. | Choose for phrase resets because phase and confidence clear together. | No pulse until fresh acquisition and four accepted slots. |
| B | Select HALF and apply maximum SWING. | Reserve for lazy clocks because a skipped beat changes parity. | Lengths 2.6 and 1.4 base periods within one hop. |

## P247

Can one rest soften just one accent on the next pass?

On CLK commit the maximum absolute onset in the preceding 512 frames, scaled and clamped to one. Use positive increase over prior absolute level. If ≥0.05 set a[j] += LEARN × (x−a[j]), otherwise multiply only a[j] by (1−FORGET). Read after update, ACC at ≥0.6, then increment j modulo STEPS. HOLD blocks writes. SWING schedules odd reads using last clock interval capped at one second, cancel pending read at next edge.

P089 splits energy bands and P246 predicts pulses. This measures strengths only on an external grid.

Window 512 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 2500 operations (512 peak comparisons × 4 plus 452 slot operations). Add 28 operations per frame (onset difference and pending read). Reserve 8 KiB in stripe A and 8 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Drop only the second hit of a repeated bar. | Prefer for gradual shading because adjacent slots have independent decay. | Only slot one falls to 0.75. |
| A | Pulse CLEAR with CLK and route LAP to a counter. | Choose for live replacement because the restart is visible. | Exactly one LAP in the next four clocks. |
| B | Raise SWING in HOLD then shorten the clock period abruptly. | Reserve for offbeat automation because the stored row stays aligned. | No delayed duplicate and unchanged row. |

## P248

Can the sign and size of an octave error survive swapping a live pair?

Decimate both by four with a symmetric 63-tap FIR. Remove means. Over 512 points find first positive local maximum after a negative lobe of normalized correlation at lags 10…107 above THR. Reject RMS <0.01 and missing peaks. Interpolate lag with three-point parabola. Error = 1200 log2(lagREF/lagIN) − ROOT. FOLD maps to [−600,600). Smooth by a single pole then output 2.5 + 2.5 × clamp(error/SPAN,−1,1). Without lock use centre and low SIGN. HOLD latches all three outputs.

P090 extracts a cycle and P234 generates a missing note. This compares independently measured periods, preserving octave errors.

Window 2048 and hop 2048 frames. At 46,875 frames/s the update rate is 22.888 Hz. The worst hop allows 805000 operations (2 × 107 × 512 × 7 plus 38024 for normalization and interpolation). Add 56 operations per frame (two symmetric filters × (31 sums + 32 products + 31 additions) per four frames plus 9 counters and stores per frame). Reserve 32 KiB in stripe A and 24 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Swap the two inputs then mute one. | Prefer for octave checks because a signed full octave fits the selected span. | ±1200 within 2 cents and command 4.5 or 0.5 V within 4 mV before conversion. |
| A | Hold a positive octave then mute REF. | Choose for intermittent tones because SIGN preserves polarity. | Hold positive and locked then centre and both gates low. |
| B | Select FOLD and ROOT 600 cents. | Reserve for interval comparison because half-octave ties are directional. | Result −600 cents and finite. |

## P249

Can one transient interrupt a bright sustained gate without threshold chatter?

Compute Hann magnitude centroid normalized to 10 kHz and positive bin differences summed over total magnitude. Clamp both to unity. For flux threshold EDGE and brightness 0.4 enter at threshold plus HYST, leave strictly below threshold minus HYST. Update the two latches independently, even when HIT masks brightness. Reset or RMS below 0.01 clears both. HIT precedes AIR then BODY for active windows. CONF scales twice distance to nearest active boundary. STACK permits HIT with brightness or body and retains gates for HOLD. SOLO cancels losers immediately. SYNC samples instead of free updates until two seconds without edges.

P044 applies envelope bands and P233 regenerates noise. This routes categorical events without an audio return.

Window 512 and hop 512 frames. At 46,875 frames/s the update rate is 91.553 Hz. The worst hop allows 48000 operations (2304 butterflies × 12 plus 20352 bin and latch operations). Add 24 operations per frame (sample collection and three hold timers). Reserve 16 KiB in stripe A and 16 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Move EDGE over a bright attack. | Prefer for exclusive routing because flux wins exact ties. | One rising edge total and one high output per active decision. |
| A | Reset across a sustained tone and inspect CONF. | Choose for teaching thresholds because uncertainty has its own output. | All gates and confidence initially zero. |
| B | Enable STACK for a bright onset with 100 ms HOLD. | Reserve for layered envelopes because old gates may persist. | HIT and AIR coincide then all clear within 100 ms plus one decision. |

## P250

Will a hit just before the downbeat retain its push when a loop repeats?

After two valid beats 0.1…2 s apart, freeze beat length during capture. Detect absolute rises >0.15 with 10 ms refractory interval. For position p in step units use j=floor(p+0.5), r=p−j. Store strongest onset per j modulo LOOP, earlier wins ties. Schedule once per loop at (j + clamp((1−FIT)r ± AMT,−0.49,0.49)) modulo LOOP. TIME is 2.5 + 5 × adjusted residual. Latch edits at wrap. Coalesce pulses closer than 3 ms including across wrap. Stop after two missing beats.

P012 predicts edges and P247 remembers amplitude. This preserves off-grid times through wrap.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 1600 operations (16 scheduled slots × 80 plus 320 wrap operations). Add 46 operations per frame (rise latch, phase and output timers). Reserve 8 KiB in stripe A and 8 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Move FIT from zero to full while replaying a late pickup. | Prefer for timing study because the residual is directly measurable. | Exactly one event per loop moving from 7.9 to 0. |
| A | Clear on a loop boundary and check LAP. | Choose for replacing patterns because clearing stops both pulses. | No LAP or GATE until a fresh take. |
| B | Switch EARLY to LATE at full AMT. | Reserve for forced swing because large residuals saturate. | Cap at 0.49 with one pulse. |
