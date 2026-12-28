# Percussion · Five ways to play the second sound

A second stroke can be a reply to a held note, a shell crest shaking a wire, another grain landing, the body of the drum or the next hand in a clap. Choose a version for that relationship first. Both fronts use the same [proposed circuit and parts](../C16/README.md) for that version.

**Physical hold. Hardware, listening, paper and real hand trials NOT RUN.** The [review ledger](review.md) lists the tightest grip gaps. Each link opens a patch, a failure test, the two full-size drawings with overlays, the control ledger and the width trials. The first number in each pair is Compact, the second Play. Compact is the narrower passing proposal in every row. HP applies to one front at a time.

| Instrument | Core | A | B |
| --- | --- | --- | --- |
| Heel & Toe | [Release pitch · 7 / 14](P076-Core/) | [Separate TOE rhythm · 7 / 14](P076-A/) | [Damp the reply · 9 / 16](P076-B/) |
| Wire Drag | [Threshold by ear · 7 / 14](P077-Core/) | [External detector · 7 / 14](P077-A/) | [Slow wire return · 8 / 14](P077-B/) |
| Grain Spill | [Population against loss · 7 / 14](P078-Core/) | [Restore a quarter of lost energy · 7 / 14](P078-A/) | [Change click length · 7 / 14](P078-B/) |
| Rim Distance | [Move inward · 7 / 14](P079-Core/) | [Reverse strike order · 7 / 14](P079-A/) | [Gate an outside tone · 7 / 14](P079-B/) |
| Clap Room | [Shape four tap peaks · 9 / 16](P080-Core/) | [Compress the clock · 9 / 16](P080-A/) | [Alternate sides · 9 / 17](P080-B/) |

## What fits on paper

Compact sends cables down from under the performance bank. A jack above the bank would put its lead through the rake. A left column on Play leaves room to separate controls by function and read the dial associated with a fader. Play uses deliberately wider pitch for simultaneous grips. Keep it for hands or cables that defeat the smaller mock-up. No global minimum or mechanical approval follows.

The [central screen](../panel-tools/README.md) measures from the top left. It uses the [project dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [panel style](../../doc/src/content/docs/architecture/panels.mdx). Assume a grounded black anodised aluminium panel 128.5 mm high and 1.5 mm thick, isolated from other nets. Use a single white print, central contours and logo, Jost Bold names at 2.4 mm with the master's switch lettering, 0.6 mm margin and a 0.15 mm feature threshold. Paths in each study show functional influence through timing and voice blocks. They include both socket normals and patched alternatives where applicable.

- At 10 mm setback, allow 109.8 mm support height and 0.1 mm side inset. Check both asymmetric body ends with 0.05 mm registration allowance per part, at least 12 mm between supporting jack shoulders, 1 mm metal webs and the standard 0.8 mm slot-edge exception. Sweep both Ø6 heads through the full slots. Repeat with real threads, washers, support flex and neighbouring fronts.
- Check Ø10 plugs against Ø12 knobs and 9 mm pinch radii, 13.68 mm jack column pitch, vertical Ø4 leads, flush side obstacles, full switch throw at ±3.2 mm with 4.5 mm fingertip radius and both state names. Test both insertion orders and bent cables on mock-ups. The assumed throw, boot shapes and room for hands remain open.
- Sweep each unipolar PTL30 across 30.5 mm with 5.5 mm finger radius. Require 0.1 mm between grip envelopes and at most 105 mm between paired targets at opposite stops. The 3 × 38 mm openings have rounded ends. Alternate tight neighbours and exchange track ends 1 and 3 for 180° bodies, retaining wiper 2, B positive, E negative and L open. All pots turn clockwise without a centre click. There are no exposed trims to invoke the 28.7 mm lower-shaft limit.
- The area bound packs rear body rectangles without gaps. From there test every whole HP below Compact by reducing horizontal pitch alone. Standard drawings and component sizes stay fixed. The 7 and 9 HP widths are provisional at 35.16 and 45.32 mm. Confirm strip fit before relying on either. Each rejection excludes that arrangement alone.

The [control audit](build.py) matches 158 face controls across mutually exclusive versions to individual instances and finishing hardware. They comprise 49 illuminated sliders, 35 knobs, eight switches, 35 black-nut inputs and 31 red-nut outputs. It checks washers, toggle spacers and two rack fasteners per panel. The audit uses published identities in C16 and grants no supply or assembly qualification.

## A rule for another bank

Keep two opposing live strokes together like AR and move a held third control down a lane if it blocks the reversal. In Grain Spill Play, GRAIN is 30 mm lower than LOAD and EMPTY. The TONE pairing borrows the SEL-V control relationship, while the side loom borrows the narrow SH stack. VCF's alignment works when the cable belongs to one setting. Here SIZE adds to the manual setting, so read GRAIN as the hand position even when the apparent click length changes.

That stagger fails for Clap Room. Lowering THREE by 30 mm would leave essentially no common stroke for a four-finger rake. Keep the bank level as in MIX4. Its exceptional 9.6 mm pitch has zero worst-case room and the aligned plug case limits plugs to Ø9. These studies retain the full Ø10 test. For a second counterexample, centring the SKIN cable at x = 23.9 mm initially obscured part of SNARE. Shifting it to 23.3 mm alone then put SHELL at risk. The final pair of inputs at 10.7 and 23.3 mm and a 0.55 mm left shift of SHELL clear the straight leads. Verify with real leads before accepting the smaller lettering gaps.

## Repeat the comparison

Run from the repository root with the [panel tool versions](../panel-tools/README.md). The build command without `--check` regenerates only this directory. Keep the review output in a fresh directory outside Git.

```sh
python3 -m prototype.D16.build --check
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D16
python3 prototype/panel-tools/review.py "$FRONTS" --design-dir prototype/D16
python3 prototype/panel-tools/review.py "$FRONTS" --serve 3219
```

Use the local comparison at `/compare/#key=P080-B&view=plugged`. Compare bare, cut, plugged and print at a common scale alongside the fifteen reference fronts. Check both ends of each stroke and all switch states on a 100% sheet after measuring the 50 mm reference. Fit mock leads and repeat each rejection trial. Record hand size, plug and cable dimensions and which witness marks moved before revising the choice.
