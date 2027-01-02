# Bounded patch engine

See [the contracts](../contracts/README.md) for patch validation, enabled controls, defaults and pins, and [the processors](../dsp/README.md) for digital voltages and limitations. The engine owns cable delay, control events and monitor gain. The processors remain usable independently in a host with its own scheduler.

## Build and verify

Use Node 24, pnpm 11.5.2, the frozen install and a native C++17 compiler (`CXX`, default `c++`). On Linux, **set `ZIG` to the absolute path of Zig 0.14.1** for R02. Zig supplies Clang 19.1.7 for Wasm and builds the shared kernels for both targets. Both targets compile the same [engine.cpp](engine.cpp) with strict floating point and contraction disabled.

The [Central site workflow](../../.github/workflows/site.yml) checks the official Linux x86_64 archive against its pinned SHA-256, verifies the Zig version and exports `ZIG` through `GITHUB_ENV` before [verification](../../scripts/verify.sh). The tests and site build use that compiler. Locally, leaving `ZIG` unset selects LLVM Clang (`WASM_CXX`, default `clang++`) with wasm-ld. That build supports only ABI 1, rejects ABI 2 plans and skips the R02 test matrix.

```sh
pnpm install --frozen-lockfile
export ZIG=/path/to/zig
pnpm test:contracts
pnpm test:dsp
pnpm test:engine
out=$(mktemp -d)
node software/engine/build.mjs native "$out/engine.o"
node software/engine/build.mjs wasm "$out/engine.wasm"
```

The [build script](build.mjs) prints compiler versions, sizes and SHA-256 digests. Link the object using the C++ linker and include [engine.h](engine.h) from C or C++. The Wasm file is freestanding, requires bulk memory, has no imports and exports `memory` plus the C entry points. It reserves 1 MiB with a 128 KiB stack and cannot grow. Rebuild from source for a host. No binary is checked in or published by these commands.

The [private wide plan study](wide.md) uses a separate build and a checked
ABI 3 entry. It leaves these build commands, shipped images, APIs and host
capabilities unchanged.

## Host interface

1. Call `tzdm_create(rate)` outside the callback with the actual sample rate, 8000–384000 Hz. Check for null. A native handle owns one allocation. Each Wasm instance has four fixed slots. Handles own separate state, queues and buffers. Serialize access to each handle and use it only until `tzdm_destroy`. Use a fresh handle for a new rate or session. Discard messages for old sessions before calling the API.
2. Compile on the **control thread**. Pass the result of `openPatch` or a complete edited rack to [compileRack(rack, generation)](compile-v2.mjs). It validates against the contract, maps immutable IDs and host slots to direct indices and returns a 3,088-byte little-endian plan. Views and bindings stay with the caller. Use a positive, strictly increasing uint32 generation per edit. Start a new session before wrapping.
3. Native callers can build a zero-initialized `tzdm_plan` directly. For ABI 1 set the version, generation, count and the nodes in event index order. Use distinct canonical IDs (1–48 ASCII bytes, zero padded), model codes and explicit parameter values in [slot order](../contracts/host-map.json). Leave unused slots zero. Use `tzdm_connect` for each edge. It rejects unknown source models, invalid ports and second writers without changing the candidate. Discard the candidate on any error. Monitor and input addresses encode `1 + 4 * sourceIndex + outputSlot`, or zero for silence or no cable. Run `tzdm_validate` off-thread. The graph admits 0–32 modules and 0–64 cables. ABI 1 enables 3U OSC, looping linear AR and FOLD revision 1.
4. Hand over the complete plan between renders. In Wasm check the byte count against `tzdm_plan_bytes()` and copy the full image to `tzdm_plan_buffer(e)`. Call `tzdm_stage(e, planPointer)`. It checks the received image defensively, records matching IDs and models and copies into the single spare bank. No pointers into the caller's plan survive. A rejected edit leaves current sound, pending edit and events untouched. On success the next nonempty render swaps banks before frame zero. Adopt the edit and undo entry only after `tzdm_generation(e)` acknowledges that generation. Zero means no graph yet.
5. Render once per block with `tzdm_render(e, frames)`. Zero leaves everything untouched. More than 2048 frames fails without advancing time. Split longer requests. Read only the first `frames` values after success from `tzdm_volts(e)` (double) and `tzdm_monitor(e)` (float). In Wasm cache Float64Array and Float32Array views of length 2048 over the exported memory at those byte offsets. Copy out before the next block. Handle errors by silencing host playback.

