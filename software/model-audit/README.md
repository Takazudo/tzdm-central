# Physical model evidence

[Scope and delivery](https://github.com/Takazudo/tzdm-central/issues/104) · [Audit](https://github.com/Takazudo/tzdm-central/issues/343) · [Roster](../../doc/src/content/docs/project/index.mdx)

Run from the repository root with Node 24 and the frozen install.

```sh
node software/model-audit/audit.mjs > /tmp/tzdm-models.json
node --test software/contracts/test/model-audit.test.mjs
```

The report joins [pinned design records](designs.json) to the [reviewed manifest](../panels/README.md)
and the [Playground descriptions](../../apps/playground/src/models.mjs).
Each row carries the owner, reference test, source guide and drawing, SHA-256,
Central board revision, panel size, latest supported Web tuple and part list.
Read positions and travel in front-view millimetres from the top left.
`jack` describes design levels and roles. `binding.spec` describes active
software ranges, units, defaults and normals. Preserve the difference between
a missing jack and a 0 V plug. A point or list entry is explanatory and
cannot enable audio. Its coordinates can differ from the actual part.
The program only reads local data. The reference tests run in `pnpm test:contracts`.

## What the application can play at 51d7ce6d

| Owner | Model and HP (3U / 1U) | Active tuple code | Current behavior and remaining work |
|---|---|---|---|
| M2 | AR 6 / – | 14 | SIG, two time CVs and ENV. ASR and linear fixed. Add stage, mode, shape, trigger, lever lamps, EOC, STG and BIP |
| M2 | OSC 8 / – | 13 | Four outputs, pitch, FM, PWM and two sync positions. Add octave, range, fine and soft sync |
| M2 | FOLD 6 / – | 3 | All eight controls and sockets together. Compare drive and bias with the design and add level indication |
| M2 | B-MULT 2 / 6 | 6 (3U) | B normal follows A. Single-bank version needs a separate face and connected-bank refusal |
| M2 | VCF 8 / – | 15 | Four inputs, LP and dry OUT. Add BP, HP and lever lamps |
| M2 | MIX4 10 / – | 16 | Nine inputs and master output. Verify five gains, lever lamps and pre-master clip indication |
| M3 | NOISE 3 / 8 | – | Four simultaneous seeded color outputs |
| M3 | SH 3 / – | – | Trigger and button, sample window, slew and positive lamp |
| M3 | AO 4 / 14 | – | Bipolar scale, independent offsets and four indicators |
| M4 | MINMAX 2 / – | – | Two pairs with reciprocal normals |
| M4 | AB 3 / 6 | – | Two or one independent two-way switches |
| M4 | MIX5 6 / – | – | Signed levels, master and clip indication |
| M4 | SEL-V 8 / – | – | Three presets and individual outputs, selected MAIN with offset |
| M5 | P-MULT 2 / 5 | – | Two or one four-contact conductors |
| M5 | SCOPES 12 / – | – | Four copper pairs, four screens, eight settings |

Read the [original six](original.md), [modulation and utilities](utilities.md)
and [contacts and displays](contacts.md) for the expected transfers, limits,
discrepancies and nominal stimuli. These examples establish software targets.
Every physical hold remains. An absent code means no playable tuple for that
face. An enabled control can coexist with a missing lever lamp.

The 197 part records comprise 67 active bindings (25 inputs, 15 outputs and
27 controls), two fixed switches, 91 unsupported parts, 20 passive contacts,
two unbound buttons, 14 indicator or screen records and one mounting post.
Slider lights share a control ref. Keep virtual Studio layouts, System tools,
the four test sources and the monitor outside the physical count. The earlier
Studio / guide lists omit 22 active bindings, including VCF J8. For example,
J8 carries unfiltered input through its own VCA despite the older guide.

## How to check a change

1. Compare each repository head and pinned guide with the roster. Read the
   linked circuit and panel records at the pin. Compare the actual drawing
   with `doc/public/panels/<id>.svg` using both the Git blob and SHA-256.
   All 20 matched the pinned drawings for this audit. OSC uses the control
   board directory and SH omits the height suffix. Keep earlier Central
   board receipts intact. Review changed drawings before accepting new hashes.
2. Trace the [v3 registry](../contracts/registry-v3.mjs) through the
   [panel join](../panels/manifest.mjs), [compiler](../engine/compile-receivers.mjs),
   [worklet](../web/worklet.mjs) and [editor](../editor/README.md).
   The [build](../../apps/playground/build.mjs) ships the six physical faces
   used by the two lessons. A registry addition alone cannot ship a new face.
   Old documents still need their original tuple, slot holes and export bytes.
3. The worklet negotiates ABI 3, 5,408 bytes with receiver feature 2.
   The engine evaluates CV at sample rate. Eight selectable probes publish
   extrema and last value at up to 24 windows/s with one outstanding packet.
   The editor expires old readings after 250 ms. Neither probe summaries
   nor the single monitor trace can supply four independent scope displays.
   Check [capacity](../engine/wide.md) before any new capability.
4. Compare the native and Wasm processors with these fixtures at the
   supported rates, including split blocks and one frame per cable. Then
   check both views, save/reopen and undo in a composed build. A green
   reference test does not certify a production kernel or renderer.
