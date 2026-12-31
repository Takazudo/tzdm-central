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

## Reader boundaries

Use signed 16-bit audio words and 32-bit ring counters. Mark complete intervals before advancing the write cursor. Pad neither empty nor partial data. The second stripe holds exactly the named rings. The first includes indices, a 16 × 16 byte saturated count table where required, filter coefficients and pending edits. Interpolate variable-rate reads using 24 taps and 32 precomputed fractional phases, cutoff 0.28 cycles/sample at 1.5×. Include tap work within each reader using fused MACs. Unity readers need no resampling. Apply ≤32-frame fades and normalize summed gain. Never allocate a third retrigger voice. Replace only the pending launch during a fade. At 46,875 Hz a 32768-word fill takes 699.05 ms, 65536 words 1398.10 ms. P240 needs a full sector and one transform hop then the next cycle. Reject unexpected aliases above −60 dBFS or memory overwrite. No real audio used.

## P236

Can a quiet scratch answer a louder sustained note?

Store sixteen cuts in 64 KiB. Count sign changes with zero retaining the previous sign. Bin = min(7,floor(8 changes/(N−1))). On TRIG select minimum absolute bin distance then lower bin then newest. Clamp RANGE before inversion. Apply cosine edge fades (10% default).

P007 holds a peak voltage and P238 addresses a region. This sorts complete cuts by roughness independent of gain.

Window 2048 and hop 64 frames. At 46,875 frames/s the update rate is 732.422 Hz. The worst hop allows 640 operations (16 distance comparisons × 16 plus 384 latch operations). Add 112 operations per frame (two readers × 48 plus 16 for running signs). Reserve 16 KiB in stripe A and 64 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Sweep ROUGH on repeated TRIG. | Prefer for separating consonants because magnitude drops out. | Return bin 2 every time. |
| A | Patch RANGE to 5 V and HIT to an accent input. | Choose for exact-match accents because fallback stays unmarked. | Clamp to 7 and pulse only on equality. |
| B | Select INV with EDGE at 25%. | Reserve for reversing a gesture because taper shortens sustain. | Select bin 7 and leave both endpoints zero. |

## P237

Can two drifting loops meet for exactly five steps in thirteen?

Use two signed 16-bit rolling memories of lengths 32749 and 32719. Step j chooses B when floor((j+1)q/13) exceeds floor(jq/13). Latch q at zero. Advance only the chosen cursor by LEN modulo its own ring. For reverse B negate stride, apply SLIP once at launch. Crossfade for min(SEAM,LEN/2) samples.

P002 divides event sentences and P239 learns phrases. This interlaces independent live audio with an exact periodic quota.

Window 512 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 250 operations (two modular positions, quota, seam and reset bounded by 250). Add 105 operations per frame (two readers × 44 plus 17 for writers). Reserve 12 KiB in stripe A and 128 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Raise WEAVE one position after a complete cycle. | Prefer for counted alternation because quotas survive irregular stepping. | Count five B choices then six. |
| A | Drive RST at the phrase head and read BSEL. | Choose when an external drum must follow B because the decision is exported. | No selection until the next fresh step. |
| B | Set REV and SLIP 127. | Reserve for backward stutters because A timing stays intact. | Wrap to 32718 and leave A unchanged. |

## P238

Can a cloud sharpen around one strike without getting louder?

Snapshot a 32768-word ring on MARK while a second fills continuously. For N heads use u=2j/(N−1)−1, j=0…N−1, or zero for one head. Clamp summed pull to [0,1]. Start at (mark + round(6825u(1−pull))) modulo 32768, replacing 1−pull by 1+pull for repel. At full repel six heads leave five gaps of 5460 and one of 5468 words around the ring. Measure spread by signed shortest displacements from the mark after wrapping. Stagger Hann windows uniformly. Pan with gains (1±u·WIDE)/2, default 50%. Divide by active count.

P214 creates delay modulation. P236 bins cuts. The frozen centre moves independent grain addresses without changing density.

Window 32768 and hop 32 frames. At 46,875 frames/s the update rate is 1464.844 Hz. The worst hop allows 640 operations (6 starts × 80 plus 160 pointer updates). Add 288 operations per frame (six heads × 44 plus 24 stereo operations). Reserve 16 KiB in stripe A and 128 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Raise PULL toward unity. | Prefer to reveal one attack because positions converge without new readers. | Six readers remain and deviation falls to a quarter within one sample. |
| A | Apply 5 V to PULLCV and route AGE to a decay input. | Choose for decay patches because age survives contraction. | Age saturates at 5 V without a second mark. |
| B | Choose OUT and raise WIDE from zero. | Reserve for dispersal because wide pan separates only the outer heads. | Six unique starts, nearest cyclic gap ≥5460 words at full repel, signed span 13650 → 27300 words and equal mono gains. |

## P239

Can one spoken rhythm become a repeatable new sentence?

Mark runs above 0.02 peak in 64-frame blocks, close after GAP low blocks or REC fall. Store up to 16 cuts in a 65536-word bank, stopping at capacity. Label by four duration classes of four blocks each, saturating at 3. Count adjacent classes, draw successor by row weights with ORDER probability, else uniformly among captured classes. Play next stored example of that class cyclically. Empty row restarts first or stops under ONCE. CHANCE skips before transition.

P019 inserts rests and P252 models voltage. This stores actual syllables and learns duration-conditioned playback order.

Window 64 and hop 64 frames. At 46,875 frames/s the update rate is 732.422 Hz. The worst hop allows 1200 operations (16 classes or indices × 60 plus 240 boundary operations). Add 105 operations per frame (two fading cuts × 40 plus 25 peak and RNG operations). Reserve 16 KiB in stripe A and 128 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Repeat the recording and seed twice. | Prefer for rhythmic recall because duration classes permit alternative successors. | One cut closes and equal seeds give identical walks. |
| A | Patch RST on the first beat and CUT to an envelope. | Choose for phrasing because CUT separates actual ends from walks. | A short gap emits no CUT and both restarts agree. |
| B | Set ONCE and then sweep CHANCE to full. | Reserve for sparse endings because the terminal row can stop playback. | Terminal stops and full skip never advances. |

## P240

Can I replace the attack of a cycle without altering its tail?

Capture successive samples into sector j=0…ARC−1 from the phase at DRAW. Blend new values by (1−BLEED) min(1,j/E,(ARC−1−j)/E) at (start+j) mod 256. Keep original and previous tables intact, commit a staging copy at wrap. Use a 256-point transform to zero harmonics above 16 kHz for playback only. Rebuild on octave boundary using the upper rate in that band.

P028 sets a drawn waveform and P259 recalls whole cycles. This keeps byte-identical unpainted sectors across live writes.

Window 256 and hop 256 frames. At 46,875 frames/s the update rate is 183.105 Hz. The worst hop allows 30000 operations (two 1024-butterfly transforms × 12 plus 5424 staging operations). Add 100 operations per frame (two table interpolators × 40 plus 20 phase and gain operations). Reserve 32 KiB in stripe A and 16 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Write the same arc twice at opposite polarity. | Prefer for partial replacement because the tail is retained exactly. | Outside sector and both ends are bit-identical. |
| A | Trigger HOME with DRAW, monitor LAP. | Choose for aligned attacks because phase origin is reproducible. | Zero LAP until the first natural wrap. |
| B | Raise BLEED then select UNDO. | Reserve for risky edits because only one previous image survives. | Full retention is identity and recall restores previous bytes. |
