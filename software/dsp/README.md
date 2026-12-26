# OSC, AR and FOLD in volts

[processors.hpp](processors.hpp) implements the three playable [model records](../contracts/models.mjs) at model revision 1 and DSP revision 1. Each monophonic C++17 instance owns its state. One call returns one sample in volts. The caller owns routing, cable delay, event timing, playback gain and monitor protection.

```cpp
#include "software/dsp/processors.hpp"

tzdm::dsp::Fold folder(48000);
tzdm::dsp::Fold::Controls knobs{};
tzdm::dsp::Fold::Inputs inputs{{true, 2.0}, {true, 1.5}, {false, 0.0}};
double volts = folder.process(knobs, inputs).out;
```

Use one object per module. Keep it between samples. `setSampleRate(hz)` preserves phase, envelope direction, control and filter history. `reset()` keeps the rate and restarts from phase zero, rising ENV at 0 V or empty filter history. A fresh instance takes the first controls immediately except LEVEL, which fades in from zero. Later controls use a one-pole smoother with coefficient `1 / (1 + 0.004 × sampleRate)`. Residuals below 10⁻¹² snap to target.

Pass actual Hz and seconds after applying UI tapers. Finite controls clamp to their ranges. Non-finite controls use their defaults. Rates clamp to 8–384 kHz and default to 48 kHz. For each `Input{connected, volts}`, disconnected or non-finite values contribute zero. A connected 0 V retains its flag. Jack values clamp at ±12 V as a numerical bound. CV passes directly, including DC. No allocation, I/O, locks, SDK, mutable global state or runtime math library is needed by the processors.

| Processor | Controls in declaration order | Output IDs |
| --- | --- | --- |
| `Osc` | `hz` 55–440 Hz, default 110 | `sin`, `tri`, `saw`, `pul` |
| `Ar` | `rise`, `fall` 0.01–3 s each, defaults 0.18 and 0.76 | `env` |
| `Fold` | `fold` 0–1, `depth` ±1, `bias` ±1, `level` 0–1. Defaults are `{0.28, 0.38, 0, 0.68}` | `out` |

**OSC** returns all four waves at one phase before advancing it by Hz / sample rate. Each is nominally ±5 V. SIN and TRI start at the trough and peak half a cycle later. SAW rises and wraps. PUL is positive for the first half-cycle. A two-sample polyBLEP correction centres the SAW wrap and both pulse transitions at 0 V and reduces edge aliasing. SIN uses a polynomial on a quarter-cycle. TRI corners and the nonlinear folder can alias. There is no oversampling.

**AR** loops linear 0 → 8 → 0 V ramps. The current stage moves by 8 / (seconds × sample rate) V per sample using the current smoothed time. Each endpoint is emitted once. At fixed controls a fractional duration rounds up to the next sample, allowing 10⁻⁹ V for arithmetic roundoff at the endpoint.

**FOLD** takes `in`, `foldCv` and `biasCv` in that order, corresponding to `in`, `fold-cv` and `bias-cv`. Its transfer and gain are provisional.

- Drive is `clamp(fold + depth × foldCv / 5, 0, 1)`. At +1 depth, +5 V adds a full unit. Negative depth inverts only this modulation.
- Offset is `clamp(bias + biasCv / 5, -1, 1)`. The independent +5 V per unit is provisional.
- Reflect `drive × in + offset` at ±1, repeating every four units. Subtract the offset so a silent input stays silent even with moving BIAS CV.
- Subtract a one-pole DC estimate near 1.6 Hz from this audio signal only. Multiply by `2.5 × level` V. Both the shaped value and its running estimate stay within ±2, giving a conservative ±10 V output bound. Muting, zero net drive and unplugging settle to exact silence after smoothing and filter decay.

The earlier fixed study selected one wave and returned a scaled playback sample. Here the shared-phase outputs are simultaneous, timing uses double precision, AR changes are smoothed and both CVs can be connected. At the same drive, multiplying OUT by 0.04 reproduces the study's nominal 0.10 gain convention. Floating-point phase accumulation and corrected edges can produce different samples. No graph, hardware accuracy or device performance is implied.

## Regression checks

