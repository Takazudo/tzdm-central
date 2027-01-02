# Original six families · seven faces

Owner [M2](https://github.com/Takazudo/tzdm-central/issues/345). This [M0 audit](https://github.com/Takazudo/tzdm-central/issues/343) compares the selected software on central `51d7ce6d8680b9eeb8c5cc3c01cd2a544650478d` with the following nominal designs. The full pins link to the patch guides. Each is two commits ahead of its central board pin, with only `pnpm-workspace.yaml` changed in the comparison. The panel geometry and control refs still apply. The generators at `hardware/shared/gen/spec.py` at those pins give the actual connections.

| Family | Design pin and guide | Signal path | Panel |
| --- | --- | --- | --- |
| AR | [`fd298ecc197f41bc7e8265ae73df439f25b2da77`](https://github.com/Takazudo/tzdm-ar/blob/fd298ecc197f41bc7e8265ae73df439f25b2da77/doc/src/content/docs/project/how-to-use.mdx) | [Architecture](https://github.com/Takazudo/tzdm-ar/blob/fd298ecc197f41bc7e8265ae73df439f25b2da77/doc/src/content/docs/architecture/index.mdx) · [Truth table](https://github.com/Takazudo/tzdm-ar/blob/fd298ecc197f41bc7e8265ae73df439f25b2da77/doc/src/content/docs/architecture/truth-table.mdx) | [3U](https://github.com/Takazudo/tzdm-ar/blob/fd298ecc197f41bc7e8265ae73df439f25b2da77/doc/src/content/docs/project/tzdm-ar-3u/index.mdx) |
| OSC | [`1e76a7bac891ccbbb172d09bbf8844b9a4857dff`](https://github.com/Takazudo/tzdm-osc/blob/1e76a7bac891ccbbb172d09bbf8844b9a4857dff/doc/src/content/docs/project/how-to-use.mdx) | [Architecture](https://github.com/Takazudo/tzdm-osc/blob/1e76a7bac891ccbbb172d09bbf8844b9a4857dff/doc/src/content/docs/architecture/index.mdx) · [Circuit review](https://github.com/Takazudo/tzdm-osc/blob/1e76a7bac891ccbbb172d09bbf8844b9a4857dff/doc/src/content/docs/architecture/circuit-review.mdx) | [Control board](https://github.com/Takazudo/tzdm-osc/blob/1e76a7bac891ccbbb172d09bbf8844b9a4857dff/doc/src/content/docs/project/control/index.mdx) |
| FOLD | [`cd7310e3dc9d1a4d789992f08d9326ee6be7f69d`](https://github.com/Takazudo/tzdm-fold/blob/cd7310e3dc9d1a4d789992f08d9326ee6be7f69d/doc/src/content/docs/project/how-to-use.mdx) | [Architecture](https://github.com/Takazudo/tzdm-fold/blob/cd7310e3dc9d1a4d789992f08d9326ee6be7f69d/doc/src/content/docs/architecture/index.mdx) · [Amplifier cell](https://github.com/Takazudo/tzdm-fold/blob/cd7310e3dc9d1a4d789992f08d9326ee6be7f69d/doc/src/content/docs/architecture/amplifier-cell.mdx) | [3U](https://github.com/Takazudo/tzdm-fold/blob/cd7310e3dc9d1a4d789992f08d9326ee6be7f69d/doc/src/content/docs/project/tzdm-fold-3u/index.mdx) |
| B-MULT | [`43a5ff3ff4f46381c86222f57b0c564d30a0e077`](https://github.com/Takazudo/tzdm-b-mult/blob/43a5ff3ff4f46381c86222f57b0c564d30a0e077/doc/src/content/docs/project/how-to-use.mdx) | [Architecture](https://github.com/Takazudo/tzdm-b-mult/blob/43a5ff3ff4f46381c86222f57b0c564d30a0e077/doc/src/content/docs/architecture/index.mdx)  | [1U](https://github.com/Takazudo/tzdm-b-mult/blob/43a5ff3ff4f46381c86222f57b0c564d30a0e077/doc/src/content/docs/project/tzdm-b-mult-1u/index.mdx) · [3U](https://github.com/Takazudo/tzdm-b-mult/blob/43a5ff3ff4f46381c86222f57b0c564d30a0e077/doc/src/content/docs/project/tzdm-b-mult-3u/index.mdx) |
| VCF | [`c29c31943fb16ccdef099bd5eb3b7474822325b1`](https://github.com/Takazudo/tzdm-vcf/blob/c29c31943fb16ccdef099bd5eb3b7474822325b1/doc/src/content/docs/project/how-to-use.mdx) | [Architecture](https://github.com/Takazudo/tzdm-vcf/blob/c29c31943fb16ccdef099bd5eb3b7474822325b1/doc/src/content/docs/architecture/index.mdx) · [Frequency control](https://github.com/Takazudo/tzdm-vcf/blob/c29c31943fb16ccdef099bd5eb3b7474822325b1/doc/src/content/docs/architecture/frequency-control.mdx) | [3U](https://github.com/Takazudo/tzdm-vcf/blob/c29c31943fb16ccdef099bd5eb3b7474822325b1/doc/src/content/docs/project/tzdm-vcf-3u/index.mdx) |
| MIX4 | [`1ce16825ccfb5dd65d928b967bbaddd5e0782d3e`](https://github.com/Takazudo/tzdm-mix4/blob/1ce16825ccfb5dd65d928b967bbaddd5e0782d3e/doc/src/content/docs/project/how-to-use.mdx) | [Architecture](https://github.com/Takazudo/tzdm-mix4/blob/1ce16825ccfb5dd65d928b967bbaddd5e0782d3e/doc/src/content/docs/architecture/index.mdx) · [Linear amplifier](https://github.com/Takazudo/tzdm-mix4/blob/1ce16825ccfb5dd65d928b967bbaddd5e0782d3e/doc/src/content/docs/architecture/linear-amplifier.mdx) | [3U](https://github.com/Takazudo/tzdm-mix4/blob/1ce16825ccfb5dd65d928b967bbaddd5e0782d3e/doc/src/content/docs/project/tzdm-mix4-3u/index.mdx) |

Run `node --test software/model-audit/original.test.mjs`. The tests exercise independent offline vectors, with comparisons to the existing [receiver reference](../dsp/receivers.mjs) for AR 3, OSC 3, VCF 2 and MIX4 2. The reference comparisons use 10⁻⁸ absolute tolerance, exact frame indices and fixed control settings. Proposed curves, indicator levels and extensions are software choices for new tuples. The tests make no native, Wasm, worklet, display, calibrated hardware or listening claim. Physical holds remain.

## Reading the vectors

- Apply [registry v3](../contracts/registry-v3.mjs) over [v2](../contracts/registry-v2.mjs) and the [reviewed panels](../panels/README.md). The [fourteen receivers](../contracts/receivers.md) already operate in the Web Rack. Preserve the saved laws, old lessons and permanent slot holes. A change to sound or slot meaning requires a new tuple.
- Each jack carries volts. A missing input and a plugged 0 V give the same electrical stimulus except at B-MULT J5. Keep connection state in both cases. CV acts each sample. Continuous controls normally slew over 4 ms, while switches and button events need exact frame timing. Cables delay by one frame. The engine accepts 8–384 kHz. Indicator values below describe their source, before any bounded display sampling or smoothing. None of these faces has a screen.
- Unless specified, travel is 0…1 and depth is −1…+1 with a zero detent. For the linear VCAs use `clamp(travel + depth × CV / 5, 0, 1)`. Physical dead zones, leakage and component tolerances are excluded.
- The [explanatory data](../../apps/playground/src/models.mjs) includes virtual trim and inversion plus OSC transpose, AR time scale, FOLD pre-drive, B-MULT normalization override, VCF resonance ceiling and MIX4 soft clip. None supplies a physical control or live DSP slot in these tuples.

## AR · 3U 6HP

**Current.** Code 14 plays linear ASR with J1 SIG, J2/J3 RISE/FALL CV and J6 ENV. SW1 and SW2 are fixed. SW3 STAGE, momentary SW4 TRIG and J4/J5/J7 have no live binding. RV1/RV2 cover 0.01…3 s. The receiver limits effective time to 1 ms…10 s. Every +1 V doubles the respective duration. The design's approximate 0.95 ms…8 s slider range and longer CV tails differ. The digital Schmitt thresholds are ≥2 V and ≤1.2 V. The circuit describes a nominal 1.67 V threshold with hysteresis.

**Oracle.** Start at the first ready sample, skipping the physical 40 ms power-on delay. OR the latched SIG with TRIG before detecting the edge. AR runs once even under a held gate. ASR releases immediately on gate low, including mid-rise, and holds at 8 V on high. Leaving ASR releases a hold. LOOP starts from idle and waits through EOC before the next automatic rise. A new edge during fall restarts from the current voltage without EOC. Ignore edges at the top until the level drops about 20 mV. Use sample boundaries for ties. The analog sub-20 µs gap behavior remains outside these vectors.

- Emit the current level before stepping. With phase t from 0 to 1, linear rise is 8t V and curved rise is 8(1−(1−t)²) V. Fall uses 8 minus the corresponding rise. Preserve voltage at reversal.
- J4 EOC rises to +5 V for round(0.0033 × sample rate) frames when a fall completes with EOC low. A fall that ends while EOC is high leaves the original end frame unchanged, as in the [pinned logic simulation](https://github.com/Takazudo/tzdm-ar/blob/fd298ecc197f41bc7e8265ae73df439f25b2da77/hardware/shared/sim/logic.py#L125). At 48 kHz, falls ending at frames 96, 216 and 336 give just two pulses, [96,254) and [336,494).
- J5 STG is +5 V only in the selected stage. The two lamps follow ENV/8 in their own stage, dark at hold and idle. J7 BIP is 1.25 × ENV − 5 V.
- The 8 kHz trace interrupts a fall at frame 12, reaches bottom at 24, emits EOC on [24,50), and starts a downstream rise at 25 with its first nonzero sample at 26. Check LOOP and linear ASR at seven rates.

## OSC · 3U 8HP

**Current.** Code 13 takes J1 pitch, J2 FM, J3 PWM and J4 SYNC and emits J5…J8 SIN, TRI, SAW and PUL simultaneously at nominal ±5 V. RV1 TUNE covers 55…440 Hz. RV3 FM and RV5 PWM are bipolar. RV4 PW covers 3.6…94% duty, default 50%. SW3 supports Off and Hard. SW1 OCT, RV2 FINE, SW2 RANGE and Soft remain open. No lamps.

**Oracle.** Use C2 ≈65.41 Hz, OCT −2…+3 and centered TUNE and FINE travel −1…1 scaled by 250/124 and 250/2490 octaves respectively. Add 1 octave/V of pitch and 0.5 × FM depth octaves/V. LFO divides by 101. Limit the fundamental to 0.45 cycles/sample. PWM changes duty by 0.0904 × depth per volt, clipped to 0…1. Compare complete cycles including duty within one sample. The pulse and saw use edge correction in the existing DSP.

The design quotes about 1.8 V up and 0.7 V to re-arm. The saved law uses ≥2 V and ≤0.5 V even while tracking in Off. Hard resets phase on the rising edge. For a proposed Soft approximation, halve distance to the nearest wrap for edges within ⅛ cycle of it. A farther edge has no effect. Actual locking and high-frequency alias performance remain unmeasured.

## FOLD · 3U 6HP

**Current.** Code 3 has all four jacks and controls. Its [provisional law](../dsp/README.md) caps drive at 1, adds normalized bias and J3/5, repeats turns every two input units and uses 2.5 V scaling. It removes DC near 1.6 Hz. The lamps still need signals.

**Oracle.** J1 IN drives the folder with positive gain 0.75 at full RV1. Add RV2 depth × J2 FOLD CV / 5 to RV1 and clip to 0…1.4. Relative to the trimmed midpoint, the inverting 20 kΩ stage with 110 kΩ and 220 kΩ inputs adds −(5 × RV3 + J3 BIAS CV)/11 V of drive, using centered RV3 in −1…1. Test odd symmetry at center and asymmetry off center. Turn at ±0.4, 1.4, 2.4 and 3.5 V of internal drive with alternating ±3.5 V nominal peaks. Use a smooth overload bend past the last turn. Subtract the stationary bias contribution for the silent-input vector and scale by RV4 LEVEL. These are static transfer checkpoints before AC coupling. The overload test uses zero bias. Final J4 OUT needs bounded audio, the 1.6 Hz high-pass and a separate settling test. RV1's lamp follows positive drive including CV. RV4's lamp follows the positive output half-wave.

## B-MULT · 3U 2HP and 1U 6HP

**Current.** Code 6 already implements both 3U banks. The 1U geometry has no active tuple. No controls or indicators.

**Oracle.** J1 defaults to 0 V. Copy it to J2…J4, bounded at ±10 V. With J5 empty the same signal drives J6…J8 without extra delay. Insert a 0 V plug at J5 to silence B alone, change to −5 V and unplug to restore A. The 1U has only J1…J4. A change to 1U with any B plug or dependent address must be refused atomically. The fixture tests input loss only. Editor checks must cover outputs, bindings, monitor and undo.

## VCF · 3U 8HP

**Current.** Code 15 has J1 IN, J2…J4 frequency, resonance and gain CV, J5 LP and J8 OUT. All three sliders RV1…RV3 and their signed depths RV4…RV6 are live. J6 BP, J7 HP and the three effective-control lamps remain open. J8 already multiplies the unfiltered input by gain.

**Oracle.** Use 20 × 900^FREQ × 2^(depth × J2) Hz, clipped to 20…min(18000, 0.45 × rate). Use the VCA law for RES and GAIN. At 48 kHz and 1.2 kHz cutoff compare tones one decade below, at and one decade above cutoff. With w the ratio of bilinear-warped frequencies, LP = 1/(1−w² + j(2−1.75 RES)w), BP = −jw LP and HP = −w² LP. The sign follows the inverting integrators. Check LP against the current steady-state response while changing dry gain sample by sample. The design can self-oscillate above about 82% resonance. This bounded digital reference keeps Q at 0.5…4 and excludes that behavior.

## MIX4 · 3U 10HP

**Current.** Code 16 already has J1…J4, J5 OUT, J6…J10 CV and all ten controls. D11 CLIP lacks a display signal. The slider lamps need live sources.

**Oracle.** RV1…RV4 and RV5 master each use the linear VCA law with their own RV6…RV10 depth. Channel lamps show effective opening. Sum signed inputs after their gains. D11 watches either polarity at about 10.5 V before master. Limit the sum to ±11 V before multiplying by master. The master lamp follows positive OUT. Verify isolated inputs, zero master, cancellation, both overload polarities, clip recovery and silence. Muting the master leaves the upstream overload visible.
