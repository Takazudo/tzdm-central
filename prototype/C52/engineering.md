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

Binary32 processing, float64 oracles. Analyze at most one completed cycle per 1024-frame interval in P259. Keep only the newest candidate per interval and require fresh capture after overload. Alias check with a chirp through 16 kHz. Exclude high harmonics before table construction, reject >−60 dBFS fold products including interpolator images. Use fades ≥32 frames unless a longer slew is specified. Optional offsets and cuts default to zero, all holds off, first-listed mode, unity capture calibration. Feedback is absent except for the explicitly bounded synthesis filter. Clear and mute on a failed validity check.

P256 uses 256-sample blocks with 512-point real FFT implemented by packing even and odd samples into 256 complex values. Count 1024 butterflies × 12 plus 5712 real recombination operations per transform. One input, two output and one replacement transform fit the four-pass budget. Keep four input spectra, three sets of four kernel spectra and three overlap tails, 16 × 257 × 8 + 3 × 256 × 4 bytes in B. Staging, tap storage and work pairs fit in A. Capture plus four build hops plus a fade hop is ≤2304 frames. Pipeline return by two hops then add converter traversal. In P257 two independent filters overlap only for 64 frames. Use an excitation table per pitch band with ≤12 equal cosine weights, normalized peak and no harmonic beyond 16 kHz. Reject a hot pole even after clipping. P258 stores 16 × 257 × 8 bytes in B. Pipeline nominal delay 512 + 256 frames before converter traversal, plus 256 per constant age. Each transform work pair needs 8 KiB. P259 reserves 8 × 128 × 4 bytes for codes and two snapshots plus filtered tables in B. Require two crossings before recall. P260 keeps two complex frames, two magnitude sums and two sets of eight oscillator targets. Reserve 12 KiB per bank for these vectors. Allow SPAN × 512 frames plus one transform hop after alignment. Reuse each voice only after ramping down its previous target. Fit common-input DC offset, integer skew up to four samples and gain ratio with a broadband training signal. Reject inadequate energy, clipping, drift or residual skew. Digital equality is a numerical boundary. Reject hardware null above −50 dBFS at the calibrated load or >20 mV DC error. No measured cancellation claimed.

## P256

Can I play the difference between two recorded impacts without losing the last tap?

Alternate write slots after each complete take. Make NEXT toggle the next destination instead of automatic alternation. Capture from edge, reject busy requests. Apply half-cosine tail, zero taps below CUT and optionally divide by nonzero L1 norm. Pad each 256-tap partition to 512. For bank b sum X[n−p]H_b[p] for p=0…3. Transform back, add saved second halves per bank, then interpolate the two complete streams samplewise. Build one shadow partition per hop. Fade selected slot to zero before swapping, clear its overlap and fade back. Preserve the other tail.

P207 spreads reflections and P258 exchanges transform ages. This stores actual finite kernels as two separately playable objects.

Window 256 and hop 256 frames. At 46,875 frames/s the update rate is 183.105 Hz. The worst hop allows 102000 operations (four packed real transforms × 18000 plus 2056 complex MAC × 8 and 13552 taper, overlap and staging). Add 32 operations per frame (two ramps, two overlap queues and gain). Reserve 48 KiB in stripe A and 64 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Sweep MORPH across two captured impulses. | Prefer for shape recall because endpoints can be compared tap by tap. | Complete aligned length N+L−1, maximum error below 1e−10 in float64. |
| A | Select NEXT and hit TAKE during the build. | Choose for replacing one slot because the other bank is preserved. | Exactly one change of destination, ready only after both valid. |
| B | Select NORM and CUT 10% with a silent kernel. | Reserve for gain matching because many weak taps may vanish. | Silent bank finite zero, nonempty bank L1 unity within 1e−12. |

## P257

Can I keep a syllable’s resonance while moving its excitation from a pulse to breath?

Subtract mean and form r[k] = sum x[n]x[n−k] for lags zero to ORDER. If RMS <0.01 clear target. Else start E=1.001r[0]. For each lag set reflection q=clamp(−(r[k]+sum a[j]r[k−j])/E,−0.92,0.92), update a by adding q times its reverse, append q and multiply E by 1−q². Freeze coefficients for a hop. Mix a 12-partial band-limited pulse and seeded noise then crossfade toward EXC. Excite 1/A(z). Fade between independent old and reset new filters for 64 frames. ERR uses the retained A(z) on current input. Inhibit and clear at any internal magnitude above eight.

P044 operates on bands and P232 uses two centres. This fits every coefficient jointly and exposes the unmodelled residual.

Window 1024 and hop 512 frames. At 46,875 frames/s the update rate is 91.553 Hz. The worst hop allows 40000 operations (9 lag products × 1024 × 2 plus 21568 Levinson, stability and transition operations). Add 300 operations per frame (two order-eight filters × 48 plus 32 residual, 144 packed pulse-table interpolation and 28 noise and safety). Reserve 24 KiB in stripe A and 24 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Raise BREATH through an abrupt vowel change. | Prefer for voiced transitions because reflection bounds are explicit. | All reflections within 0.92 and every active pole below unity. |
| A | Latch a vowel then remove IN and inspect ERR. | Choose for exposing the prediction error because the learner can pause. | Unchanged coefficients with zero steady residual. |
| B | Apply an impulse to EXC at full BLEND. | Reserve for external articulation because excitation level needs control. | First sample equals drive before scaling, overload clears state and mutes. |

