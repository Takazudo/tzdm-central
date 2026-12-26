# Software contracts

From the repository root, use Node 24 and pnpm 11.5.2.

```sh
pnpm install --frozen-lockfile
pnpm test:contracts
```

The tests use local design records, synthetic patch cases and Ajv 2020-12. The Central site validation job runs them through `scripts/verify.sh`. No SDK or running site is needed. This directory contains contracts for software sketches. Hardware remains on physical hold.

## What to read

| Record | Purpose |
| --- | --- |
| [Models](models.mjs) | Stable parameter and jack IDs, ranges, units, defaults, fixed modes and digital signal semantics. Each model has a separate DSP revision. |
| [Variants](variants.mjs) | Model revision, board names and commit, physical variant revision, panel revision, SVG path and SHA-256. Coordinates in mm from the top left name the centres of the parts in the front view. |
| [Host map](host-map.json) | Append-only zero-based indices per model and per category. Every null is permanently reserved. |
| [Lesson](lesson.mjs) | The ordered first patch for “Folding a triangle”. Lesson changes have their own revision. |
| [Study schema](fold-study.schema.json) | Frozen JSON Schema for `tzdm.patch` version 1, profile `fold-study.1`. |
| [Patch API](patch.mjs) | Semantic checks, migration, editable `tzdm.rack` version 1, import and save. |

The model keys, parameter keys, port keys and instance IDs persist across changes of label, layout or array order. Use `resolveId(model, name)` for explicit lookup aliases only. Save canonical keys. No external synth format is inferred. Host indices never appear in a patch. For FOLD the parameter slots start with fold, depth, bias and level, the inputs with in, fold-cv and bias-cv, and the outputs with out.

### Panel and signal rules

Only OSC, AR and FOLD in 3U have playable models. The enabled controls and jacks are the keys of `params` and `ports`. AR MODE and SHAPE are fixed switches. Other panel parts stay inactive. A centre click describes the physical control. It does not quantize software values. TUNE combines pitch into one continuous frequency. The logarithmic controls map fractional travel t to min × (max / min)ᵗ. The others interpolate linearly.

| Model | Active controls | Active ports | Fixed settings |
| --- | --- | --- | --- |
| OSC | TUNE RV1 | SIN, TRI, SAW, PUL at J5–J8 | 50% pulse duty |
| AR | RISE RV1, FALL RV2 | ENV J6 | LOOP SW1, linear SW2 |
| FOLD | FOLD RV1, CV DEPTH RV2, BIAS RV3, LEVEL RV4 | IN, FOLD CV, BIAS CV, OUT at J1–J4 | Depth applies only to FOLD CV |

A cable sends volts from an active output to an active input. Signal kinds describe typical use. Cross-modulation, fan-out and feedback are legal. Each input has at most one writer. An unplugged FOLD input contributes 0 V. A connected 0 V still counts as connected. The monitor taps an output without consuming a jack. Nominal OSC ±5 V, AR 0–8 V and the BIAS CV scale are digital conventions. At +1 depth, +5 V adds one unit to fold before limiting. BIAS CV independently adds one unit per +5 V provisionally. FOLD OUT carries AC audio with gain dependent on the patch. See [jack records](../../signals/jacks/) for the separate design ranges. No transfer curve or gain has been measured here.

The 1U multiples have one bank. The 3U multiples have two. Each buffered bank copies its input to three separate outputs. B takes A's input only until a plug breaks the normal at B. In a passive bank all four tips share one conductor, with no input, output driver or inter-bank normal. Both multiple families are metadata only.

### Import and edit

```js
import { lesson } from './lesson.mjs'
import { createInstance, openPatch, saveRack } from './patch.mjs'

const rack = openPatch(JSON.stringify(lesson.patch))
rack.sound.modules.push(createInstance('second', 'tzdm-fold'))
rack.sound.cables.push({ from: 'source.tri', to: 'second.in' })
rack.sound.monitor = 'second.out'
const saved = saveRack(rack)
```

Check the file size before reading it. Pass the original text to `openPatch(text)`. Parsing it first would discard earlier values of repeated keys. Imports allow at most 32 KiB of UTF-8 and 32 levels of nested objects and arrays. Keys must be unique within each object after decoding JSON escapes, even if both values are identical.

`readStudy` returns all seven settings, the wave ID and an envelope route of 0 (unplugged), 1 (FOLD CV) or 2 (BIAS CV). `migrateStudy` orders source, motion and tone deterministically, with audio first and modulation second. The optional envelope cable may be absent. `toStudy` throws on extra data or unsupported topology. Unknown revisions, fields and inactive ports fail closed. No missing value is silently filled during validation.

An editable rack has `format`, `version`, `sound` and optionally `view` and `bindings`. Use `createInstance` for explicit defaults and revision pins. The caller assigns each new instance a fresh, persistent ID of 1–48 lowercase ASCII letters, digits or hyphens, starting with a letter. Never recycle a live ID when moving or duplicating a module.

