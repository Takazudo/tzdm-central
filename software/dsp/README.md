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
