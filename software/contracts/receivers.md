# The 14 inputs that are not playable yet

Part of [#104](https://github.com/Takazudo/tzdm-central/issues/104). The Playground has eleven active inputs on the newest revisions. These 14 complete OSC, AR, VCF and MIX4.

**This is a proposal with tests. No input becomes playable here.** The eight tuples, the engine, the worklet and all saved patches stay as they are.

| File | Content |
| --- | --- |
| [receivers.mjs](receivers.mjs) | Panel refs, roles, controls and host slots |
| [../dsp/receivers.mjs](../dsp/receivers.mjs) | Reference laws in plain JavaScript, the oracle for later kernels |
| [vectors-receivers.json](test/vectors-receivers.json) | 31 values worked by hand |
| [receivers.test.mjs](test/receivers.test.mjs) | Joins to the panel and jack records, slots, vectors and short renders. Run with `pnpm test:contracts`. Needs Node only |
| [receiver-test.mjs](../dsp/receiver-test.mjs) | Compares the reference, new jacks empty, with the shipped revision 2 and 1 kernels. Part of `pnpm test:dsp` when `ZIG` is set |

## Voltage laws

V is the jack voltage limited to ±12 V. Depth d is −1 to +1 with a centre click, and 0 by default.

| Input | Jack | Law | Basis |
| --- | --- | --- | --- |
| OSC FM | J2 | Pitch + 0.5 × d × V octaves | [Circuit](https://github.com/Takazudo/tzdm-osc/blob/2e0950b3a1c04dd80961a5caf01032ab18595d7f/doc/src/content/docs/architecture/circuit-review.mdx): 200 kΩ, 10 µA per octave |
| OSC PWM | J3 | Width = PW + 0.0904 × d × V, limited to 0…1 | Same page: PW moves 3.6 to 94 % over 5 V through 100 kΩ, PWM has 200 kΩ |
| OSC SYNC | J4 | Rising edge at ≥2 V restarts the wave, rearms at ≤0.5 V | [Jack record](../../signals/jacks/tzdm-osc.json). The restart is the goal of the module's bench page |
| AR RISE CV, FALL CV | J2, J3 | Time × 2^V, so +1 V doubles it. No depth control | [Circuit](https://github.com/Takazudo/tzdm-ar/blob/dd86868c7ba8e03e56fef7b8ef21479731575e82/doc/src/content/docs/architecture/index.mdx). Simulated factor 1.977 to 1.997 |
| VCF RES CV | J3 | RES + d × V / 5, limited to 0…1 | Jack record: 5 V covers the range |
| VCF GAIN CV | J4 | OUT = IN × (GAIN + d × V / 5), gain limited to 0…1 | Same. Dry path only |
| MIX4 IN 2–4 | J2–J4 | Each × its own channel gain, then summed | Circuit: four equal amplifiers |
| MIX4 CV 2–4 | J7–J9 | LEVEL n + d × V / 5, limited to 0…1 | Same law as CV 1 |
| MIX4 M CV | J10 | MASTER + d × V / 5, limited to 0…1 | Same |

- **0 V and an empty jack sound the same** on all 14, because every normal goes to ground. The connection flag still has to be kept for the picker, probes and key handling. Pulling a high SYNC cable counts as falling to 0 V.
- **Any output may drive any input.** Roles are hints. They never refuse a cable.
- **CV is read on every sample without smoothing.** Only controls slew, as in the existing kernels.

Project choices, free to change before the first kernel: AR times stop at 1 ms and 10 s. The MIX4 sum stops at ±11 V before MASTER, from the jack record. GAIN and LEVEL 2–4 start at 0. A sync restart has no edge correction and can alias.

## Comparing a kernel with the reference

- **Use the octave arithmetic of `ratio()` in [voice.zig](../dsp/voice.zig).** The reference has the same operations. An exact power differs by only 2 × 10⁻¹³, but phase adds it up: at 48 kHz, 440 Hz and 5.5 V, TRI was 1.19 × 10⁻⁷ V off after one second.
- **Limit: 10⁻⁸ V on every output, over one second from a fresh state**, with the cases in receiver-test.mjs. Do not raise the limit for a new kernel.
- The old kernels stay untouched, so old revisions keep their sound.

## Older revisions

Each model gets a new revision. An old patch keeps its pinned tuple and its sound. Existing IDs keep their slots, and new ones only go to the end. Two things need care:

- **PW is fixed at 50 % in OSC 1 and 2.** An upgrade to revision 3 must write 0.5 into the new control.
- **MIX4 revision 1 has no sum limit.** A channel above 11 V differs in revision 2.

## Engine size

| Model | Parameters | Inputs | Outputs | ABI 2 (4/3/8) | Private ABI 3 (12/12/8) |
| --- | --- | --- | --- | --- | --- |
| OSC 3 | 6 | 5 | 5 | No | Fits |
| AR 3 | 3 | 4 | 2 | No | Fits |
| VCF 2 | 6 | 4 | 2 | No | Fits |
| MIX4 2 | 10 | 9 | 1 | No | Fits |

Counts include permanent holes. **None of the 14 inputs needs the 10,528-byte plan of [#294](https://github.com/Takazudo/tzdm-central/issues/294) Stage 2.** That size serves larger proposed panels, with up to 11 outputs and 16 controls. The [existing 5,408-byte plan](../engine/wide.md) already holds these four models. It still rejects their codes, and reads only three input slots per model.

## Order of work

| Step | Needs |
| --- | --- |
| 1. Laws, slots and vectors (here) | Node |
| 2. Kernels, checked against the reference within 10⁻⁸ V, and against revision 2 with the new jacks empty | Zig 0.14.1 |
| 3. New codes behind their own feature bit in the private ABI 3 build, native and Wasm | Zig 0.14.1, engine ownership (L) |
| 4. Registry tuples, a control type with named positions for SYNC, panel bindings, picker | L and T accepted |
| 5. Real AudioWorklet and browser | Chromium of the site workflow |

## Open

- **Soft sync has no law.** The panel switch has soft, off and hard. No record says what soft does to the wave, so the reference refuses it. Show that position as unavailable until the chip has been measured.
- OCT, FINE, RANGE, the AR switches and the other pending outputs are not part of these 14 inputs.
- The laws are digital sketches of calculated and simulated circuits. Nothing was measured.
