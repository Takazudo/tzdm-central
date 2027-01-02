# Conversion, timing and risk ledger

**Physical hold. No firmware. Bench, listening and hardware tests NOT RUN.** Read the signal path in the option report with its instance CSV and [receipts](receipts.json). Use the two-board [C28 derivation](../C28/engineering.md) through Power and heat for the unchanged input, load, clock, coupling, converter, protection and thermal models. No switched scan, dynamics, external storage or signed ADC inputs here. The spare −REF contact stays insulated at the front. Count both mating halves for every three conductors including supplies. Return all grounds to engine common. Keep lamp and switching currents away from scan ground. Reject >1 mV differential ground error.

## Physical limits

Supply at ±12 V, protected ±11.3 V required. Reject if either falls below magnitude 11.3 V. Use 58 mA at 4.75 V before LDO with a single 80% buck, 30.48 mA from protected input. Require 3.10…3.35 V digital. Budget 69 mW buck loss and 90 mW LDO loss. Reserve 1 mA per OPA4191 quad and comparator pair, 1.2 mA reference idle, 2.31 mA lamp, 7/8 mA dynamic sourcing/sinking and the option's reference load. Require <96 mA each rail at 50 °C (80% of a provisional 120 mA hold), verify start surge and simultaneous converter, lamp, full-rate and load stress. Thermal resistance of the installed assembly, exact PTC curve, startup and processor current are unresolved. No compensating removal of active or parked parts.

Every unpatched input grounds through TN. Source ≤100 Ω. Use 1 MΩ and 4.7 kΩ plus BAV199 before analog followers. Gate collectors instead use the C28 LM393B network, nominal thresholds 1.83/1.51 V. Require ≤0.5 or ≥3 V with 1 ms high and low minimum. Qualify two 8 kHz samples, rearm on two lows. Contacts require eight agreeing scans. POS.1 is isolated high, POS.3 grounded low, labels in this order. Wiper pin 2 rises toward pin 3 on upright tracks, pin 1 grounded, B positive, E sensed through 2.2 kΩ, L open. Check unpowered injection, clamps and faults separately. At 12 V the input arm alone can inject 2.58 mA. A 24 V opposed source dissipates 0.388 W into a minimum 1.485 kΩ. Remove faults immediately. No continuous short rating.

All outputs have local feedback and 1.5 kΩ series into ≥100 kΩ and ≤1 nF. At 100 kΩ expect 0.98522 gain. AC converter and separate VA supply omitted. GP0 through GP5 unused.

DC inputs use dedicated 10 kΩ pairs, 10 nF reservoirs and BAT54S clamps. Maximum ideal input 2.5 V. One nominal 12-bit step represents 1.57 mV input but 9 ENOB implies about 12.5 mV. Use endpoint calibration, average steady channels and reject >20 mV error or saturation. Direct settling estimate 5.05 kΩ × 10.5 nF × ln(8192) = 478 µs. At 48 MHz ADC clock take a discarded 2 µs conversion, 16 µs idle and another 2 µs conversion per pin every ms. Verify charge memory <1 code over channel permutations. Hold CV stable 2 ms before an edge. Inputs use last complete scan.

DC outputs bypass the codec. Gate GPIO high drives gain two, nominal 6.416 V open. CV uses 120 MHz / 1024 PWM, two isolated 4.7 kΩ × 10 nF poles and gain two. At 117.19 kHz attenuation is 1/(1+(2πfτ)²) ≈0.000834. First harmonic bound 3.42 mV peak and total harmonics <4.2 mV under ideal edges. Step 6.27 mV nominal, 0.1% step settling within 0.45 ms. At 100 kΩ nominal 5 V needs 0.791 duty. Trim zero and slope at actual load, verify ±20 mV including ripple, jitter and rail movement. A changed load can lose 74 mV at 5 V, so reject without recalibration. Check edge slew, startup and PWM intermodulation. GPIO labels and converter slots are in the option diagram and package ledger.

## Scheduling contract

Retain 120 MHz and 46,875 frames/s from a common 12 MHz reference timer base. No serial audio. Use one core. Gross deadline 16 samples = 341.333 µs = 40,960 cycles. Reserve 1,600 ADC DMA and timer service, 3,200 event and scan scheduling, 2,400 latch and release, 4,800 stalls and interrupts each block. Allocate four cycles per scalar arithmetic, branch or lookup including associated traffic as a screening hypothesis. Slice batch work across all blocks of the next hop. Double buffer state, commit atomically, permit only one pending update, retain older complete result until then. A missed deadline invalidates output and restarts qualified-low acquisition. These are operation ceilings and rejection budgets, never measured execution times. Profile worst branch, bus conflicts, hot restart and lock loss before relying on the result.