- `sound.modules` holds up to 32 instances. Each stores id, model, revision, dspRevision, variant, variantRevision, fixed and params. An empty rack is valid.
- `sound.cables` holds up to 64 pairs of from and to addresses such as `source.tri` and `tone.in`. The destination identifies the connection. `sound.monitor` is an output address or null for silence.
- `view` holds panX, panY, zoom (⅛–8) and positions. Each position names one existing instance by id with x and y. Pan and coordinates are bounded to ±16384 logical pixels at unit zoom.
- `bindings` holds up to 32 opaque records with id, kind (macro or device) and target (instance.parameter). IDs and targets are unique. Saving these records grants no device access.

`validateRack` checks a candidate without modifying it. `saveRack` validates before serialization. For transactional imports, initialize with `importState(null, text)` and adopt `importState(previous, text)` only on success. Its frozen active snapshot and last 32 undo entries stay intact on failure. Edit a structured clone. The caller owns engine acknowledgement and undo actions.

### When inputs change

The [binding checks](test/bindings.test.mjs) compare the five relevant module records with [the reviewed design](https://github.com/Takazudo/tzdm-central/tree/4868036690ae9fb675e6678b04e219fc9f9aa3bd). Each fingerprint covers the hub entry, panel rows sorted by ascending U and jack record, serialized together as a JSON array. The checks also hash each real SVG and verify the board commits, refs, coordinates and directions. Review a changed design against the new board pin. Update affected variants, revisions and tests together. Never restore a board or generated export from an older snapshot to pass this check.

Keep the study schema fixed. A future incompatible contract needs a new version and an explicit migration. Retain existing IDs and host slots, including reserved ones, when adding support.

## R02 contract for One envelope, two jobs

[Phase A](https://github.com/Takazudo/tzdm-central/issues/86) adds an opt-in reader and fixture. The live [patch API](patch.mjs), [playable list](variants.mjs), ABI 1 compiler, 20 HP default and browser storage key `tzdm.playground.v1` still serve R01. Leave them there until the engine, host and editor can handle the new tuples together. The new descriptors specify digital behavior for implementation and tests. All [physical holds](../../doc/src/content/docs/verification/holds.mdx) remain, including switch direction, pot centres and MIX4 control voltage.

### Read, edit and save

Use [rack-v2.mjs](rack-v2.mjs) for the combined reader. The v1 study, schema, migration and default constructors keep their original behavior. A rack retains the version it was opened with. Opening a file performs no storage write. Keep the original text for import, including repeated keys. Apply a synchronous edit to a clone or explicitly select [the new lesson](voice-lesson.mjs).

```js
import { createInstance, editRack, openPatch, saveRack } from './rack-v2.mjs'
import { voiceLesson } from './voice-lesson.mjs'

const original = openPatch(text)
const edited = editRack(original, rack => {
  rack.sound.modules.push(createInstance('new-source', 'tzdm-osc', 2))
})
const saved = saveRack(edited)
const voice = structuredClone(voiceLesson.patch)
```

The combined constructor requires an explicit model revision. A v1 rack moves to v2 only on an edit needing a new tuple or test cable. A normal v1 edit stays v1. Untouched instances retain their pins, so a looping AR and an ASR can coexist. Removing the last new feature leaves v2 intact. `toStudy` refuses v2. The v1 reader refuses v2 even for a rack containing only old instances.

Rack v2 uses the same strict record shapes, single-writer rule and bounds as v1. The only changes are accepted module tuples and four extra cable origins. Neither format stores note events, held keys, controller values, audio state or host addresses. `importState` prepares a frozen replacement and at most 32 undo snapshots. Keep the previous state on an exception. Adopt a running edit only after engine acknowledgement.

### Module and slot reference

[registry-v2.mjs](registry-v2.mjs) pairs each model with its exact 3U variant, slot arrays and engine code. Use `validateRack` on the whole candidate, then `descriptorFor(m.model, m.revision)`. The variant ID is the model ID followed by `-3u`. The revision columns give model, DSP and variant in that order. Panel revision 2 and all board pins are unchanged. A dash means no entries. A null permanently reserves that index.

| Code | Model | Revisions | Parameters from slot 0 | Inputs from slot 0 | Outputs from slot 0 |
| --- | --- | --- | --- | --- | --- |
| 1 | tzdm-osc | 1/1/1 | hz, null | null | sin, tri, saw, pul, null |
| 2 | tzdm-ar | 1/1/1 | rise, fall, null | null | env, null |
| 3 | tzdm-fold | 1/1/1 | fold, depth, bias, level, null | in, fold-cv, bias-cv, null | out, null |
| 4 | tzdm-osc | 2/2/2 | hz, null | null, pitch | sin, tri, saw, pul, null |
| 5 | tzdm-ar | 2/2/2 | rise, fall, null | null, sig | env, null |
| 6 | tzdm-b-mult | 1/1/2 | — | a-in, b-in | a-out-1, a-out-2, a-out-3, b-out-1, b-out-2, b-out-3 |
| 7 | tzdm-vcf | 1/1/1 | freq, res, depth | in, freq-cv | lp |
| 8 | tzdm-mix4 | 1/1/1 | level1, depth, master | in1, cv1 | out |

For ABI 2, keep slot numbers when skipping holes. Check membership per code and slot. A count of active inputs would wrongly allow OSC input 0 and reject pitch at 1. Reject writes to reserved and absent slots. Leave unused plan fields zero and skip trailing reservations beyond the plan arrays. Keep codes 1–3 and stride 4 for ABI 1. ABI 2 module output addresses are `1 + 8 * nodeIndex + outputSlot` within 1–256. Zero means disconnected. Validate the node and slot even for addresses inside this range.

The four test sources are legal only as v2 cable origins. Each cable consumes one of 64 and competes with module outputs for the same destination. They cannot be monitored directly or bound as parameters. The leading `@` is outside the module ID alphabet. A module named `test` remains legal. No MIDI permission or port is involved.

| Address | Wire ID | Volts from testVoltages(note, gate, velocity, cc1) |
| --- | --- | --- |
| 257 | `@test.pitch` | (note − 60) / 12, so 60 gives 0 V and 72 gives +1 V |
| 258 | `@test.gate` | false gives 0 V, true gives +5 V |
| 259 | `@test.velocity` | 5 × velocity / 127 |
| 260 | `@test.cc1` | 5 × cc1 / 127 |

The three numeric arguments must be integers in 0–127. This pure conversion describes a snapshot. The engine owns note lifetime, event ordering, cancellation and panic.

### Voice and evidence

The lesson `one-envelope-two-jobs` revision 1 orders source, motion, split, tone, filter and mix in 40 HP (200.9 × 128.5 mm). The test pitch goes to OSC J1 at 1 V/oct relative to TUNE. The gate goes to AR SIG J1 with high at ≥2 V and low at ≤1.2 V. Revision 2 fixes SW1 to ASR and SW2 to linear. ENV J6 rises to 8 V, holds and releases. The lesson uses 220 Hz and digital rise and fall times of 40 and 100 ms. The original TUNE and timing ranges and defaults remain available.

B-MULT J1 receives ENV. J2 and J3 feed VCF FREQ CV J2 and MIX4 CV 1 J6. Each bank makes three unity copies within ±10 V. An empty J1 gives 0 V. An empty J5 takes J1. A connected 0 V at J5 breaks that normal. TRI J6 goes to FOLD J1 with fold at 0.45 and both CV jacks empty. FOLD J4 drives VCF J1. LP J5 goes to MIX4 IN 1 J1. Monitor MIX4 OUT J5.

VCF GAIN controls the dry OUT path. Closing it would leave LP sounding. Only FREQ RV1, RES RV2 and CV DEPTH RV4 control LP here. FREQ and RES use 0–1 travel with defaults 0.35 and 0.3. Depth is signed −1 to +1, initially +0.3 (travel 0.65). No full-scale voltage for FREQ CV is inferred. MIX4 uses LEVEL 1 RV1 and MASTER RV5 at 0 and 1 on 0–1 travel. Its signed DEPTH RV6 starts at +0.625. Other visible parts outside the registered bindings are inactive.

For the provisional MIX4 law, channel gain is `clamp(level1 + depth × cv1 / 5, 0, 1)` before master. With signed depth `2w − 1`, travel 0.8125 maps 8 V to a nominal 5 V. Full depth reaches nominal full gain at 5 V and flattens the remaining rise. The [stored simulations](../../signals/results.json) use a [97% threshold](../../signals/patches.py). They found 7.883 V for MIX4 in `voice` and 4.815 V at full depth in `env-full-depth`. These are circuit simulation values. Digital cutoff, gain curves and timing need separate characterization, and physical pot law remains unmeasured.

The [binding checks](test/bindings.test.mjs) add MIX4 and VCF projections from [the R01 main baseline](https://github.com/Takazudo/tzdm-central/tree/9036c32d7a0942b117c37d07c77e94894e9da71c). They retain all five earlier fingerprints and check the active centres against the SVG cutouts. [Contract tests](test/rack-v2.test.mjs) cover persistence and slots. Kernel parity belongs to [B](https://github.com/Takazudo/tzdm-central/issues/87), binary plans and events to [C](https://github.com/Takazudo/tzdm-central/issues/88), Web Audio to [D](https://github.com/Takazudo/tzdm-central/issues/89) and the editor to [E](https://github.com/Takazudo/tzdm-central/issues/90).
