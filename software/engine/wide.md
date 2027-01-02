# Wide plan budget · ABI 3

The default engine still takes 3,088-byte ABI 1 and 2 plans. The public
[physical compiler](compile-v3.mjs) still emits ABI 2. Document version 3
is independent of this study. The Playground plays version 3 racks on ABI 3
through [compile-receivers.mjs](compile-receivers.mjs), with the [receiver
revisions](../contracts/receivers.md). Lessons and other hosts stay on ABI 2.

## Physical inventory

[The engine tests](wide-test.mjs) check these counts against the [reviewed
panel manifest](../panels/README.md) and its jack directions. Counts cover
the entire face, including fixed and unsupported controls. Buttons need
momentary events, separate from stored parameters. Through jacks count as
contacts, including the pairs labelled IN and OUT on SCOPES. Lamps do not
consume voltage sockets.

| Face | Controls | Buttons | IN | OUT | Contacts | Screens |
| --- | --- | --- | --- | --- | --- | --- |
| ab-1u | 1 | 0 | 2 | 1 | 0 | 0 |
| ab-3u | 2 | 0 | 4 | 2 | 0 | 0 |
| ao-1u | 2 | 0 | 2 | 1 | 0 | 0 |
| ao-3u | 2 | 0 | 2 | 1 | 0 | 0 |
| ar-3u | 5 | 1 | 3 | 4 | 0 | 0 |
| b-mult-1u | 0 | 0 | 1 | 3 | 0 | 0 |
| b-mult-3u | 0 | 0 | 2 | 6 | 0 | 0 |
| fold-3u | 4 | 0 | 3 | 1 | 0 | 0 |
| minmax-3u | 0 | 0 | 4 | 4 | 0 | 0 |
| mix4-3u | 10 | 0 | 9 | 1 | 0 | 0 |
| mix5-3u | 6 | 0 | 5 | 1 | 0 | 0 |
| noise-1u | 0 | 0 | 0 | 4 | 0 | 0 |
| noise-3u | 0 | 0 | 0 | 4 | 0 | 0 |
| osc-3u | 8 | 0 | 4 | 4 | 0 | 0 |
| p-mult-1u | 0 | 0 | 0 | 0 | 4 | 0 |
| p-mult-3u | 0 | 0 | 0 | 0 | 8 | 0 |
| scopes-3u | 8 | 0 | 0 | 0 | 8 | 4 |
| sel-v-3u | 8 | 0 | 4 | 4 | 0 | 0 |
| sh-3u | 1 | 1 | 2 | 1 | 0 | 0 |
| vcf-3u | 6 | 0 | 4 | 4 | 0 | 0 |

MIX4 sets the maxima of ten persistent controls and nine active inputs.
B-MULT needs six outputs. Retaining the [permanent holes](../contracts/registry-v2.mjs)
increases OSC to nine parameter positions and five input positions, AR to
six and four. Use twelve parameter and twelve input slots, eight outputs
and eight interchangeable contacts per node. A hole is never a socket.
These bounds reserve room for reviewed additions without assigning any
new host slots.

P-MULT needs one or two independent sets of four. SCOPES needs four
independent two-contact conductors and four voltage observations. At 32
such nodes that is 128 group voltages, addressed by either contact of
each pair. All have state. Eight probes can be selected per render.
There are no display buffers, screen behavior or electrical loading model.
A future display needs its own bounded capture budget.

## Target negotiation and byte layout