Reserve stripe A (256 KiB) for 64 KiB hot code, 8 KiB tables, 8 KiB stacks, 8 KiB latches and seeds, 8 KiB transition voices plus listed work area. Stripe B (256 KiB) holds 32 KiB secondary code, 16 KiB parameter tables, 8 KiB alignment, 8 KiB queued transitions and listed history. Two separate 4 KiB banks hold ADC DMA (two buffers × eight sample pairs × four bytes plus descriptors) and interrupt stack. Cap the flash image at 512 KiB of 2 MiB, no live writes.

No audio samples. All 16-frame intervals are timer-derived service slices at 2929.6875 Hz. Use the same DMA reserve for fixed ADC channels. Accept clock highs and lows of ≥1 ms with one queued command per edge. Scan analog landmarks at 1 kHz and require settled values at least 2 ms before edges. Limit input slopes to 50 Hz control bandwidth and test folding with rejected faster material. Reject queue overflow and nonfinite state, low-pass LED and PWM interaction by layout and verify on bench. Use A for double-buffered row, 16² counts and 64 byte pairs, edit costs (two 13-element integer rows), four phase nodes or 16 triples of float32 landmarks. Each fits in <2 KiB separately. Reserve B for history and a second snapshot. Reset volatile state and seeds, default optional biases to zero and holds off. Reference uses float64. Pulse assignment is sampled at 8 kHz and quantized to that interval. Add at most one service block plus edge qualification for the first update and 0.45 ms for DC settling.

## P251

Will a single centre seed send a front to the boundary?

First clock samples min(2^N−1,round((2^N−1) × SEED/5)+round(BIAS)). Bits read MSB left. For the first round(GROW × N) cells set next = (RULE >> (4L+2C+R)) & 1 from the old row, copy the rest. Use zero beyond ends unless RING. CV = 5 × ones/N. TRIG for exactly one 0 to 1, EDGE if either end changes. High bit counts are sensitive to ADC noise. Restrict repeatable analog seed demos to five bits or fewer.

P018 accumulates analog charge and P243 voices counter changes. Here parallel local rules determine the voltage.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 900 operations (12 neighbourhoods × 48 plus 324 masks, counters and outputs). Add 12 operations per frame (edge queue and pulse expiry). Reserve 4 KiB in stripe A and 4 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Sweep GROW to full after seeding. | Prefer for visible local rules because the first three rows can be derived by hand. | 00100 → 01010 → 10001 and CV 1, 2, 2 V. |
| A | Reset when a birth touches the edge. | Choose for splitting phrases because EDGE can fire without TRIG. | No EDGE or TRIG until reseeded. |
| B | Join the ends and add one seed step to zero. | Reserve for circular patterns because the ends no longer die away. | 10010 on a ring and 00010 with zero ends. |

## P252

Can a short voltage walk keep recurring after the player stops teaching?

Quantize to min(N−1,floor(N × V/5)). Store consecutive teaching pairs in a 64-entry circular queue. Evict before increment and trim on MEM changes. Use uint8 counts, zero on BINS edits. During recall from j choose among positive counts within LEAP, weight (1−TEMP) × count + TEMP. Draw by cumulative threshold using xorshift32/2^32. No eligible destination means stay. Output 5(j+0.5)/N. HOLD suppresses writes and queue edits. LEAP defaults to 15.

P008 chooses between two voltage branches and P239 sequences detected audio gaps. This predicts a voltage from an expiring pair ledger.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 2600 operations (64 evictions × 20 plus 16 weights × 60 and 360 latch operations). Add 12 operations per frame (gate qualification and duty queue). Reserve 4 KiB in stripe A and 4 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Teach alternating low and high bins then lower MEM. | Prefer for finite recall because old edges truly disappear. | Maximum count and total equal 64, unseen row stays put. |
| A | Reset on a transition and read SEEN. | Choose for exposing training coverage because SEEN falls on erased rows. | All counts and SEEN zero. |
| B | Set HOLD during LEARN and reduce LEAP to zero. | Reserve for fixed tonal centres because the allowed set shrinks. | State zero remains zero, counts unchanged. |