Across compatible edits, a surviving ID and model keep oscillator phase, AR stage, smoothing, FOLD filter history and previous output voltages. A new ID or changed model starts fresh. A duplicate needs a new ID. No connections carry over implicitly. For deletion remove incident cables and update the monitor in the same candidate. Dangling endpoints fail validation.

Each frame reads all connected inputs from the previous frame before stepping any processor, including self-patches and fan-out. A new cable sees the surviving source's last sample unless the ABI 2 feedback or note safety rules below clear that history. New sources start with 0 V history. Feedback has no iterative solver. The monitor taps the current output directly. Only the monitor multiplies by 0.04 per volt, limits to ±0.25 and silences non-finite playback. Patching is instantaneous at the block boundary and can click. Parameter smoothing belongs to each kernel.

### Commands and failure handling

- `tzdm_set(e, generation, offset, node, parameter, value)` addresses zero-based slots in the staged generation, or the active one if none is pending. Use actual units and finite, in-range values. The unsigned offset counts samples from the start of the next nonempty block. A value of 0 applies before frame zero. Larger offsets carry across blocks. Validate JS integers before calling Wasm and read generations unsigned with `>>> 0`.
- The 128-entry queue sorts at insertion. Equal timestamps retain submission order, so the last value for a slot wins. A full queue rejects the incoming command. A successful `tzdm_stage` replaces the complete parameter set and discards older queued controls.
- For a live edit the worklet uses `tzdm_stage_remap(e, plan)`. It validates the same image, then remaps queued controls in place by surviving ID and model code. Removed or replaced targets lose their controls. Keys and CC follow the same topology rules as `tzdm_stage`. Remaining sample counts and equal-frame order stay intact. No event is resubmitted, even when key-ups have taken the timeline past 128 entries. New commands still use the original admission limits.
- `tzdm_release(e, generation, offset)` schedules a monitor mute in a separate priority slot, even while already muted. Multiple requests coalesce at the earliest offset. That release survives edits, wins ties and drops remaining control events when it fires.
- Release and resume reject generation zero with `TZDM_INVALID` and any other mismatch with `TZDM_STALE`, leaving state unchanged. Target the staged generation if present. A release may target the first pending graph. `tzdm_resume(e, generation)` returns `TZDM_BUSY` until the graph is acknowledged and the release frame has rendered. For example, after a release at offset 4, resume stays busy through four frames and can succeed after the fifth.
- `tzdm_panic(e)` needs no generation. It cancels pending controls and any scheduled release and latches mute immediately for subsequent output. A later release still blocks resume. Samples already returned belong to the host. Raw processing continues. Only an explicit successful resume unmutes.
- Status codes are 0 OK, 1 invalid data, 2 capacity exceeded, 3 stale or wrong generation, 4 busy (pending edit or resume too early), 5 muted (control while muted or at/after release). Retry busy edits after acknowledgement. Never silently discard a failed command.
- Rendering performs no allocation, locking, I/O, graph search, memory growth or calls to JS. Each block copies at most 32 states on a swap, consumes or carries at most 128 ordinary commands plus 16 reserved key-ups and runs two bounded passes per frame. Each model has at most three inputs. The caller owns transport, scheduling between threads and stream lifecycle.

### ABI 2 and transient notes

