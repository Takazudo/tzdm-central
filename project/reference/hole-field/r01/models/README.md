# Hole Field · Individual module studies

These 22 visual models compare one instance of each circuit family in 3U and Intellijel-style 1U. They preserve the R21 front-panel functions at a new set of trial locations. The handoff also contains three views of the same 7U × 40HP rack, unpatched and with two demonstration patches. The models do not play audio.

## Reading the models

Open a GLB in a glTF 2.0 viewer. Files use metres, with a Y-up orientation and the panel facing positive Z. Each individual file has named Hardware, Panel and PCBA groups. Separate those along Z to look at the board. The optional editable source uses millimetres. The black input nuts and red output nuts follow the original instrument. Labels in white boxes mark outputs.

| Family | 3U width | 1U width | Original IDs |
| --- | ---: | ---: | --- |
| OSC · oscillator | 14HP | 48HP | O1–O5 |
| VCF · filter and parallel dry VCA | 12HP | 40HP | F1–F3 |
| FOLD · wavefolder | 8HP | 24HP | W1, W2 |
| AR · looping ASR and AR envelope | 12HP | 38HP | E1–E6 |
| SH · sample and hold with post-hold slew | 6HP | 16HP | H1, H2 |
| NOISE · four noise colours | 6HP | 12HP | N1 |
| MIX5 · five attenuverters and manual level | 10HP | 34HP | M5A, M5B |
| MIX4 · four attenuverters and summed VCA | 12HP | 34HP | M4A, M4B |
| AO · attenuverter and offset | 6HP | 16HP | A01–A06 |
| MULT · buffered one-to-three multiple | 4HP | 12HP | B1, B2 |
| SWITCH · maintained A/B switch | 4HP | 12HP | X1, X2 |

## Rack and patch sketches

- The 1U utility row combines MULT, AO and SWITCH at 12 + 16 + 12 HP.
- The upper 3U row combines OSC, FOLD, VCF and NOISE at 14 + 8 + 12 + 6 HP.
- The lower 3U row combines AR, SH, MIX5 and MIX4 at 12 + 6 + 10 + 12 HP.
- P1 sends the triangle through FOLD, low-pass filtering and the MIX4 summed VCA. Set ENV to loop and patch ENV into ATTEN. Listen at MIX4 SUM. The VCF GAIN knob changes only its dry output.
- P2 clocks SH with ENV EOC in loop mode. Sample white noise and use the slewed output to modulate the filter cutoff. Listen to the filtered saw at VCF LP.

## Small-board experiments

1. **MULT 1U** tests the basic jack, indicator, power harness and buffered outputs under load. Compare three loaded channels and try the tallest plugged cable in a shallow case.
2. **AO 1U** adds the pot height, centre-zero behavior, local offset references, clipping and mechanical stiffness.
3. **FOLD 3U** is the first listening test. Patch an existing external oscillator before tackling a local octave reference, selector sourcing and V/oct calibration on OSC.

Test factory assembly of the exact mixed-technology parts before committing the panel. Aim for JLCPCB to fit all accepted electrical parts, with any special sourcing, programming and harnesses arranged externally. Confirm the 100 kΩ pot, three-position toggle, AS3340D and programmed NOISE2 individually. Check bushing reach and alignment on real samples. Panel nuts, caps, final assembly, calibration and inspection remain separate.

The four-layer hypothesis is a single board parallel to the faceplate. Four copper layers might save an entire stacked board if routing and component area permit. The model uses a 2 mm panel, 10 mm behind it, 1.2 mm board and 6 mm rear socket. About 17 mm behind the panel excludes the plug, cable and bend. The intended ±12 V and +5 V harness, shared reference circuits, protection and total current need a fresh design. One Zudo Bus r4 has eight outputs, short of the eleven shown here.

These are industrial design studies. All hardware shapes, board components, screw positions and connectors are illustrative. There is no validated electrical design, component placement, BOM, operating audio, manufacturing package or confirmed depth.

## Sources

- [Pause and restart guide](https://github.com/Takazudo/zudo-osc-hole-field/blob/main/doc/src/content/docs/project/restart.mdx)
- [R21 contracts](https://github.com/Takazudo/zudo-osc-hole-field/blob/d999b9294e7f78d4cff384ba3511597bba7894d7/project/osc-hole-field/block-contracts.json) and [circuit families](https://github.com/Takazudo/zudo-osc-hole-field/tree/d999b9294e7f78d4cff384ba3511597bba7894d7/design/spec/modules)
- [LED Block A7 thin PCB study](https://github.com/Takazudo/zudo-led-block/blob/main/doc/src/content/docs/project/a7.mdx) and [Zudo Bus r4](https://github.com/Takazudo/zudo-bus/blob/main/doc/src/content/docs/overview/index.mdx)
- [JLCPCB assembly options](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) and [Intellijel 1U format](https://intellijel.com/downloads/manuals/mult-1u_manual_2018.03.26.pdf#page=2)

## Optional model regeneration

The source directory contains the model and artwork generators only. With Node 26 and Python 3.12, run the commands below in that directory. The first run downloads npm dependencies and the two font conversion dependencies. The GLB files are complete on their own.

```sh
npm install
python3 -m venv .venv
.venv/bin/python -m pip install fonttools brotli
mkdir -p gen
.venv/bin/python fonts.py
node silk.mjs
node export.mjs
node checkglb.mjs
```

Edit the panel arrangement and trial HP values in `data.mjs`. The rack assumes 40HP for every row. Update its composition if you change the widths. `contracts.json` is a compact list of the frozen controls and ports. `model.mjs` describes the hardware masses. `silk.mjs` draws the artwork. The manifest gives panel sizes in mm. The metadata file includes the bench questions and original IDs for each family.

