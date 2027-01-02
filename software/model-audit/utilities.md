# Modulation and utility voltage references

[Run the eight independent checks](./utilities.test.mjs) with
`node --test software/model-audit/utilities.test.mjs`. They test nominal design examples
before connecting any processor. No engine, UI, chip emulation or bench result is implied.

At Central `51d7ce6d8680b9eeb8c5cc3c01cd2a544650478d` these ten faces have
[panel records](../../doc/src/components/panels.json) and [guide data](../../apps/playground/src/models.mjs).
All seven families lack active [rack tuples](../contracts/registry-v3.mjs). Their
trim and invert properties, SH threshold and MIX5 soft clip are virtual guide
settings. None is a physical control. The pinned drawings in each module's
`hardware/<board>/cad/drawings/panel-front.svg` match Central's SVG Git blobs
even though [the catalogue](../../catalog/hub.json) uses older commits.
The SH board is `tzdm-sh`, other board directories use the full panel ID.
Use adjacent `cad/panel.py` for refs (`cad/gen/panel.py` for AO 3U).

Voltages are instantaneous and unloaded. Input examples stay inside ±12 V.
Empty inputs contribute 0 V unless a normal is specified. Keep the plug flag
even at 0 V. Digital controls use travel 0–1 from left or bottom and signed
gain −1 to +1 with a zero detent. Lamp values represent signal magnitude or
positive voltage for comparison, without claiming calibrated brightness.
The default scalar tolerance is 10⁻⁸ V. The test uses local sample indices,
before any additional rack cable delay.

## M3 · [Noise and sampled modulation](https://github.com/Takazudo/tzdm-central/issues/346)

### NOISE · 3U 3HP and 1U 8HP

