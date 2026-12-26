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

The [binding checks](test/bindings.test.mjs) compare the five relevant module records with [the reviewed design](https://github.com/Takazudo/tzdm-central/tree/e73ff767071c5dbdc38c37f517a716f67aa654d4). Each fingerprint covers the hub entry, panel rows sorted by ascending U and jack record, serialized together as a JSON array. The checks also hash each real SVG and verify the board commits, refs, coordinates and directions. Review a changed design against the new board pin. Update affected variants, revisions and tests together. Never restore a board or generated export from an older snapshot to pass this check.

Keep the study schema fixed. A future incompatible contract needs a new version and an explicit migration. Retain existing IDs and host slots, including reserved ones, when adding support.
