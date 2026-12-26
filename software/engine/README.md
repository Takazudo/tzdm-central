# Bounded patch engine

See [the contracts](../contracts/README.md) for patch validation, enabled controls, defaults and pins, and [the processors](../dsp/README.md) for digital voltages and limitations. The engine owns cable delay, control events and monitor gain. The processors remain usable independently in a host with its own scheduler.

## Build and verify

From the repository root use Node 24, pnpm 11.5.2 and the frozen install. Supply a native C++17 compiler (`CXX`, default `c++`) and LLVM Clang with wasm-ld (`WASM_CXX`, default `clang++`). For a pinned Wasm toolchain set `ZIG` to the absolute path of Zig 0.14.1, which provides Clang 19.1.7 and takes precedence. Both targets compile the same [engine.cpp](engine.cpp) with strict floating point and contraction disabled.

```sh
pnpm install --frozen-lockfile
pnpm test:contracts
pnpm test:dsp
pnpm test:engine
out=$(mktemp -d)
node software/engine/build.mjs native "$out/engine.o"
node software/engine/build.mjs wasm "$out/engine.wasm"
```

The [build script](build.mjs) prints compiler versions, sizes and SHA-256 digests. Link the object using the C++ linker and include [engine.h](engine.h) from C or C++. The Wasm file is freestanding, requires bulk memory, has no imports and exports `memory` plus the C entry points. It reserves 1 MiB with a 128 KiB stack and cannot grow. Rebuild from source for a host. No binary is checked in or published by these commands.

## Host interface

1. Call `tzdm_create(rate)` outside the callback with the actual sample rate, 8000–384000 Hz. Check for null. A native handle owns one allocation. Each Wasm instance has four fixed slots. Handles own separate state, queues and buffers. Serialize access to each handle and use it only until `tzdm_destroy`. Use a fresh handle for a new rate or session. Discard messages for old sessions before calling the API.
2. Compile on the **control thread**. Pass the result of `openPatch` or a complete edited rack to [compileRack(rack, generation)](compile.mjs). It validates against the contract, maps immutable IDs and host slots to direct indices and returns a 3,088-byte little-endian plan. Views and bindings stay with the caller. Use a positive, strictly increasing uint32 generation per edit. Start a new session before wrapping.
3. Native callers can build a zero-initialized `tzdm_plan` directly. Set ABI 1, generation, count and the nodes in event index order. Use distinct canonical IDs (1–48 ASCII bytes, zero padded), model codes and explicit parameter values in [slot order](../contracts/host-map.json). Leave unused slots zero. Use `tzdm_connect` for each edge. It rejects unknown source models, invalid ports and second writers without changing the candidate. Discard the candidate on any error. Monitor and input addresses encode `1 + 4 * sourceIndex + outputSlot`, or zero for silence or no cable. Run `tzdm_validate` off-thread. The graph admits 0–32 modules and 0–64 cables. Only 3U OSC, looping linear AR and FOLD revision 1 are enabled.
4. Hand over the complete plan between renders. In Wasm check the byte count against `tzdm_plan_bytes()` and copy the full image to `tzdm_plan_buffer(e)`. Call `tzdm_stage(e, planPointer)`. It checks the received image defensively, records matching IDs and models and copies into the single spare bank. No pointers into the caller's plan survive. A rejected edit leaves current sound, pending edit and events untouched. On success the next nonempty render swaps banks before frame zero. Adopt the edit and undo entry only after `tzdm_generation(e)` acknowledges that generation. Zero means no graph yet.
5. Render once per block with `tzdm_render(e, frames)`. Zero leaves everything untouched. More than 2048 frames fails without advancing time. Split longer requests. Read only the first `frames` values after success from `tzdm_volts(e)` (double) and `tzdm_monitor(e)` (float). In Wasm cache Float64Array and Float32Array views of length 2048 over the exported memory at those byte offsets. Copy out before the next block. Handle errors by silencing host playback.

A surviving ID and model keep oscillator phase, AR stage, smoothing, FOLD filter history and previous output voltages. A new ID or changed model starts fresh. A duplicate needs a new ID. No connections carry over implicitly. For deletion remove incident cables and update the monitor in the same candidate. Dangling endpoints fail validation.

Each frame reads all connected inputs from the previous frame before stepping any processor, including self-patches and fan-out. A new cable sees the surviving source's last sample. New sources start with 0 V history. Feedback has no iterative solver. The monitor taps the current output directly. Only the monitor multiplies by 0.04 per volt, limits to ±0.25 and silences non-finite playback. Patching is instantaneous at the block boundary and can click. Parameter smoothing belongs to each kernel.

### Commands and failure handling

