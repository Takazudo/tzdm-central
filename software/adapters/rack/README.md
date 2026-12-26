# FOLD for Rack 2 · Linux x64 build study

One monophonic module calls [the shared FOLD processor](../../dsp/README.md) once per sample. Rack handles cable timing. The adapter adds no graph, sample delay, gain stage or extra parameter smoothing. This is a private build and static geometry check. Host interaction, listening and saved patches each need a separate observation.

## Reproduce from the repository root

Use Node 24, pnpm 11.5.2, Python 3.10+, Linux x86-64, GNU g++ with C++17, binutils, `file` and the Linux runtime libraries for libRack. The test machine ran Debian 13, g++ 14.2.0 (Debian 14.2.0-19), Python 3.12.14 and Node 24.22.3. See [VCV's build instructions](https://vcvrack.com/manual/Building) for Linux prerequisites.

Obtain the [2.6.6 Linux x64 SDK](https://vcvrack.com/downloads/Rack-SDK-2.6.6-lin-x64.zip) from the [VCV archive](https://vcvrack.com/downloads/). Keep all output outside Git. The measured download was 9,325,383 bytes with SHA-256 `420da2452def7b195f98e3a0650c35f1e0f058a98a71840b4347d3d203618532`. This locally measured pin detects changes on repeat downloads. It is not a vendor signature.

```sh
pnpm install --frozen-lockfile
pnpm exec playwright install chromium
scratch=$(mktemp -d)
curl -fsS https://vcvrack.com/downloads/Rack-SDK-2.6.6-lin-x64.zip -o "$scratch/sdk.zip"
node software/adapters/rack/build.mjs "$scratch/sdk.zip" "$scratch/run"
node software/adapters/rack/render.mjs "$scratch/run"
```

[build.mjs](build.mjs) requires an unused output directory. It checks size and SHA before extracting the verified archive, compiles [plugin.cpp](plugin.cpp) and links `tzdm/plugin.so` against `libRack.so`. It uses the SDK's Linux PIC, CPU, runtime library and search path conventions with C++17 and strict floating point (`-fno-fast-math -ffp-contract=off`). The stock compile flags enable unsafe math. The build prints compiler, hashes and ELF metadata. The SDK, probe and widget measurements stay beside the plugin directory. No install, package or upload step runs.

[probe.cpp](probe.cpp) is a headless test executable with a 2.6.6-specific SDK context. It opens the linked plugin with immediate symbol resolution, invokes `init`, parses the manifest through Rack, checks registration and creates both an empty browser preview and a module widget. It compares 369,664 frames with a direct kernel at float output precision, including interleaved instances, destruction, resets, changes from 24 to 192 kHz, all plug combinations with stale voltages, a second input channel, independent modulation and control extremes.

[render.mjs](render.mjs) reads the built assets and the probe's `widgets.tsv`. It checks the actual SDK boxes, labels, ranges, slider handle positions, rotary transforms, ink bounds and contrast. Inspect `panel-{0.75,1,1.5,2,4}x.png` side by side. Each sheet shows the source, generated panel, default and extreme values, then the same poses with synthetic cables. These are Chromium projections at 75 Rack pixels per inch. They cannot establish host rendering, hit testing or sound. The repository gate runs only [art.mjs](art.mjs) to verify the manifest, host slots and panel inputs offline without an SDK.

## Capability and host checks

The offline check selects code 3 from the [reviewed panel manifest](../../panels/README.md). It requires the Rack flag for `tzdm-fold` model 1, DSP 1, variant `tzdm-fold-3u` revision 1. Panel revision 2 is a separate pin. The check joins all eight editable parts by ref and rejects changes to the target, tuple, state, slot, jack centre, motion axis, ID, direction, artwork hash or normal. Other faces, Diagram, calibrated behavior and Playground patch import are unsupported. A Rack output with multiple cables cannot map directly to v3's single-use OUT. Rack owns the cables and bypass state.

In a separate 2,048-frame comparison, the probe supplies connected zero volts and checks exact continuation across an SDK bypass. FOLD declares no dry route. The engine silences OUT on bypass and the kernel holds its history until processing resumes. The SDK parameter JSON round-trip restores four distinct values in a fresh instance without cables. No custom data stores smoothing or DC history. This leaves full patch persistence and host reload open.

The projected G3 check measures slider caps, dial centres, jacks and synthetic plug tips against the manifest within 1 CSS pixel per axis. It repeats after translation, viewport resize, scrolling to the edge and switching browser colour preference. The minimum test scale is 75% and fit uses 570 px of panel height at 150%. Rack's fixed face has no light variant. Live dragging, edge scrolling and themes in a running host still need observation.

Rack keeps its original ±135° dial endpoints (5° short of each manifest endpoint), 8 mm depth dial (7 mm hit width in the manifest) and 8 × 38 mm slider track (7.6 × 34.8 mm swept cap area). These checked differences retain the existing artwork and 30 mm travel. The dial controls are continuous without mechanical detents.

## Stable identities and layout

The [manifest](https://vcvrack.com/manual/Manifest) uses brand and plugin slug `tzdm`, model slug `tzdm-fold` and display name FOLD. Keep these identifiers and the [host slots](../../contracts/host-map.json) stable. Trailing nulls remain vacant. Parameters are continuous.

| Rack category | Index and meaning |
| --- | --- |
| Parameters | 0 FOLD 0–1, 1 CV DEPTH ±1, 2 BIAS ±1, 3 LEVEL 0–1 |
| Inputs | 0 IN, 1 FOLD CV, 2 BIAS CV |
| Outputs | 0 OUT |

Each connection carries channel zero in [volts](https://vcvrack.com/manual/VoltageStandards). The plug flag travels with the voltage. At full positive depth +5 V adds one unit of fold. Negative depth reverses this. BIAS CV adds one unit per +5 V independently, provisionally. Rack sends sample-rate events on insertion and changes. Reset restores parameter defaults and clears the kernel history. No hardware equivalence is claimed.

The [current 3U export](../../../doc/public/panels/tzdm-fold-3u.svg) is panel revision 2 for board `b596fdf611a311e560cc1772e1f7b0b1bd314581`. The [variant](../../contracts/variants.mjs) pins its SHA-256. Following the [panel guide](https://vcvrack.com/manual/Panel), the 30.00 × 128.5 mm drawing and all centres move right 0.24 mm onto 6 HP (30.48 × 128.5 mm). The SVG is 90 × 379.429 Rack pixels in a 90 × 380 grid. No vertical stretch is applied. The one fixed dark face keeps the owner's mark, print and cutouts. Only the eight control and jack legends gain height for legibility. Use zoom for small type. The sliders travel 30 mm and the dials sweep ±135°. The artwork for the controls is separate. A red nut identifies OUT.

## Rights and publication hold

The [VCV licensing guide](https://vcvrack.com/manual/PluginLicensing) and the SDK's `LICENSE.html` describe GPLv3 or later and an exception for API use and linking for plugins distributed at no charge. Review `LICENSE-dist.html` for third-party terms. This code uses the SDK API and original widget drawings. It bundles no SDK, Rack component graphics, Core module design or VCV mark.

The project supplied the processor, brand and panel for this study. The panel has outlined Jost lettering ([OFL 1.1](../../../panels/assets/OFL.txt)) and an owner-specific logo. No general release grant for the project code, logo or panel was identified. `NOASSERTION` is a local manifest placeholder, accepted by the SDK parser. It grants no rights. Before any distribution the owner must decide the license, clear artwork and brand use, review third-party and any commercial terms and supply approved manifest metadata. No Rack Library submission or binary release is authorized here.

## Separate host checks

1. **Load and interaction.** In an isolated, authorized Rack Free 2.6.6 profile, place only the locally built `tzdm` directory under `plugins-lin-x64/`. Start Rack, inspect the log and find one tzdm FOLD. Check the module browser and placed module at normal and enlarged zoom, with both panel preferences. Reach each jack and control, check labels, tooltips, endpoints, default reset and a second instance.
2. **Audition.** Start with monitoring down. Patch an external 110 Hz ±5 V triangle to IN and a repeating linear 0–8 V envelope (0.18 s rise, 0.76 s fall) to FOLD CV. Send OUT to a scope and an attenuated monitor. Set FOLD 0.28, CV DEPTH 0.38, BIAS 0 and LEVEL 0.68. Raise monitoring cautiously. Compare positive, zero and negative depth. Move the envelope to BIAS CV and check that depth has no effect there. Test both CVs, disconnects, initialization and rate changes separately.
3. **Persistence.** Save a new scratch patch with distinct values, cable routes and two instances. Quit and reopen. Verify the identities, unswapped controls, restored voltages and cables, and compare a fresh render after settling. Record Rack version, platform, plugin digest, evidence and any failures for each gate.