Use the private [build helper](wide-build.mjs) with the same Zig as the
[normal build](README.md#build-and-verify). It builds a separate native
object or Wasm module with shared lifecycle, event, probe and render
functions. A native object needs `buildWide('native', path, false, ['-c'])`.
Link exactly one engine implementation per binary. The [Web build](../web/build.mjs)
writes the receivers build as `wide.wasm`, beside the default `engine.wasm`.

1. Require the [wide functions](wide.h) in the target. Query
   `tzdm_wide_bytes(3, requiredFeatures)` before writing anything.
   Zero, missing symbols, unsupported version, unknown flags or disagreement
   with the exact byte count must stop the load. Never truncate, retry as ABI
   2 or reuse a handle from a different binary. The guided lessons, R01-only builds
   and existing native and plugin hosts do not negotiate this image.
2. Feature mask 0 supports only the eight existing model codes. Bit 0 is
   reserved for synthetic conformance builds with `TZDM_WIDE_FIXTURES`.
   These test sparse slot 11, output 7, one and two banks of four contacts,
   and four pairs. Suppressing the feature bit cannot activate those codes.
   Bit 1 (`TZDM_FEATURE_RECEIVERS`) adds the [receiver
   revisions](../contracts/receivers.md), codes 13–16 for OSC 3, AR 3,
   VCF 2 and MIX4 2. Only a build with `receivers` from the build helper has
   it. An image must declare the bit of every model in it. SYNC on OSC takes
   exactly 0 (off) or 1 (hard). Probes on SIG and SYNC report the threshold.
3. [Compile](compile-wide.mjs) on the control thread. Use
   `tzdm_wide_buffer(e)` for Wasm scratch and validate a complete image.
   Pass the actual accessible byte count. A native caller must supply a
   readable span, which may be unaligned. The validator also checks the
   linear memory boundary in Wasm. Use little-endian IEEE binary64 targets.
4. Call `tzdm_stage_wide_remap` for an edit or `tzdm_stage_wide_reset`
   for replacement. Each independently validates and copies the candidate.
   Follow the [one-owner acknowledgement and event rules](README.md#host-interface).
   Take the next generation only after a successful nonempty render.
   Select probes again by ID after that acknowledgement.

| Bytes | Content |
| --- | --- |
| 0–31 | Eight uint32 fields in order. ABI 3, 5408, positive generation, node count, monitor OUT or 0, cable count, feature mask, zero. |
| 32–4895 | 32 records of 152 bytes. Canonical padded 48-byte ID, uint32 model, reserved uint32 zero, twelve binary64 parameters. Validate actual model ranges. All unused positions are zero bytes. |
| 4896–5407 | 64 pairs of uint32 socket addresses. Either end may come first. Unused records are zero bytes. |

For zero-based node n and slot p, OUT is 1 + 8n + p, test outputs remain
257–260, IN is 261 + 12n + p, contact is 645 + 8n + p. Check slot
membership for every address including probes and monitor. One active
OUT or test can drive one IN or one contact. Each IN and each contact
also takes one plug. The monitor taps an active module OUT for free.

## Buses, history and observation

[Lowering](wide-plan.hpp) checks all plugs, joins passive groups into a
forest and then orients its edges from each unique driver. A second driver
or a cycle of passive conductors rejects the whole edit. Multiple loads
require distinct physical contacts. Floating groups publish 0 V. An IN
connected to one is still plugged, including B-MULT B. One physical cable
costs one frame, including each link between banks. Reading any contact
of a bank gives that bank's current voltage. A direct adapter → IN takes
one frame, adapter → bank → IN takes two.

[Stage-time analysis](wide-bank.hpp) maps up to four histories per node
into two 64-bit words. It tracks incoming contact and source identities,
active input occupancy and the effective driver of each buffered normal.
Transitive closure finds feedback, test-driven paths and their required
upstream contributors. Compatible remaps preserve history across reordering
and port orientation changes. Rewiring a required input drops held and
scheduled notes. Rewired loops and changed passive paths start cold.
The precomputed panic mask clears every adapter-driven group independently.
An explicit reset starts every processor and delay afresh.

[Probe records](probes.hpp) keep the 40-byte format, frame interval,
min/max/last, connected, normal and ASR threshold semantics. Bit 32
indicates a floating passive group, independently of a plug on the
selected contact. Selection validates up to eight unique addresses and
does not change audio. Host window aggregation, credit and stale packet
handling remain in the existing worklet.

## Bounds and measurements

- The target is four handles each under 112 KiB, 128 KiB stack and fixed
  1 MiB Wasm memory. Measured slot stride is 100,416 bytes including the
  occupancy marker and padding, or 401,664 bytes for four. Each contains
  one 5,408-byte image, two full banks including routes, 32 kernel states
  and 384 gathered inputs per bank, the event queue, adapter, probe set,
  and 24,576 bytes of raw and monitor output. All bounds are independent
  of rate. Default slot stride remains 71,376 bytes. No Wasm imports or
  memory growth. GCC 14.2 with `-fstack-usage` on x86-64 reported 14,336
  bytes for submission and 6,272 for the nested decoder. These are local
  C++ frame sizes, excluding caller and kernel stack.
- Off the render path, at most 64 × 128 component relabel checks, 64 × 64
  orientation checks and 128 × 128 two-word closure steps. ID remap takes
  at most 32 × 32 comparisons. At swap, copy or initialize at most 32
  states. Each frame gathers at most 64 routes and processes at most 32
  nodes, 128 conductors and eight probes. A call takes 0–2048 frames and
  consumes or carries at most 128 ordinary events and 16 reserved releases.
  No graph search, allocation, locks or I/O during render.
- Run `pnpm test:engine` for the native/Wasm and legacy comparisons,
  malformed and maximum images, both cable orientations, held edits,
  feedback, 128 groups, dropped notes, reset and panic. Rates are 8, 24,
  36, 44.1, 48, 96 and 384 kHz. Blocks include 1, 16, 64, 128, 192, 257,
  512 and 2048, then a split 4099-frame request.
- Run `node software/engine/measure-wide.mjs` for local Wasm timing.
  The 128-frame period at 48 kHz is 2,667 µs. Measured on a shared Linux
  AMD EPYC 9V74 runner with Node 24.22.3 and Zig 0.14.1. Time 1,000
  remaps and their first renders, then 1,000 warmups and 10,000 renders
  with eight taps and 144 queued events each. Queue insertion and host
  messaging are outside these intervals.

| 32 nodes | Edges | Stage p95 µs | First render p95 µs | Render p50 / p95 µs | Renders over period |
| --- | --- | --- | --- | --- | --- |
| 26 VCF + 6 B-MULT | 64 | 68 | 1,521 | 361 / 1,308 | 105 / 10,000 |
| 32 VCF | 36 | 40 | 1,027 | 383 / 1,740 | 203 / 10,000 |
| Reverse-ordered chain, 63 passive groups and a synthetic receiver | 64 | 97 | 101 | 41 / 64 | 5 / 10,000 |

The largest observed render was 343.8 ms on the 32-filter case. The
first-render series also exceeded the period 12, 4 and 0 times respectively.
These wall times include scheduling stalls. They establish no hard deadline
or device performance. Keep the path private pending per-target validation.