- `tzdm_set(e, generation, offset, node, parameter, value)` addresses zero-based slots in the staged generation, or the active one if none is pending. Use actual units and finite, in-range values. The unsigned offset counts samples from the start of the next nonempty block. A value of 0 applies before frame zero. Larger offsets carry across blocks. Validate JS integers before calling Wasm and read generations unsigned with `>>> 0`.
- The 128-entry queue sorts at insertion. Equal timestamps retain submission order, so the last value for a slot wins. A full queue rejects the incoming command. Successful edits replace the complete parameter set and discard older queued controls. Resubmit any automation wanted on the new graph.
- No playable model has a note input. `tzdm_release(e, generation, offset)` schedules a monitor mute in a separate priority slot, even while already muted. Multiple requests coalesce at the earliest offset. That release survives edits, wins ties and drops remaining control events when it fires.
- Release and resume reject generation zero with `TZDM_INVALID` and any other mismatch with `TZDM_STALE`, leaving state unchanged. Target the staged generation if present. A release may target the first pending graph. `tzdm_resume(e, generation)` returns `TZDM_BUSY` until the graph is acknowledged and the release frame has rendered. For example, after a release at offset 4, resume stays busy through four frames and can succeed after the fifth.
- `tzdm_panic(e)` needs no generation. It cancels pending controls and any scheduled release and latches mute immediately for subsequent output. A later release still blocks resume. Samples already returned belong to the host. Raw processing continues. Only an explicit successful resume unmutes.
- Status codes are 0 OK, 1 invalid data, 2 capacity exceeded, 3 stale or wrong generation, 4 busy (pending edit or resume too early), 5 muted (control while muted or at/after release). Retry busy edits after acknowledgement. Never silently discard a failed command.
- Rendering performs no allocation, locking, I/O, graph search, memory growth or calls to JS. Each block copies at most 32 states on a swap, consumes or carries at most 128 controls and runs two bounded passes per frame. Each model has at most three inputs. The caller owns transport, scheduling between threads and stream lifecycle.

## Regression evidence

[The test runner](test.mjs) runs in [Central site validation](../../scripts/verify.sh). Instrumented native and Wasm builds add a voltage source, pass-through and Schmitt test sink only for [graph assertions](checks.cpp). The sink rises at ≥2 V and rearms at ≤1.2 V using the [TRIG convention](../../signals/jacks/tzdm-sh.json). No gate input is added to a playable model.

The production Wasm is compared with [native traces](traces.cpp) and a direct kernel reference with explicit sample delays. Tolerance is 10⁻⁸ V absolute per raw sample and 10⁻⁸ per monitor sample. Event placement must match the exact frame. Each of the 12 study cases renders one second at 44.1, 48 and 96 kHz. A 4099-frame dual-CV event stream also covers 24 and 36 kHz. Every combination uses blocks of 1, 16, 64, 128, 192, 257, 512 and 2048 with final tails as needed.

The 36 v1 digests identify the old renderer only. The study's parallel audio and ENV paths each gain one sample of latency. A serial chain gains one per cable. FOLD's provisional 2.5 V scale times 0.04 preserves the study's nominal 0.10 playback gain before limiting. Double-precision phase accumulation changes edge samples, especially for SAW and PUL. Smoothing runs continuously while a source is delayed. These are offline checks with no browser, hardware, SDK or real-time performance claim.

## Signal scenario coverage

These are software tests. The eight names come from [the committed simulations](../../signals/patches.py). The 47 stored assertions remain separate evidence. No electrical or device measurements are inferred.

| Scenario | Digital assertion here | Deferred and why |
| --- | --- | --- |
| `voice` | 220 Hz TRI → FOLD, two identical ENV copies and 8 V loop peak in the live edit and timing checks | ASR gate, buffered multiple, VCF, MIX4, gain and loading require models outside this rack. |
| `env-full-depth` | AR spans 0–8 V. The processor tests check +5 V at full FOLD depth. The graph routes the same ENV to both CVs. | AO scaling, VCF and MIX4 saturation and load curves require their respective models. |
| `pitch` | OSC at 220 Hz and timed TUNE changes stay aligned with the kernel. | No 1 V/oct jack, split, AB or scope impedance in revision 1. No cents error inferred. |
| `random-melody` | Deferred | No NOISE, sample and hold, AR EOC or OSC pitch jack. A loop alone cannot verify capture, droop or pitch. |
| `gates` | A 100 Hz bipolar PUL gives 12 rising edges in 120 ms through a delayed test sink. Hysteresis suppresses chatter. | AR EOC, SIG and STG, OSC sync and a real sample-and-hold circuit are absent. |
| `highest` | Deferred | No MINMAX, gated AR, MIX4 or VCF to evaluate crossings, OR, AND or gain. |
| `mixdown` | SIN → FOLD in the study matrix. Concurrent TRI and SAW are checked by the processor suite. | No noise, AB selector, MIX5 or AO for leakage, summing or inverting gain. |
| `selected-offset` | Deferred | No SEL-V, LFO range or VCF. The scenario's 500 Hz carrier also exceeds the 440 Hz sketch limit. |