[Use](https://github.com/Takazudo/tzdm-noise/blob/40b48c893719a5677f8cea8a7ff1caa3c1b1bff2/doc/src/content/docs/project/how-to-use.mdx) · [Circuit](https://github.com/Takazudo/tzdm-noise/blob/40b48c893719a5677f8cea8a7ff1caa3c1b1bff2/doc/src/content/docs/architecture/index.mdx)

Both panels run J1 WHITE, J2 PINK, J3 BLUE and J4 BROWN together, with
no inputs, controls or lamps. Correct the current guide's four parallel
branches. BLUE differentiates PINK and BROWN integrates WHITE. PINK shares
some WHITE. Each output can be used alone without muting the others.

The test uses seed 12203, 65,536 frames at 48 kHz, a pink filter bank and
fixed voltage scales. It checks repeatability, a second seed, initial samples,
mean within ±30 mV and peak magnitude from 4.9 V to 5.5/6.5/6/7 V.
The [jack envelope](../../signals/jacks/tzdm-noise.json) allows BROWN up to
7.5 V. This fixture uses a 7 V limit. Mean power per bin over six octaves
starting at 187.5 Hz should slope by 0/−3/+3/−6 dB per octave within 0.5.
Full-band RMS targets are 2.9/1.5/1.35/1.5 V within 0.1 V here. The design
quotes approximate RMS over 20 Hz–20 kHz. These software tolerances apply
only to this sequence. Other rates, native/Wasm and output isolation need
separate live tests.

### SH · 3U 3HP

[Use](https://github.com/Takazudo/tzdm-sh/blob/0438380a7da570c66bf0a8dea4bfca94a7d4ff3f/doc/src/content/docs/project/how-to-use.mdx) · [Circuit](https://github.com/Takazudo/tzdm-sh/blob/0438380a7da570c66bf0a8dea4bfca94a7d4ff3f/doc/src/content/docs/architecture/index.mdx)

J1 TRIG rises at 1.83 V and rearms at 1.33 V in the nominal circuit.
[Central's gate levels](../../signals/jacks/tzdm-sh.json) are 2.0/1.2 V.
Keep those existing interface values separate from the comparator model.
SW1 SAMPLE is momentary and missing from the guide points. Each rising
source starts its own 0.26 ms pulse rounded up to a frame. Ignore further
edges on the same source during that pulse. While either pulse runs, track
J2 IN within ±10 V. Hold the last tracked value until another pulse. This
approximates the roughly 3 kHz practical trigger range and 0.20–0.35 ms
aperture. Digital button events assume clean presses and releases.

J3 OUT moves linearly from its current voltage, even on reversal. Interpolate
the 10–90% time of a 10 V step geometrically between RV1 SLEW bottom,
middle and top at 1.35, 44 and 1530 ms. Speed is 8 V divided by that time.
The lever lamp follows positive OUT only. Reset to 0 V and hold without
drift in software. Hardware startup is undefined and the held voltage can
drift. The fixture checks seven rates from 8 to 384 kHz and a one-second
stable hold. [Central's random-melody scenario](../../signals/patches.py)
uses tones and direct pitch. Patch 03 still needs real NOISE, AR EOC clock,
AO and OSC playback.

### AO · 3U 4HP and 1U 14HP

[Overview](https://github.com/Takazudo/tzdm-ao/blob/e88084a351cf14f462d215a64832ddc96b5a98f3/doc/src/content/docs/project/index.mdx) · [Circuit](https://github.com/Takazudo/tzdm-ao/blob/e88084a351cf14f462d215a64832ddc96b5a98f3/doc/src/content/docs/architecture/overview.mdx)

J3 = J1 IN × RV1 ATTEN + RV2 OFFSET (−5 to +5 V) + J2 OFFSET CV.
J2 is missing from guide points and should join the sum independently at
unity. Either input can be empty. RV2 works as a voltage source with no
inputs. Check 8 V × 0.625 = 5 V, inversion, centre cancellation, both
overload polarities and D9/D14/D19 magnitude lights on J1/J2/J3.
D20 CLIP starts at |sum| ≥10 V in this fixture, which bounds J3 at ±10 V.
The design's simulated onset is 10.01 V and the accuracy study covers
sums within ±9 V. H3 on 3U is a mounting post.

## M4 · [Utility and audio processing](https://github.com/Takazudo/tzdm-central/issues/347)

### MINMAX · 3U 2HP

[Use](https://github.com/Takazudo/tzdm-minmax/blob/3291187b616134e2f28b4d43a9c321184bc01fd5/doc/src/content/docs/project/how-to-use.mdx) · [Circuit](https://github.com/Takazudo/tzdm-minmax/blob/3291187b616134e2f28b4d43a9c321184bc01fd5/doc/src/content/docs/architecture/index.mdx)

Compare signed voltages within ±10 V every frame. J1/J2 feed J3 MAX and
J4 MIN. J5/J6 feed J7 MAX and J8 MIN independently. Add the second set
to the guide points. An empty input repeats its neighbour. Two empty inputs
give zeros. A plug carrying 0 V breaks the normal so −5 V and 0 V give
0 V and −5 V. Check crossings and all four gate combinations for OR and
AND. No controls or lamps. Ideal comparisons omit crossover transients.

### AB · 3U 3HP and 1U 6HP

[Use](https://github.com/Takazudo/tzdm-ab/blob/9ed217d6af62c33c9cfa53d8e015774b5ba18a2a/doc/src/content/docs/project/how-to-use.mdx) · [Circuit](https://github.com/Takazudo/tzdm-ab/blob/9ed217d6af62c33c9cfa53d8e015774b5ba18a2a/doc/src/content/docs/architecture/index.mdx)

SW1 up selects J1 A, down selects J2 B, driving J3 OUT at unity within
±10 V. Empty means mute. A high selected gate can create an edge. The
3U has an independent SW2 with J4/J5 → J6 missing from guide points.
The 1U needs only bank one in routing. Refuse a connected second bank
on conversion. No lamps or centre detent. Mechanical break time and
bounce are omitted.

### MIX5 · 3U 6HP

[Use](https://github.com/Takazudo/tzdm-mix5/blob/902cc3cf52a2ab16187f47b23e5b90e8ccd20f5c/doc/src/content/docs/project/how-to-use.mdx) · [Circuit](https://github.com/Takazudo/tzdm-mix5/blob/902cc3cf52a2ab16187f47b23e5b90e8ccd20f5c/doc/src/content/docs/architecture/index.mdx)

J1–J5 feed RV1–RV5 independently. Add channels 2–5 to the guide points.
For travel w use [Central's mixdown gain](../../signals/patches.py)
`1.07 × (2w − 1) / (1 + w(1 − w))`. At 75% it gives about +0.451.
The centre cancels exactly in software. D3 watches the sum before RV6 LEVEL
and lights immediately at ±10.5 V. Limit that sum to ±11 V and multiply
by LEVEL (0–1) for J6. Test cancellation, inversion, overload with LEVEL
at zero, clipping and immediate recovery. The real threshold follows the
supply. Extreme inputs above ±5 V can overload the first amplifier even
when the final sum cancels. The fixture models only sum saturation.

### SEL-V · 3U 8HP

[Use](https://github.com/Takazudo/tzdm-sel-v/blob/d05a7de7e87e20baf5925de6273e081c9ba1a444/doc/src/content/docs/project/how-to-use.mdx) · [Circuit](https://github.com/Takazudo/tzdm-sel-v/blob/d05a7de7e87e20baf5925de6273e081c9ba1a444/doc/src/content/docs/architecture/index.mdx) · [Selector](https://github.com/Takazudo/tzdm-sel-v/blob/d05a7de7e87e20baf5925de6273e081c9ba1a444/doc/src/content/docs/architecture/blocks.mdx)

For RV1–RV3 travel x the loaded preset is
`5x / (1 + 0.1x(1 − x))` V, giving 0/2.439/5 V at bottom/middle/top.
Add J1–J3 times RV4–RV6 signed gains respectively, then clip each at
±11 V. J4–J6 and the positive-only lever lamps follow those channels
regardless of selection. SW1 left/centre/right selects channel 1/2/3.
Only J7 MAIN adds J8 OFFSET × RV7 after selection and clips again at
±11 V. The [jack envelope](../../signals/jacks/tzdm-sel-v.json) extends
to ±11.4 V. Test each position on alternating polarities and signed OFFSET,
including muted depth. The guide points currently cover only RV1/RV2/SW1/J7.
Branch each channel before its output resistor. Physical lever motion
passes channel 2 between extremes. The fixture evaluates settled detents.