Run `pnpm test:dsp` with Node 24, pnpm 11.5.2, a native C++17 compiler (`CXX`, default `c++`) and LLVM Clang (`WASM_CXX`, default `clang++`) with wasm-ld. Alternatively set `ZIG` to the Zig 0.14.1 executable for the Wasm build. Use ordinary IEEE arithmetic without fast-math. Both test builds disable floating-point contraction.

[The runner](test.mjs) compiles temporary model assertions and [the same probes](test.cpp) for both targets. It checks independent renders against interleaved instances, destruction, reset and continuation exactly, exercises sample-rate changes, pitch, phase, envelope timing, CV polarity, settling and bounds, and rejects Wasm imports. The two render sets cover 4,096 frames × six outputs × two instances at each of 24, 36, 44.1, 48 and 96 kHz. Allow at most 10⁻⁸ V absolute difference per sample. The [repository verification script](../../scripts/verify.sh) runs this gate. No test binaries enter the site.

## R02 direct kernels · #87

[voice.zig](voice.zig) adds the five [registry](../contracts/registry-v2.mjs)
codes below. Create one state per instance with `.{}`, reset by assigning
`.{}` and pass `Timing.init(rate)` to each step. Replacing timing preserves
state. Rates, jack sanitation and control smoothing follow R01. New knobs
take their first value immediately. The kernel API takes named signals,
without host padding. The caller must preserve all reserved slots.

| Code | Processor | Inputs by host slot | Parameters by host slot | Outputs |
| --- | --- | --- | --- | --- |
| 4 | Osc2 | reserved, pitch | hz, reserved | sin, tri, saw, pul, reserved |
| 5 | Ar2 | reserved, sig | rise, fall, reserved | env, reserved |
| 6 | bMult | a-in, b-in | none | a-out-1…3, b-out-1…3 |
| 7 | Vcf | in, freq-cv | freq, res, depth | lp |
| 8 | Mix4 | in1, cv1 | level1, depth, master | out |

Codes 1–3 still use the original C++ processors. No engine dispatch,
binary interface, event source or live capabilities change here.
[trace.zig](trace.zig) and [trace.cpp](trace.cpp) link only in tests.

- OSC advances by smoothed TUNE × 2^pitch V divided by rate, capped at
  0.45 cycles/sample to keep the fundamental below Nyquist. The same
  polynomial waveforms and edge corrections as R01 apply. Pitch changes
  take effect immediately without restarting phase. Aliasing remains possible.
- AR returns the pre-update envelope. At ≥2 V it rises at 8 V per RISE
  duration and holds at 8 V. At ≤1.2 V it falls at 8 V per FALL duration
  to zero. In between, the previous gate state persists. Reversals start
  at the current voltage. Revision 2 is fixed linear ASR.