## P258

Will a single attack return intact when the three spectral ages meet?

Use a 512-point periodic square-root Hann, hop 256, same synthesis window. Save 16 complete complex spectra. Split after bins 10 and 54. Group g reads age (cursor + round(TILE × ((g+SEED) mod 3) × floor(SPAN/3))) modulo SPAN. Advance cursor every RATE hops only when TILE is positive, reverse on BACK. With TILE zero force constant age zero. Retain phase and conjugacy. FREEZ stops writes while cursor can cycle. Zero-fill missing history. Sum windowed inverse halves with one hop of overlap.

P204 stores echoes and P256 captures impulse responses. This stores separate short-time spectral slices whose phases can meet again.

Window 512 and hop 256 frames. At 46,875 frames/s the update rate is 183.105 Hz. The worst hop allows 73000 operations (two 512-point transforms × 27648 plus 17704 window, mask and copy operations). Add 44 operations per frame (ring pointers, overlap sum and gain). Reserve 32 KiB in stripe A and 48 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Close TILE while an impulse train plays. | Prefer for returning to the original because squared windows add to one. | Float64 aligned max error below 1e−10 including first and final sample. |
| A | Pulse RST one hop before a wrap. | Choose for bar-aligned restarts because wrap has a separate pulse. | Zero cursor and no WRAP both times. |
| B | Select BACK and rotate SEED at full TILE. | Reserve for rearrangement because mixed ages lose perfect reconstruction. | All indices in range and three distinct ages at eight. |

## P259

Can I teach a family of single cycles and recall one without overwriting the sounding shape?

Accept adjacent rising crossings 48…1024 samples apart with peak above 0.02. Resample one cycle to 128 points by linear interpolation, subtract mean and normalize by L2. Compare dot products against occupied slots, ties to lowest ID. In REC update a matched inactive centroid by renormalized mean or insert at first free then least-recently-used inactive slot. Refuse if the only slot is sounding. On NOTE retain previous voice if no match. STEP cycles occupied IDs instead. Set pitch from accepted period times 2^(DET/1200) in frequency. Reconstruct with at most 12 harmonics below 16 kHz. LAG crossfades old and new snapshots.

P028 draws a cycle and P235 memorizes intervals. This retrieves normalized cycle shapes by distance.

Window 1024 and hop 1024 frames. At 46,875 frames/s the update rate is 45.776 Hz. The worst hop allows 60000 operations (8 × 128 dot products and normalization up to 10000 plus two 128 transforms and 39248 staging and search). Add 260 operations per frame (two band-limited wavetable reads and slew, peak guards, crossing queue). Reserve 32 KiB in stripe A and 24 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Recall a quieter copy of the first shape. | Prefer for timbre matching because amplitude cancels in the distance. | Same unit vector within 1e−10, lowest slot wins and silence rejects. |
| A | Clear during NOTE and inspect ID. | Choose for tracking clusters because the occupied index is visible. | No output or ID until a new accepted note. |
| B | Select STEP with one slot busy and raise LAG. | Reserve for ordered browsing because STEP ignores similarity. | Never replace the sounding slot, reject at capacity one. |

## P260

Can I hear only the parts that a second source fails to match?

Apply calibrated gain, offset and integer delay before framing. Average magnitudes over SPAN Hann spectra. For each bin compute d=abs(A)−abs(B), zero below FLOOR times joint peak or numerical floor 1e−7 of normalized FS. Sum abs(d) divided by sum of both magnitudes plus epsilon for CV × 5. Keep eight strongest mismatches. Synthesize continuous sines at bin centres below 16 kHz weighted by d over joint sum and DIFF. NEG reverses signed weights. Smooth each target, retire displaced voices. Store no playback waveform.

P089 compares low and high energy and P258 reassembles stored bins. This freezes only signed discrepancies as new voices.

Window 512 and hop 512 frames. At 46,875 frames/s the update rate is 91.553 Hz. The worst hop allows 80000 operations (two transforms × 27648 plus 24704 ranking, alignment and averaging). Add 260 operations per frame (eight sine voices × 24 plus 68 for calibration, slew and output mix). Reserve 32 KiB in stripe A and 32 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Compare identical channels then add one harmonic. | Prefer for selective listening because matched content cancels. | Identical residual below 1e−7 FS and CV below 1e−6 V in the oracle. Added component yields a positive distance. |
| A | Raise HOLD as TAKE arrives and observe READY. | Choose for retaining a comparison because a new pair cannot overwrite it. | READY low before first commit, previous ready and CV retained thereafter. |
| B | Set NEG and raise FLOOR against one weak extra bin. | Reserve for isolating large discrepancies because subtle changes disappear. | Negation flips weights only, positive floor removes weak bin. |