Use the [combined rack reader](../contracts/rack-v2.mjs) and
[compileRack](compile-v2.mjs) on the control thread. A v1 rack still emits
ABI 1. A v2 rack emits ABI 2 even when all its modules have old revisions.
The [Playground editor](../web/editor.mjs) enables notes in the [rack host](../web/rack.mjs)
with `mountRack(initial, { notes: true })`. The host uses the combined compiler,
which delegates v1 racks to the [original compiler](compile.mjs). Lesson 01
opens by default in a fresh browser. Selecting lesson 02 loads the v2 voice.

Both images are 3,088 bytes. Check the length **and** validate the ABI.
For ABI 2, use the exact codes and sparse slots in the
[registry](../contracts/registry-v2.mjs). The first three codes retain the
original processors. [The Zig bridge](bridge.zig) calls the [R02 kernels](../dsp/voice.zig)
for codes 4–8. OSC pitch and ASR SIG occupy input 1, leaving input 0 empty.
AR parameter 2 stays reserved. Codes 10–12 remain test-only. Leave all
unused fields zero. Module outputs use `1 + 8 * node + slot` with actual
slot membership checked, including B-MULT slots 0–5. For native adapter
cables write the address directly to an empty node input before validation.
Addresses 257–260 are cable origins only and each connection uses one cable.

| Address | Endpoint | Voltage |
| --- | --- | --- |
| 257 | @test.pitch | (note − 60) / 12, initially zero |
| 258 | @test.gate | +5 while held, otherwise zero |
| 259 | @test.velocity | 5 × active velocity / 127, otherwise zero |
| 260 | @test.cc1 | 5 × most recent CC1 / 127, initially zero |

- `tzdm_note_on(e, generation, offset, owner, note, velocity)`,
  `tzdm_note_off(e, generation, offset, owner, note)` and
  `tzdm_cc1(e, generation, offset, value)` accept integer-valued doubles
  to reject invalid numbers before Wasm i32 coercion. Generation is a
  positive uint32, offset a uint32, owner 0–15 and all other values 0–127.
  No input device or MIDI permission is used.
- Assign separate owner numbers to independent sources. Each (owner, note)
  can be down once. The last key pressed wins. Repeated presses do nothing.
  Releasing the winner restores the previous held pitch and velocity
  without a low gate. The final release holds pitch and lowers the gate,
  allowing the ASR tail through. Velocity zero means key-up. An unmatched
  key-up has no effect. Each adapter connection adds one sample of delay.
- The [timeline](events.hpp) shares 128 ordinary entries across all commands
  except monitor mute. Equal offsets retain submission order. Key-up also
  has 16 reserved entries. Exhausting those triggers immediate panic and
  returns `TZDM_CAPACITY`. Monitor mute leaves raw held notes processing,
  accepts key-up and drops outstanding controls, CC and note-ons when it
  fires. Use panic on interruption.
- Target the staged generation immediately after successful staging,
  including for key-up. An older generation returns `TZDM_STALE`. A host
  must handle refusal, clear stale session messages and never lose a release.
  Reorder, parameter changes and unrelated edits preserve held keys and
  scheduled adapter events. Use `tzdm_stage_remap` to keep slot automation.
- Use `tzdm_stage_reset(e, plan)` for import, reset, lesson replacement or
  undo requiring fresh state, even when IDs match. Invalid candidates never
  clear events or state.
- Panic clears the adapter, its downstream processor states and all events.
  If either bank in a pending swap uses ABI 2, panic cancels that swap.
  Read the active generation again and discard the cancelled edit. Never
  reuse its generation. When the first edit was cancelled, stage a higher
  generation and render before resuming. Ordinary ABI 1 swaps keep their
  original panic behavior.

### ABI 2 edits and feedback

[Staging](topology.hpp) follows each adapter signal downstream and also
checks every upstream contributor to those outputs. For example, even with
pitch unplugged, the oscillator feeds FOLD and contributes to the gated
filter and mixer. B-MULT A and B have independent delayed outputs. When
B is empty it follows the driver of A without another sample of latency.
Patching B displaces that normal even when the new signal is 0 V.