- B-MULT clips copies at ±10 V. Only a disconnected J5 takes J1.
  HOAUC HYCW-PJ301CM-146B uses 1/S sleeve, 2/TN switch and 3/T tip
  in the [project record](../../.claude/skills/component-hoauc-hycw-pj301cm-146b/facts.json).
  A zero-volt cable opens TN. The stored simulation uses one 1U bank.
  The [3U normal](https://github.com/Takazudo/tzdm-b-mult/blob/855633fca7ed7482081aec8048e0c6250c60bbce/hardware/shared/gen/spec.py#L107-L118)
  comes from the design.
- VCF uses a trapezoidal two-integrator low-pass with cutoff
  `20 × 900^freq × 2^(depth × cv)` Hz limited to 20…min(18000, 0.45 × rate).
  Damping is 2 − 1.75 × RES, giving Q 0.5…4. State limits are ±48,
  output ±12 V. This provisional mapping excludes self-oscillation,
  calibration and the independent dry GAIN path. No 5 V rule applies
  to frequency CV.
- MIX4 returns `in1 × clamp(level1 + depth × cv1 / 5, 0, 1) × master`.
  Only controls slew. CV passes directly. There is no threshold mute.
  Both depth parameters use signed values, with ideal electrical travel
  mapped once by d = 2w − 1. The [Alpha RV09AF-40-25K-B100K-0C85 record](../../.claude/skills/component-alpha-rv09af-pots/facts.json)
  permits 40–60% at midpoint. Mechanical taper and jack fit remain
  [open](../../doc/src/content/docs/verification/holds.mdx). No servo,
  resistor dead zone or physical tolerances are modeled.

### Reproduce and interpret

Run `ZIG=/path/to/zig pnpm test:dsp` with Zig 0.14.1 on Linux, or run
`node software/dsp/voice-test.mjs` for R02 alone with Zig on PATH.
The [Central site workflow](../../.github/workflows/site.yml) pins Zig 0.14.1
for verification and the site build. A local Clang-only run without `ZIG`
reports that it skipped the R02 tests.
[laws.zig](laws.zig) tests the laws independently. The [runner](voice-test.mjs)
checks the frozen lesson, builds native and import-free Wasm probes and
compares samples within 10⁻⁸ V. It tests 24/36/44.1/48/96 kHz and
8/384 kHz limits at blocks 1/16/64/128/192/257/512/2048/4099, short tails
and changing Wasm blocks. The fixture uses the actual R01 FOLD, checks
zero-pitch waves against R01 directly and runs an independent changing
pitch probe. Gate high spans [120,250) ms in 400 ms with one sample per
cable. The lesson uses 40/100 ms and a separate run uses 40/80 ms.

The 1 V DC sweep covers −12…+12 V and back at 1 mV resolution, LEVEL 1
zero, MASTER unity. Gain starts at zero at 0 V and opens in the indicated
direction. First crossing uses strictly greater than 97% of observed
maximum in that direction, subject to floating-point rounding.

| Travel | Active slope / V | Maximum | First CV (V) |
| --- | --- | --- | --- |
| 0 | −0.20 | 1 | −4.851 |
| 0.25 | −0.10 | 1 | −9.701 |
| 0.5 | 0 | 0 | none |
| 0.65 | +0.06 | 0.72 | +11.640 |
| 0.8 | +0.12 | 1 | +8.084 |
| 0.8125 | +0.125 | 1 | +7.761 |
| 1 | +0.20 | 1 | +4.851 |

### Comparison with stored evidence

[Stored ngspice 42 results](../../signals/results.json) and
[stimuli and measurement windows](../../signals/patches.py) are references.
The circuit fixture replays separately simulated AR into the voice and
uses ideal 220 Hz oscillator excitation. Its 0.42/0.50 timing travels
have no assumed conversion to seconds. No new circuit simulation or
physical measurement was performed.

| Quantity | Digital at 48 kHz | Stored circuit |
| --- | --- | --- |
| ENV peak / copy error | 8 V / 0 mV | 8.007 V / 0.05229 mV |
| FOLD held peak | 1.702 V absolute | 3.28 V cycle amplitude |
| LP top/rest mean cycle amplitude | 2.150× | 7.295× |
| MIX4 held gain | 1 aligned | 1.030 |
| MIX4 pre/post cycle amplitude | 0 / 0 mV | 0.005161 / 0.005168 mV |
| MIX4 opening, lesson / full depth | 7.761 / 4.851 V DC sweep | 7.883 / 4.815 V |
| Full depth with external ×0.625 | 7.761 V | 7.483 V behind AO |

The provisional FOLD level and lesson LP opening fall below the circuit
targets of 2.5 V and 3×. The separate digital LP diagnostic drives
the same 1 V peak 1 kHz sine for 100 ms at each CV and measures the last
50 ms. At 0/4/8 V the peaks are 0.0463/0.2344/0.7611 V, a 16.4× opening.
The stored dry VCF OUT gain of 1.016 and opening at 4.815 V apply only
to that separate path. External scaling is arithmetic only.

At 48 kHz the raw lesson MIX4 peak is 1.419 V during 200–245 ms.
Before 117 ms and from 370 ms onward its absolute and half-peak-to-peak
floors are zero, including DC. LP still peaks at 0.660 V after 370 ms.

The [engine](../engine/README.md) schedules notes for this voice. The
[Playground](../../doc/src/content/docs/playground/index.mdx) runs lesson 02
through the [AudioWorklet](../web/worklet.mjs). The [built-route tests](../../scripts/playground.mjs)
compare Chromium’s raw and monitor samples with production Wasm at the
actual audio context rate, including the release tail. These digital checks
leave physical validation and human listening trials open.
