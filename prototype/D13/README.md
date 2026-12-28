# Gesture and pitch fronts

Start with the [width and grip comparison](choices.md). Each row opens one listening exercise, a proposed rejection task, two front arrangements and their limiting dimensions. Try the smaller one first. If it fails under the hand, the second drawing shows what the extra rail space buys. **Physical hold applies throughout. Hand, print and bench tests have not run.**

| To play | Core | Change A | Change B |
| --- | --- | --- | --- |
| Strike a second voice with speed | [Two directions](P061-Core/README.md) | [Remember the peak](P061-A/README.md) | [Wait for stillness](P061-B/README.md) |
| Cross two voices | [Change leader](P062-Core/README.md) | [Pan through zero](P062-A/README.md) | [Move RIGHT remotely](P062-B/README.md) |
| Sweep a chord | [Open four windows](P063-Core/README.md) | [Recall the first voice](P063-A/README.md) | [Balance the accents](P063-B/README.md) |
| Reverse a movement | [Find a null](P064-Core/README.md) | [Square pressure](P064-A/README.md) | [Leave some dry motion](P064-B/README.md) |
| Answer a melody | [Reflect the notes](P065-Core/README.md) | [Capture a pivot](P065-A/README.md) | [Move in parallel](P065-B/README.md) |

## Reading the drawings

The two fronts for a version use the same [proposed population and operating limits](../C13/README.md). A and B each change Core independently. The white contours follow the control paths in each study file. Shared block names identify where signals meet. The circuit diagrams and playing states explain the internal sums, thresholds and switched alternatives. In particular, both P061 tails share DECAY. On P064-A the selected operand affects both results. On P064-B only PROD receives the dry contribution.

Use the plugged view to trace a finger past the amber reserves, cyan body outlines and hanging leads. Black nuts take inputs and red nuts send outputs. The plain drawing lets you read through a cable. The cut view isolates the openings. Print a single sheet at 100% with fitting off and measure the 50 mm line before making any reach judgment. If the reference is wrong, discard that test.

### A rule to reuse

When a finger crosses another lane at equal height, size the pitch from both fingers and the seam first. With two 5.5 mm radii and 0.1 mm separation the trial floor is 11.1 mm. P062 uses 14 mm in Compact and 21 mm in Play. Try exchanging heights without lifting either fingertip. For six simultaneous lanes with a 0.05 mm reserve on either seam the row needs 66.6 mm. P063-B at 13 HP offers 65.64 mm. Alternating the bodies helps with terminals but leaves the finger conflict.

The rule assumes those grips, full parallel travel and vertical cords. MIX4's contiguous levels are a useful visual reference. Its exceptional 9.6 mm pitch leaves no worst-case body room and its aligned Ø9 plug limit cannot serve this Ø10 screen. A successful fader row alone can also mislead. In P062-B at 7 HP, alternating RIGHT restores the orientation rule at 12.2144 mm pitch. The WIDTH and AMT pinch reserves still overlap by 0.5509 mm and the plug gap falls to 0.0332 mm against 0.1 required. See [the second trial](test.py).

### What moves to the bottom

Keep the patch column to the left and the performance hand to the right when a stack works, as in the narrow SH reference and P065 Compact. For a two-finger approach a low row frees the whole upper edge. P062 keeps the crossing pair together and P063-B puts each output under its own level. Like VCF depth and CV, the alignment saves a lookup during repatching. SEL-V suggests keeping a secondary adjustment close to its lane, but moving FINE below the sweep works better than putting it beside the narrowest AXIS stop. AR separates opposed movements. P061 instead takes opposite accents from one gesture, so keep UP and DOWN next to each other. A low lead can hide part of a module title. Identify the panel before patching and verify labels again with real bent cables.

## Fit assumptions

Follow the [screen definitions and width sources](../panel-tools/README.md) and [central panel practice](../../doc/src/content/docs/architecture/panels.mdx). The proposal assumes grounded 1.5 mm black anodized aluminium, isolated signal nets, 128.5 mm height, single white Jost Bold print, 0.6 mm edge margin and 0.15 mm minimum feature. Normal names use 2.4 mm type. Switch names and states use the generator's fixed sizes. Only real signed zero controls get the centre tick, detent and polarity marks. Check electrical zero separately.

The trial support sits 10 mm back and allows 109.8 mm of height. Allow 0.05 mm registration per rear envelope. The screen checks asymmetric bodies, webs, both moving Ø6 screw heads, jack shoulder support, fully swept Ø12 knob envelopes and 9 mm pinch radii, switch travel, full fader stroke, Ø10 plugs and Ø4 vertical drape. No small bare shaft is fitted, so the 28.7 mm lower trim rule has no instance here. Confirm lever travel, Ø7.87 washer, 1.4 mm spacer, threads, real support, grounding and deflection with samples. Jack columns require at least 13.68 mm. Staggered sockets with less than 9.5 mm horizontal separation enter that column check even when the original drawing was a row.

The [C13 interfaces](../C13/interfaces.json) use Bourns PTL30-10R0-103B2, PTV09A-4025F-B104 continuous and PTV09A-4225F-B103 signed knobs, HOAUC HYCW-PJ301CM-146B jacks and Dailywell 2MS1T1B1M2QES-5 levers. Propose a Ø10 LS10125ZW knob subject to shaft and seating checks. Each fader increases its fraction upwards. With the four-terminal end down use 3 high and 1 low. Reverse those ends on the seven inverted instances across both options. Keep 2 as wiper, B positive, E negative and dummy L open throughout. Lamp brightness follows positive wiper voltage. Confirm low-current visibility and polarity on samples.

## Reproduce

Use the pinned [panel tools](../panel-tools/README.md) from the repository root. The generator writes only this group. The comparison requires built Graphite reference assets. Use a new directory outside the checkout for its output.

```sh
python3 -m prototype.D13.build
python3 -m prototype.D13.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D13
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --design-dir prototype/D13
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --serve 3199
```

For a built Graphite collection containing this group, pass its dist directory to `python3 -m prototype.D13.test`. This checks the actual viewer citations as well as the in-memory projection. See [drawing review](review.md) for the remaining checks.