## P253

Can I repeat a learned bend more slowly and still trigger an answer?

Differences above SCALE encode +1, below negative SCALE −1, others zero. Remove terminal GAP flats. Finish on REC fall, full SIZE or GAP. Use the last complete template against the completed query. Dynamic programming D(i,j) = min(delete+1, insert+1, diagonal + inequality), initial row and column are indices. DIST = 5D/max(lengths). Require two nonempty rows and similarity 1−DIST/5 ≥ MATCH. FLIP negates query directions. CODE = 2.5 × (direction+1). Default SIZE 12.

P024 tests an exact ordered gate key and P255 interpolates marks. This recognizes relative strokes regardless of their absolute voltage.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 4100 operations (12 × 12 edit cells × 24 plus 644 for copies and thresholds). Add 16 operations per frame (record and quiet counters). Reserve 4 KiB in stripe A and 4 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Repeat with one extra flat then one omitted flat. | Prefer for forgiving motifs because a plateau costs one edit. | Distances one each and both pass at two thirds. |
| A | Reset at the final clock and check DIST. | Choose for grading rehearsal because normalized cost is visible. | No HIT and DIST at five volts after the query. |
| B | Select FLIP and limit SIZE to three. | Reserve for answering gestures because inversion is explicit. | Zero reflected edits and two unreflected. |

## P254

How quickly will two clocks agree after one takes a quarter-cycle knock?

At every service tick compute z = mean(exp(iθ)) for four nodes from the previous state. Euler increment = dt × (2πf_j + K Im(z exp(−iθ_j))). Set f_j = RATE + SPREAD × (2j−3)/3 plus SPLIT on odd indices. Use a DRAG pole for K targeting min(12,LINK+PULL). Only forward wraps pulse with 20 ms refractory time. ODD reads node three instead of two. CV = 5 abs(z), LOCK after 100 ms continuously above 0.98. TAP rotates without a pulse.

P012 forecasts from external pulses and P244 steers a single audio phase. Here four free phases negotiate clock timing.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 1300 operations (four forward and conjugate products × 220 plus 420 for poles and wrap arbitration). Add 12 operations per frame (event timestamp and GPIO holds). Reserve 8 KiB in stripe A and 4 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Kick once and raise LINK. | Prefer for observable convergence because coherence has a defined target. | Linked coherence >0.999 and uncoupled unchanged within 1e−9. |
| A | Apply 5 V PULL from LINK zero after TAP. | Choose for remote relocking because LOCK includes dwell. | Require a full fresh 100 ms. |
| B | Choose ODD at zero LINK with SPLIT half a hertz. | Reserve for drifting pairs because odd nodes run faster. | B gains two wraps and switching alone gives no edge. |

## P255

Can a drawn envelope keep its flat top as I pull its timing forward?

Within a loop use one mark per clock index, newest wins. Hold beyond first and last. Use adjacent secants, endpoint slope zero, interior harmonic mean if signs agree, else zero. For local t use cubic Hermite with slopes times segment width and blend with linear by CURVE. Read at u^WARP for normalized phase u inferred from last clock interval. BIAS blends toward 1−(1−u)^WARP. REV reflects u first. Clip SLOPE about 2.5 V. Freeze at next tick without an edge.

P005 addresses fixed levels and P253 classifies directions. Here order-preserving interpolation turns live landmarks into a continuous CV.

Window 16 and hop 16 frames. At 46,875 frames/s the update rate is 2929.688 Hz. The worst hop allows 2400 operations (16 slope updates × 92 plus 928 search, warp and evaluation operations). Add 18 operations per frame (clock estimator and gate timers). Reserve 8 KiB in stripe A and 4 KiB in stripe B. See the option tables for scheduling margin and single-update latency.

| Choice | Patch change | Curation | Required result |
| --- | --- | --- | --- |
| Core | Move WARP to three over the plateau. | Prefer for drawn envelopes because the interpolant cannot overshoot flat neighbours. | Finite enclosed values and 3 V plateau within 1e−9. |
| A | Reset during the flat top and check SLOPE. | Choose for coordinated motion because a stationary point gives midscale. | Zero END pulses and centred slope for a constant span. |
| B | Choose REV and maximum BIAS. | Reserve for alternate phrasings because timing reverses before curvature. | Nonincreasing from one to zero. |