Reordering, changing controls or monitor, and editing unrelated wiring
preserve held keys and future releases. A change to an adapter destination,
the identity or model of a required processor, or the wiring of a required
input invalidates the shared note source. This includes filling an empty
input on the required path. The engine cancels queued events, drops held
keys and clears the old adapter-driven processor states and delayed voltages
at the swap. This can cut off a tail. Ordinary note-off still renders the
ASR release. An independent input source such as an unpitched oscillator
keeps running.

Feedback remains legal with one sample per cable. When a loop is formed or
its input wiring changes, all members of that loop start with fresh state.
An unchanged independent loop retains its history, including through panic.
A live signal can drive a loop again. Panic clears the adapter-driven path
even through feedback, and resuming cannot replay a previous key. A free
oscillator or a separate gate source can still produce raw voltage while
the monitor is muted. Dependency analysis uses at most 64 output groups
during staging. Rendering applies the precomputed reset flags.

## Regression evidence

[The test runner](test.mjs) runs in [Central site validation](../../scripts/verify.sh). Instrumented native and Wasm builds add a voltage source, pass-through and Schmitt test sink only for [graph assertions](checks.cpp). The sink rises at ≥2 V and rearms at ≤1.2 V using the [TRIG convention](../../signals/jacks/tzdm-sh.json). Production builds always exclude these three test models.

The production Wasm is compared with [native traces](traces.cpp) and a direct kernel reference with explicit sample delays. Tolerance is 10⁻⁸ V absolute per raw sample and 10⁻⁸ per monitor sample. Event placement must match the exact frame. Each of the 12 study cases renders one second at 44.1, 48 and 96 kHz. A 4099-frame dual-CV event stream also covers 24 and 36 kHz. Every combination uses blocks of 1, 16, 64, 128, 192, 257, 512 and 2048 with final tails as needed.

The 36 v1 digests identify the old renderer only. The study's parallel audio and ENV paths each gain one sample of latency. A serial chain gains one per cable. FOLD's provisional 2.5 V scale times 0.04 preserves the study's nominal 0.10 playback gain before limiting. Double-precision phase accumulation changes edge samples, especially for SAW and PUL. Smoothing runs continuously while a source is delayed. These are offline checks with no browser, hardware, SDK or real-time performance claim.

### R02 regression with Zig 0.14.1

[The production tests](voice-test.mjs) compare six taps from separate
native and production Wasm renders at 8, 24, 36, 44.1, 48, 96 and 384 kHz.
Each rate uses all eight block sizes above, a 4099-frame request split
as 2048 + 2048 + 3 and a changing sequence of all nine sizes. The
[native driver](voice-traces.cpp) also checks each raw lesson sample
against [direct kernels](../dsp/trace.zig). The 400 ms lesson uses the
frozen 40/100 ms ramps with gate high from 120 to 250 ms. The separate
80 ms fall diagnostic stays in the processor suite.

Across 2,560,400 lesson frames per tap the observed maximum raw and
monitor differences were zero. At 48 kHz the first nonzero MIX4 sample
was frame 5764 (zero-based) and the first sample of continuous final zero
was 16803. These include adapter delay, pre-update ASR output and two more
cables to MIX4. During 200–245 ms the peak was 1.41873 V and the aligned
LP gain was one. Before 117 ms and from 370 ms onward the maximum absolute
and half peak-to-peak raw values and the monitor peak were zero. LP still
peaked at 0.65986 V after 370 ms. The [diagnostic LP opening and stored
circuit comparison](../dsp/README.md) are separate measurements.

Another 286,930 frames per tap check offsets 0, 1, 127, 128, 2047, 2048
and 4097 with a 4099-frame sequence. The reference checks the four
adapter voltages, phase continuity and ASR timing independently. Additional
checks cover malformed images, non-finite data, feedback, four simultaneous
handles, disconnected MIX4 CV, key ownership, queue pressure, cancellation,
held edits and fresh handles at changed rates.

