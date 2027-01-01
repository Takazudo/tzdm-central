# Native patch replay and stereo host mock

This is the N handoff for [#102](https://github.com/Takazudo/tzdm-central/issues/102).
The native path reads bytes, constructs an engine image and renders without a
browser, device, SDK or open view. It uses the [merged C API](../engine/engine.h)
at base `ee125207d8b16a6cc9401c60bcb1dc75ecdadc0f`. The existing players and
their URLs are unchanged.

## Reproduce

From the repository root use Node 24, pnpm 11.5.2, a C11 compiler and C++17
with binary64 `from_chars` and `to_chars`. Set `ZIG` to the absolute executable
from the SHA-verified [CI archive](../../.github/workflows/site.yml). The
[runner](test.mjs) requires Zig 0.14.1 and builds in temporary storage.
Run the native suite explicitly alongside the existing checks.

```sh
pnpm install --frozen-lockfile
pnpm test:contracts
pnpm test:engine
node software/native/test.mjs
```

The default suite guards ordinary C++ scalar and array allocation and
deletion during render, including the engine's nothrow allocation path.
Run `node software/native/test.mjs --sanitize` separately for ASan and
UBSan. This build lets the sanitizer runtime intercept allocations. It
instruments the C and C++ code and leaves the Zig object as built by the
engine. LeakSanitizer requires a runner that permits its process inspection.
Record a blocked leak check separately on restricted runners. No sanitizer
options are suppressed by the suite.

For a second Wasm runtime, install `wasmtime==51.0.0` in an isolated Python
environment and run `node software/native/test.mjs --wasmtime`. This adds
[byte comparisons](test/replay.py) against the same native traces with
independent block splitting and queued automation. The default suite needs
only Node's WebAssembly runtime.

To consume the C++ control code independently, generate the private include
once at build time. The [generator](generate.mjs) compares the live export
with the [portable descriptor](../contracts/test/vectors-v3/descriptor.json),
checks the sparse slots and embeds that data. Link the three objects below
with the engine and your own client using the C++ linker. Keep exception
handling on the control side. The engine uses its existing build flags.

```sh
out=$(mktemp -d)
node software/native/generate.mjs "$out"
node software/engine/build.mjs native "$out/engine.o"
for unit in json codec host; do
  c++ -std=c++17 -O2 -ffp-contract=off -I"$out" -c "software/native/$unit.cpp" -o "$out/$unit.o"
done
```

## Contract for I and U

**Control side.** Limit input before reading. [decode](codec.hpp) takes a
byte span and a positive generation. It checks UTF-8, 32 levels, duplicate
decoded keys, 128 KiB overall and 32 KiB for old files. Catch `Error` and
use its [code](../contracts/test/vectors-v3/diagnostics.json) and JSON Pointer
path. Never replace the current snapshot on failure. Treat returned documents
as immutable. Keep original bytes separate from the working document.
The wire caps count UTF-8 bytes. The binding address limit counts 97
UTF-16 code units before testing the instance and parameter separately,
matching JS diagnostic priority. Accepted identifiers remain ASCII.

- Physical documents include both layouts, cameras, pins, ordered modules
  and cables, opaque bindings, macros and orphan markers. Canonical bytes
  sort ASCII keys, normalize negative zero, use shortest round-trip numbers
  with ECMAScript cutovers and end in LF. The two layouts never affect slots.
- The study and unbranched v1/v2 racks migrate in memory. A branched rack
  retains exact original bytes, a JSON conflict list with cable identities and
  a read-only plan. Use a separate `Host(rate, Host::Mode::legacyPlayback)`.
  The playback handle refuses live remaps. A physical host refuses branches.
  Conversion needs an explicit reviewed copy via the
  [contract recovery flow](../contracts/README.md#legacy-recovery). There is
  no native split editor here.
- Physical images use ABI 2, 3,088 bytes, 32 nodes, 64 cables and output
  stride 8. ABI 1 uses stride 4 for read-only v1 fan-out. These are native
  structures. Byte replay targets little-endian binary64 platforms.
  Preserve null slots. Use `tzdm_connect_physical` and
  `tzdm_validate_physical` with the exact image length. Keep legacy validation
  on its own handle. The monitor consumes no plug.

**Ownership.** Give each rack one serial owner. Run construction, destruction,
`stage`, `save` and `rebuild` outside the audio callback and between renders.
[Host](host.hpp) is a portable mock. A platform bridge must serialize handoffs,
discard messages for retired handles and translate exceptions to statuses
before crossing into Swift. The view only consumes snapshots.

- Stage reset for imports, including identical IDs. Stage remap for edits.
  Use the staged generation for new events immediately, including key-ups.
  Advance the committed snapshot only after a nonempty render acknowledges
  that exact generation. A zero-frame call leaves the swap pending.
  A second stage returns busy. A cancelled generation stays spent.
- The [C client](test/boundary.c) exercises preview and cancellation directly.
  Allow one outstanding value and render before the next preview, cancel or
  commit. Select at most eight distinct addresses. Resolve them by stable
  ID from the acknowledged document again after a swap. Test OUTs are
  257–260 and IN is `261 + 3 * node + slot`. Each 40-byte reading covers the
  most recent engine render. Copy it before the next call. A dropped window
  needs no replay. The mock does not publish telemetry or own UI callbacks.
- Pass distinct planar float buffers. Long requests split at 2048, event
  boundaries and each active ramp sample. Both channels copy the same
  limited monitor. The optional diagnostic buffer contains raw double volts.
  The engine owns 128 ordinary events and 16 additional offs. Velocity zero
  releases the specified owner and note. Overflow of the release reserve
  panics. Panic also handles interruption and requires explicit resume.
- `save()` captures the last acknowledged document with applied macro
  values, excluding notes, queued targets, ramp time and handles. Reopen
  headlessly with reset. A rate change builds a fresh muted host from
  this snapshot. Render once to acknowledge, then explicitly resume.
  A failed rebuild leaves the old host intact.

**Automation.** The permanent unsigned addresses are 1 through 8, exactly the
`bindings.macros[].slot` values, independent of array order. Never derive
them from labels, positions or a node index. The normalized domain is
[0, 1]. Convert linearly to the registered parameter range. The mock takes
an offset from the next sample and a duration in samples. Zero duration
writes a step before that frame. A ramp of length D applies 1/D of the
change on its first frame and hits the target on frame D. Equal offsets
retain submission order. A new ramp starts at the last applied value.

The host holds at most 128 pending macro requests in a separate fixed array
and eight running ramps. It coalesces each slot to one C write per sample.
This gives no extra capacity in the C timeline. A full host array rejects
the new request. A refused C write during render returns its status,
silences the remaining buffer and panics. Carry automation only across the
same macro slot, instance ID, model code and parameter slot. A reset,
removal or reassignment drops the affected work.

Pass edit intent explicitly when staging a candidate.

- Use `Change::remap` for edits to a current `save()` snapshot. A value
  differing from the last applied value cancels that lane's ramp and
  queued writes, including a deliberate return from 440 Hz to the original
  220 Hz. Other unchanged lanes keep their schedules.
- Use `Change::structure` for a structural edit based on the committed
  document, such as a reorder during a ramp. An unchanged base parameter
  then retains the live value and remaining schedule. For mixed edits,
  start from the latest snapshot and use `Change::remap`.

A stale generation returns C status 3.
Host-only statuses 6, 7 and 8 mean orphan, unassigned and wrong playback
mode. No orphan writes to another instance.

## Replay observations

Recorded on Debian 13 x86-64, GCC 14.2, Node 24.22.3 and Zig 0.14.1.
[SHA256SUMS](../contracts/test/vectors-v3/SHA256SUMS) pins the six input
files. Native object debug records vary by checkout. The production
engine object after `objcopy --strip-debug` had SHA-256
`65e914cc9994ac1525abf09b3cdd63f13bec611ec524d25b12152601f84b69ae`.
Production Wasm was 24,852 bytes with SHA-256
`1c30bc7e2f345b81d38c739b22245322181c807a33c094f0b609df6006fb2315`,
no imports and fixed 1 MiB memory.

| Test | Observed |
| --- | --- |
| [G1 bytes and diagnostics](test/codec.mjs) | 32 physical cases replayed twice, five legacy branch cases, 80 refusals and 7,395 Unicode binding cases (17 symbols × 29 lengths × 15 binding shapes). Exact canonical, conflict records, plan bytes and diagnostic code/path agreement. Includes all study fixtures, both lessons, empty and simultaneous limits. |
| G2 occupancy | 42 OUT × 22 IN, 924 pairs, both starts, 48 self-routes, 1,848 occupied endpoint refusals. Separate traces cover crossed roles, feedback and connected zero breaking the B normal. |
| [G8 sample replay](test/host.mjs) | 505,405 frames. Maximum error zero for raw volts and monitor at tolerance 10⁻⁸. Wasmtime replay matched byte for byte. Dual-mono channels equal. 48 kHz gate from 120 to 250 ms, first signal 5764, final zero from 16803, LP tail nonzero. |
| [Lifecycle](test/host.cpp) | Two dissimilar simultaneous racks compared to independent controls through 100 pane lifetimes, corrupt restores, remap, panic, full queues, headless recall and 48→96 kHz rebuild. C++ allocation and deletion guarded during mock renders. |

The voice and eight-parameter replay use 8, 24, 36, 44.1, 48, 96 and
384 kHz with requests cycling through 0, 1, 16, 64, 128, 192, 257, 512,
2048 and 4099 frames. The [engine suite](../engine/README.md#r02-regression-with-zig-0141)
also compares the six taps against direct kernels. This evidence covers
serial software replay. Callback deadlines, platform threading, Apple SDK
builds, simulator, loaded AU, device, listening and distribution remain
unverified. I and U need separate authorized toolchains and platform tests.
