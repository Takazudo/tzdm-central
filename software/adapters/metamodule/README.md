# Mono FOLD on MetaModule

Private source and build study. [Rack's plugin.cpp](../rack/plugin.cpp) builds again from source with the [shared processor](../../dsp/processors.hpp). Each call processes channel zero once. The host owns the cables. The site only runs `node software/adapters/metamodule/art.mjs` to check manifests, mappings, drawing inputs and placements. The optional build has no site output or install step.

## Supported mapping

[The reviewed panel manifest](../../panels/README.md) enables code 3 for MetaModule. The exact tuple is `tzdm-fold` revision 1, DSP revision 1, `tzdm-fold-3u` revision 1. The separate panel revision is 2. The offline gate joins eight editable parts by ref with [Rack's bindings](../rack/art.mjs) and checks the widget declarations, zero-volt input normals, jack directions, control defaults and vacant trailing slots. Run `node software/adapters/metamodule/art.mjs --layout` for the resulting front-view mm positions with the 6 HP margin included. Eleven synthetic mutations exercise refusal of drift.

The host schedules audio, routes cables, places controls and stores patches. The standalone delay, Diagram and rack editor are unavailable here. No conversion between tzdm JSON, .vcv and Hub .yml is provided. Stacked outputs, implicit sums, copies from inputs, polyphony, unknown modules and unassigned slots need explicit resolution before any transfer to or from a single-plug rack. FOLD reads channel zero only. No physical calibration is implied.

## Versions and scope

| Part | Tested selection |
| --- | --- |
| Firmware target | [firmware-v2.4.3](https://github.com/4ms/metamodule/releases/tag/firmware-v2.4.3), commit `11a7cd0c118b1e90cb01f8f1a74d779191071489` |
| [SDK](https://github.com/4ms/metamodule-plugin-sdk/tree/api-v2.4.1) | Firmware's gitlink `b40c239b7968a1684d06b90e2675ce509dfa7cb5` (api-v2.4.1), cpputil `8ca2f6d07b826d7ce3bc7dcf66aca9d847b85ad1` |
| Runtime SDK identity | version.cc and cmake/version.cmake both say 2.4.0. The [loader rule](https://metamodule.4ms.info/docs/versions.html) allows firmware major 2 with minor at least 4. This does not establish a successful load. |
| Compiler | [Arm GNU 12.3.Rel1 for Linux x86-64](https://gitlab.arm.com/tooling/gnu-toolchains-for-arm/-/tree/releases/12.3.rel1), arm-none-eabi-g++ 12.3.1, SDK GCC 12 plugin-libc (SHA-256 checked by CMake) |
| Tools | Node 24, Python 3.12, CMake 3.31.6, Ninja 1.13.2, CairoSVG 2.9.1 with Cairo, Pillow 13.0.0, pyelftools 0.33 |
| Plugin | Rack manifest 2.0.0, tzdm:tzdm-fold, no other plugin required. One fixed theme. |

The development SDK at `71d0140ceeea8f676628dd220ad71561f4a0d3db` shared the same API symbol list, version and GCC 12 archive. Use the release gitlink for the ARM proof. Keep the Rack manifest's NOASSERTION pending review of source, artwork, name, [SDK terms](https://github.com/4ms/metamodule-plugin-sdk/blob/api-v2.4.1/LICENSE.md) and third-party rights. No redistribution, listing or device acceptance is implied.

## Rebuild outside Git

From the repository root with the tools above installed, use a private scratch directory. Install the repository's Playwright Chromium for the CSS projection. The digest below is from Arm's .sha256asc file.

```sh
set -eu
pnpm install --frozen-lockfile
pnpm exec playwright install chromium
work=$(mktemp -d)
mm=$PWD/software/adapters/metamodule
git clone --branch api-v2.4.1 --recursive https://github.com/4ms/metamodule-plugin-sdk "$work/sdk"
curl -fLsS 'https://gitlab.arm.com/api/v4/projects/tooling%2Fgnu-toolchains-for-arm/packages/generic/gnu-toolchain/12.3.rel1/arm-gnu-toolchain-12.3.rel1-x86_64-arm-none-eabi.tar.xz' -o "$work/arm.tar.xz"
echo "bd13e558ac00b6b2389c72305a0ff9148c598e56de114620030ec0df66efcb5e  $work/arm.tar.xz" | sha256sum -c -
mkdir "$work/arm"
tar -xJf "$work/arm.tar.xz" --strip-components=1 -C "$work/arm"
export PATH="$work/arm/bin:$PATH"
cmake -G Ninja -S "$mm" -B "$work/build" -DMETAMODULE_SDK_DIR="$work/sdk"
cmake --build "$work/build" -j4
python3 "$mm/proof.py" "$work/build"
```

The SDK validates metadata and checks imports. The inspector reads the actual tar members, compares bytes with inputs and checks ARMv7 hard-float ELF32, init, SDK version export, SDK-2.4 marker, both manifests and exactly seven PNGs. The .mmplugin archive is **not bit-reproducible**. The pinned SDK invokes `cmake -E tar cf` without a fixed timestamp. The timestamp and header checksum fields change across clean builds. Compare the ELF and PNG member hashes. Leave the SDK archive intact.

## Static graphics review

The [4ms graphics rules](https://github.com/4ms/metamodule-plugin-sdk/blob/api-v2.4.1/docs/graphics.md) map res/*.svg to packaged PNGs. No dynamic SVG loading, NanoVG children or shadow rendering is assumed. The Rack adapter reports widget positions in 75 dpi units. The firmware uses PNG dimensions, ignores setHandlePosCentered and slides the cap over track height minus cap height. A 65 px track and 9 px cap give 56 px travel. Dial angles span ±135°. Moving parts remain separate from the opaque face.

Read pair-240.png and pair-180.png left to right. Columns show the revision 2 export, Rack art, packaged face, default/min/max, then the same poses with synthetic cables. rgb565-* shows quantized color and zoom-* enlarges it fourfold. The source gains a 0.24 mm margin per side for 6 HP. The 57 × 240 face uses five-pixel English legends with DEPTH abbreviated from CV DEPTH. The mask behind each legend clears decorative lines. Solid ink contrast after quantization measured 14.95 to 1. At 43 × 180 the small text and footer lose definition. Confirm readability in the running GUI.

The projection follows SDK units.hh and firmware module_widget_adaptor.hh, draw_img.hh and redraw.hh. Rounding of eight separate target boxes shifted centres by at most 0.453 px per axis at full scale and 0.465 px reduced. No box overlaps or crosses the face boundary. Pillow resampling, synthetic cables and these bounds cannot confirm LVGL blending, hardware hit testing or actual focus navigation.

[proof.py](proof.py) also measures the actual projected caps, dial centres, jacks and synthetic plug tips at defaults and both endpoints, with and without cables. Each grid has 60 comparisons against the manifest with a one-pixel limit per axis. The largest errors were 0.776 px at 57 × 240 and 0.582 px at 43 × 180, rounded up. The reduced legends still need device review.

The same command runs [project.mjs](project.mjs) with the verified PNG layers. Chromium projects them separately before pixel rounding at 75%, 100%, fit (360 px high) and 200%. Each scale checks the initial layout, a fractional pan, then edge scrolling after a viewport resize and colour preference change. The maximum deviation in Chromium 160 at DPR 1 was below 0.063 CSS px. This is a browser test of the layer geometry. The module uses a single fixed theme. The host dials sweep ±135° versus ±140° in the manifest. The 15 px DEPTH graphic represents an 8 mm Rack dial over a 7 mm manifest hit width.

## Optional 4ms headless test

Use a separate [firmware checkout](https://github.com/4ms/metamodule) at `695a2118dcb9305364753b77e836f75a2289d694` with GNU C++ 14.2. The simulator links the wrapper natively. GNU unique symbols are disabled on this target so the simulator can localize them during prelink.

```sh
git clone https://github.com/4ms/metamodule "$work/fw"
(
  cd "$work/fw"
  git checkout --detach 695a2118dcb9305364753b77e836f75a2289d694
  git submodule update --init firmware/lib/{cpputil,CoreModules,patch-serial,mdrivlib,thorvg/thorvg,flatbuffers,lvgl/lvgl} firmware/metamodule-plugin-sdk firmware/src/wifi/comm/flat
  git -C firmware/lib/patch-serial submodule update --init --recursive
  cd simulator
  cmake --preset headless-min -DTZDM_RESET_TEST=ON -DLOG_LEVEL=NONE -DEXT_BUILTIN_BRAND_PATHS="$mm" -DEXT_BUILTIN_BRAND_LIBNAMES=fold -DEXT_BUILTIN_BRAND_SLUGS=tzdm
  cmake --build build-headless -j4
)
python3 "$mm/simulate.py" "$work/fw/simulator/build-headless/simulator"
```

[simulate.py](simulate.py) runs the reset and knob probe, checks registration and compares the eight native element types, labels, slots, mm positions and normalized defaults to the offline layout. The headless dump adds “In” to both CV names and reports zero image sizes. In a separate synthetic patch the native patch player maps Hub knobs A–D to slots 0–3 in ResumeOnMotion mode. Each endpoint and one intermediate value per knob must leave the other three values unchanged.

Three 48 kHz traces in 32-frame blocks compare 16,384 float samples each with the direct kernel used by the Rack probe. The second, unmapped output must remain silent. The simulator has two audio inputs. Test IN alone, then IN with each CV separately. The reference includes the load balancer's 512 measured and 32 initial silent calls before frame zero. No samples are dropped. This does not execute the ARM binary.

### Empty state reset

[Firmware 2.4.3](https://github.com/4ms/metamodule/blob/11a7cd0c118b1e90cb01f8f1a74d779191071489/firmware/vcv_plugin/export/src/engine/Module.cpp#L54-L58) calls the parameterless `onReset()` when loading an empty state. The [SDK declares distinct virtual overloads](https://github.com/4ms/metamodule-plugin-sdk/blob/b40c239b7968a1684d06b90e2675ce509dfa7cb5/rack-interface/include/engine/Module.hpp#L336-L358). Both now clear the processor. The event handler keeps Rack's base call for parameter initialization. The parameterless handler is compiled only for MetaModule.

The opt-in Linux GNU linker test dispatches `--tzdm-reset-test` to [reset.cpp](reset.cpp) and passes all other arguments to the original headless main. It runs a registered instance for 1,024 samples at +1 V, unpatches every input, checks for a residual signal, then calls the real `load_state("")`. Before the fix the next sample was −0.315056 V. Afterward 32 disconnected samples were exactly zero and all 4,064 samples after reconnection equalled a fresh instance with the same controls. This tests native reset behavior only. Installed firmware, patch persistence, ARM execution and device audio remain untested.

## Later external input trial

A .mmplugin contains the ARM code and assets. A .vcv is a desktop Rack project. A .yml is a Hub patch that refers to installed modules. Under separate device authorization, map Hub inputs 1, 2, 3 to IN (0), FOLD CV (1), BIAS CV (2), and OUT (0) to Hub output 1. Assign knobs A–D in order to FOLD (0), CV DEPTH (1), BIAS (2) and LEVEL (3). The normalized defaults are 0.28, 0.69, 0.5 and 0.68. Depth and bias map to −1 through +1. Keep trailing reserved slots vacant.

Begin muted with a known external triangle. Raise level, sweep fold, then compare positive and negative depth with one CV at a time. Check unplugging, both CVs together, saved mappings after reload, measured load, clipping and dropouts separately. Device, audio, host UI and publication remain open.
