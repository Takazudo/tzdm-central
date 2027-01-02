# Receiver capacity in the Web Rack

[Issue #344](https://github.com/Takazudo/tzdm-central/issues/344) · [Face audit](README.md) · [Engine limits](../engine/wide.md)

At main `a601727d`, the [site build](../web/build.mjs) uses the receiver
build of ABI 3 for v3 racks. The 20 faces fit the address ranges. That
leaves separate work for momentary events, indicator telemetry, display
capture and the actual kernels. No new tuple or runtime feature is enabled.

## Reproduce the checks

Use Node 24 and set `ZIG` as in the [engine instructions](../engine/README.md).
Run the timing command separately on an idle host after building Playground.

```sh
node --test software/contracts/test/model-capacity.test.mjs software/contracts/test/model-capture.test.mjs
pnpm build:playground
node software/model-audit/capacity.mjs apps/playground/dist/playground-audio/wide.wasm
```

Both files run with `pnpm test:contracts`. Without Zig, the six
portable checks run and the linked replay reports NOT RUN. For a new
receipt record the head, compiler provenance, native and Wasm hashes,
CPU, Node version and all misses on [#344](https://github.com/Takazudo/tzdm-central/issues/344).
Use the verified workflow archive for acceptance. A local diagnostic
alone cannot qualify the browser or establish a deadline.

## Admission and replay

- Keep the 3,088-byte ABI 1 and 2 compilers for old documents. The
  [v3 compiler](../engine/compile-receivers.mjs) emits exactly 5,408 bytes
  (32 header + 32 × 152 nodes + 64 × 8 cables). Mask 0 admits codes 1–8.
  Codes 13–16 require mask 2. The site binary refuses fixture bit 1,
  mask 3 and [#294](https://github.com/Takazudo/tzdm-central/issues/294)'s
  separate trial mask `0x10000` and 10,528-byte image. A new code needs
  explicit negotiation, slot masks and validation before use.
- [Count physical positions](capacity.mjs) including fixed controls and
  permanent holes before assigning new slots. Maxima are 9/12 IN and
  10/12 parameters on MIX4, 6/8 OUT on B-MULT and 8/8 contacts on
  P-MULT and SCOPES. AR needs 4/5/6 positions for IN/OUT/parameters,
  OSC needs 5/5/9. Never fill an old hole. AR and SH buttons need
  separate press, release and cancellation handling. The 16 reserved
  key-ups belong to the note adapter.
- All three 32-node, 64-cable v3 documents round-trip. The mixed rack
  repeats OSC3, AR3, VCF2 and MIX4 revision 2. The other loads use only
  OSC3 or only VCF2. All parameters are at maximum. Enumerate active
  outputs and inputs by node then slot. Connect output i to input
  (37 × i) modulo input count and monitor the first output. The all-VCF
  graph starts at zero without excitation. Its timing measures that load.
- [Replay](../contracts/test/model-capacity.test.mjs) the mixed rack at
  8, 24, 36, 44.1, 48, 96 and 384 kHz. After one activation frame,
  compare 2,048 + 2,048 + 3 samples with a changing partition of the
  same 4,099 frames after reset. Schedule 128 TUNE events and 16 releases.
  Only the second pass attempts queue and probe overflow and malformed
  remaps. Compare the delayed pitch input with the preceding SIN sample
  at block ends. Check exact native/Wasm raw, monitor and probe bytes,
  exact agreement across partitions and a different control-free trace.
- Also run `pnpm test:engine` for the earlier ABIs, all directed pairs,
  normalled and floating contacts, driver conflicts, cycles, panic and
  cancellation. [Passive shapes](../engine/wide-plan.hpp) still require
  the separate fixture build. No contact model is playable on the site.

## Memory and timing limits

The receiver build uses four 102,464-byte Wasm slots, measured by
[the linked driver](../engine/wide-test.mjs). The 100,416-byte figure
in the earlier budget applies to the build without receiver storage.
The difference is 32 extra bytes × 32 states × two banks per handle.
The [Zig union](../engine/receivers.zig) must fit 96 bytes aligned to 8.
Each bank has 384 input cells, 256 previous output values and space for
128 independent group histories. A handle also includes the image,
timeline, probes and 24,576 bytes of raw and protected output. The fifth
handle and memory growth are refused. A 128 KiB stack plus four slots
leaves **at most 507,648 bytes** of the fixed 1 MiB before other data.
The stack reservation gives no measured high-water mark for new kernels.

Each frame visits at most 64 routes, 32 nodes, 128 conductor groups and
eight taps. The diagnostic times 1,000 remaps and their first renders,
then 1,000 warmups and 10,000 steady 128-frame renders at 48 kHz with
eight probes, 128 CC events and 16 releases per steady block. It reports
p50, p95, maximum and counts over 2.667 ms, including scheduling stalls.
Queue insertion, browser messaging and paint are outside these intervals.
The [baseline](https://github.com/Takazudo/tzdm-central/issues/344)
had period misses on every load. No worst-case execution guarantee follows.

## Display limit

The [worklet](../web/worklet.mjs) has eight 40-byte probe results per
render. Two reusable windows aggregate extrema and last values at up to
24 Hz with one outstanding packet. The separate monitor carries one
trace pair in two buffers of 12 × ceil(rate / 24) bytes each. Neither
preserves ordered samples for every independent screen.

A 32-face SCOPES rack has 128 displays, including floating channels.
[The reference format](contacts.md) uses 320 float32 min/max pairs per
display. One full packet costs 327,680 bytes before headers, up to
7,864,320 bytes/s at 24 Hz. Two such buffers already exceed the remaining
Wasm space. At 384 kHz, full-rate observation visits 49,152,000 row
samples/s. A naive ten-second float32 history would cost 1,966,080,000
bytes, or 245,760,000 at 48 kHz. These are sizing calculations only.

### Bounded alternative outside Wasm

Each driven passive group needs its own incoming cable. The
[solver](../engine/wide-plan.hpp) orients a cable into a group only once,
including when that group belongs to a chain. Hence at most 64 groups
can be driven in a 64-cable rack. For 32 SCOPES faces, the external
`@test.gate` can feed one pair followed by 63 more in series without
an extra node. Preserve all 128 screen IDs, both
contact occupancy bits and the independent floating flag. Draw a floating
row at zero. A plugged zero from a real driver still gets a capture slot.
Each slot receives its own group voltage after the cable delay.

The [offline fixture](capture.mjs) keeps these float32 rings per driven row.
All tiers update together, independent of the selected TIME setting.

| Width in ms | History | Bytes per row |
| --- | --- | ---: |
| 1, 2, 5 | 32,768 raw samples | 131,072 |
| 10, 20, 50 | 4,096 min/max pairs at 32,000 bins/s | 32,768 |
| 100, 200, 500 | 2,048 pairs at 3,200 bins/s | 16,384 |
| 1,000, 2,000, 5,000, 10,000 | 4,096 pairs at 320 bins/s | 32,768 |

The rings total 13 MiB for 64 rows. Two pictures add 320 KiB total.
At up to 24 pictures/s, payload is at most 3,932,160 bytes/s before
headers, settings, metadata and any transport copies. This excludes
object overhead and drawing costs. The upper input rate at 384 kHz is
24,576,000 row samples/s, each updating raw storage and three tiers.

Use absolute frame indices for bin boundaries. Display completed bins
only, so the right edge can lag by less than one bin. Below 32 kHz,
10–50 ms reads raw samples too. Raw windows round up to whole frames
and hold a sample across sub-frame columns. Stagger up to 64 rows over
one ceil(rate / 24) period with a common end frame and settings. Even
the shortest raw retention at 384 kHz covers the 5 ms view plus that
period. Withhold the next packet until the outstanding generation and
serial are acknowledged. A reset starts cold and keeps that credit held.

[Tests](../contracts/test/model-capture.test.mjs) include a synthetic
64-link delay sequence, all widths at seven rates, 13 seconds at 8 and
44.1 kHz, adjacent impulses across fractional bins, mixed TIME settings
and a 501 ms stall. They supply synthetic group voltages directly,
without compiling a SCOPES graph or measuring runtime timing. See the
[separate trigger oracle](contacts.test.mjs) for edge, hold and roll rules.
Keep [M5](https://github.com/Takazudo/tzdm-central/issues/348) open for
actual sample transport, trigger alignment, generation changes on edits,
frame rate, CPU and unchanged thru during stalls. The host must recover
a lost acknowledgement or explicitly deactivate the display stream.
This fixture adds no live host capability or deployment evidence.