[Topology regressions](topology-test.mjs) replay identical plans and
commands on the production Wasm and native object. They compare raw and
monitor buffers byte for byte. At 48 kHz, replacing a held gate with MIX4
self-feedback or breaking the B-MULT normal with B feedback must yield
zero on both the feedback output and ASR for 98,304 frames, during panic
and after resume. Removing the oscillator at frame 2048 must cancel a note
scheduled for frame 8193, including after undo with pitch unplugged.
Controls check the original release frame after reorder, an independent
VCF feedback loop, a newly closed two-processor loop, a pending edit at
panic, sparse addresses and invalid event values.

## Signal scenario coverage

These are software tests. The eight names come from [the committed simulations](../../signals/patches.py). The 47 stored assertions remain separate evidence. No electrical or device measurements are inferred.

| Scenario | Digital assertion here | Deferred and why |
| --- | --- | --- |
| `voice` | 220 Hz TRI → FOLD → VCF → MIX4, 8 V ASR through B-MULT, raw floors and gain | Physical loading and analog calibration remain open. |
| `env-full-depth` | AR spans 0–8 V. The processor tests check +5 V at full FOLD depth. The graph routes the same ENV to both CVs. | The DSP suite sweeps MIX4 depth. Physical AO, dry VCF gain and loading remain outside this rack. |
| `pitch` | OSC at 220 Hz and timed TUNE changes stay aligned with the kernel. | Revision 2 tests 110, 220 and 440 Hz via pitch. Physical impedance and AB remain outside this test. |
| `random-melody` | Deferred | No NOISE, sample and hold, AR EOC or OSC pitch jack. A loop alone cannot verify capture, droop or pitch. |
| `gates` | A 100 Hz bipolar PUL gives 12 rising edges in 120 ms through a delayed test sink. Hysteresis suppresses chatter. | AR EOC and STG, OSC sync and a real sample-and-hold circuit are absent. |
| `highest` | Deferred | MINMAX crossings, OR and AND need a separate processor. |
| `mixdown` | SIN → FOLD in the study matrix. Concurrent TRI and SAW are checked by the processor suite. | No noise, AB selector, MIX5 or AO for leakage, summing or inverting gain. |
| `selected-offset` | Deferred | No SEL-V or LFO range. The scenario's 500 Hz carrier also exceeds the 440 Hz sketch limit. |

## Physical racks and the native host boundary

Use [compilePhysicalRack(rack, generation)](compile-v3.mjs) after explicit
v3 import or migration. It checks the whole document before packing. The
[first eight tuples](../contracts/test/vectors-v3/descriptor.json) fit ABI 2.
Codes 13–16 are refused here. The Playground uses the [wide engine](wide.md).
Even a migrated lesson 01 uses ABI 2 in this mode. The original compilers
still emit the unchanged legacy images. Keep legacy fan-out on a separate
playback handle. A v3 file version is never an ABI number.

### C API for N

Use Zig 0.14.1 for these entry points. Check every status before proceeding.
[The native driver](voice-traces.cpp) and [differential suite](physical-test.mjs)
use the production object, the same bytes as Wasm and one serial owner per handle.

| Capability | Calls and constraints | Exercised result |
| --- | --- | --- |
| Native builder | Fill all nodes, IDs, default controls and generation first. Call `tzdm_connect_physical(plan, bytes, address, destination, input)` once per plug. Use the ABI 2 OUT address and zero-based destination node and slot. | 924 directed pairs, both starts, 48 self-routes. Repeated endpoints and inactive slots leave the image untouched. |
| Checked admission | `tzdm_validate_physical(plan, bytes)` also runs the legacy structural checks. Require exactly 3,088 bytes. | ABI 1, wrong length, holes and repeated module or test outputs refused. The 32-node, 64-cable image and monitored connected outputs pass. |
| Live edit and replacement | `tzdm_stage_physical_remap(e, plan, bytes)` or `tzdm_stage_physical_reset(e, plan, bytes)`. After nonempty render check `tzdm_generation(e)`. | Busy and stale rejected. A refused branch preserves the held voice. Remap preserves compatible state and reset clears it. |
| One temporary control | `tzdm_preview(e, generation, node, slot, value)` enters the ordinary queue at offset zero. Await a nonempty render for each accepted value. Stage the final plan once or use `tzdm_cancel_preview(e, generation)` and render to restore the pre-gesture parameter. | No extra priority. Full queue returns capacity. A second outstanding preview or stage returns busy. Panic restores the target even before a pending swap. Smoothing still belongs to the processor. |
| Probe selection | `tzdm_select_probes(e, generation, addresses, count)` copies up to eight distinct uint32 addresses. Native callers can supply their own array. Wasm uses `tzdm_probe_buffer(e)`. Pass zero count to disable. | Invalid, duplicate, stale or busy selections preserve prior taps. A successful swap clears the selection. |
| Voltage read | Read `tzdm_probe_results(e)` after each nonempty render and before the next call. One 40-byte `tzdm_reading` per selected address, in order. | Native and Wasm records match byte for byte. Probe-on and probe-off raw and monitor samples match exactly. |

For OUT use addresses 1–256 with sparse slot checks, or 257–260 for the test
strip. For IN use `261 + 3 * node + slot`. Preserve the port ID alongside the
address and resolve it again after a swap. Each reading has a uint64 start
frame since handle creation, frame count, minimum, maximum, last volts and
flags for the last sample. OUT is the newly published value. Connected IN
is the delayed driver before receiver limiting. An open B-MULT B reads the
effective limited A normal. A connected zero breaks it. Other open inputs
read zero. CONNECTED counts plugs only. NORMAL_ZERO and NORMAL_A distinguish
the two defaults. THRESHOLD identifies ASR SIG and HIGH reports its actual
hysteresis state. Other ports have no threshold indication.

### Browser handoff

Pass `{ physical: physicalRuntime }` to [mountRack](../web/rack.mjs) using
the opt-in export from [compile-v3.mjs](compile-v3.mjs). The default browser
entry keeps its own legacy imports. A physical host accepts a v3 object or
raw text through the v3 reader. Branched imports require separate legacy
playback or confirmed conversion. Reuse the host's acknowledged state and
history when integrating the editor.

- `beginAudition(instance, key, expectedActive)` returns `preview(value)`,
  `cancel()` and `commit(value)`. Keep one gesture at a time. Repeated
  calls during flight share the next promise and replace its value. End
  invalidates unsent work with `{ superseded: true }`. Await the final call.
  The processor acknowledges a successful preview or restoration only after
  rendering. Receipts carry session, generation, command sequence and first
  affected frame. A refused edit restores the temporary target. A missing
  preview receipt or failed restoration closes the session. The next explicit
  Start uses the last acknowledged document, muted until Resume.
- Subscribe with `onProbes(listener)` and call `selectProbes(ids, expectedActive)`
  on the running graph. Pass an empty list to clear. Re-select after a graph
  edit. Packets carry session, generation, selection sequence, first frame,
  frames, sample rate, cumulative dropped windows since selection and readings
  keyed by port ID. The worklet reports at most 24 windows per second with
  one outstanding packet. A late packet returns credit without updating the
  new selection. Two reusable accumulators keep probe storage independent
  of sample rate. The monitor scope has its own credit.
- The queue remains 128 ordinary events plus 16 reserved releases. The host
  coalesces preview traffic to one in flight and one pending value. Retain
  key-up and panic handling across edits. No active gesture, selection or
  voltage belongs in a saved document.

### Repeating the timing diagnostic

Use `node software/engine/measure.mjs BEFORE.wasm AFTER.wasm` with production
Zig builds. This times the six-node R02 voice with a held note at 48 kHz
in Node, after 1,000 warmup blocks. Each run times 10,000 blocks of 128
frames. The handle stride is the byte distance between adjacent fixed Wasm
slots. Memory stays at 1 MiB for four slots and a 128 KiB stack. A shared
runner can miss a 2.667 ms period. This diagnostic includes scheduling
delays and establishes no real-time guarantee. It excludes host messaging,
paint and physical listening. See the PR for the observed numbers.
