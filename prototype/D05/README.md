# Five ways to play a decision

Start with the question you want to hear answered. Each link leads to a playable example, a way to challenge it and both panel arrangements. **All are proposals on physical hold.** Hand, paper, electrical and mechanical tests remain unrun.

| Question | Core | A | B |
| --- | --- | --- | --- |
| How close were the hits? | [Near Unison](P021-Core/README.md) | [Which player led?](P021-A/README.md) | [Unequal allowances](P021-B/README.md) |
| Can I ask for the next beat early? | [Downbeat Request](P022-Core/README.md) | [Hold the next two beats](P022-A/README.md) | [Open a prepared sound](P022-B/README.md) |
| Which voice keeps playing? | [Choke Latch](P023-Core/README.md) | [Allow tails to cross](P023-A/README.md) | [Refuse interruptions](P023-B/README.md) |
| Did I play the right order? | [Ordered Key](P024-Core/README.md) | [Check the final accent](P024-A/README.md) | [Hear progress as voltage](P024-B/README.md) |
| Who counts toward a chorus? | [Gate Vote](P025-Core/README.md) | [Veto an extra vote](P025-A/README.md) | [Capture on a pulse](P025-B/README.md) |

[Width decisions and limiting pairs](choices.md) · [Drawing review](review.md) · [Circuits and proposed parts](../C05/README.md)

Compact uses the smaller passing width in all fifteen comparisons. Play makes a different bargain. For example, a horizontal row of three keys above the timing tracks survives the addition of HARD in Play. Compact turns the word vertically to fit that fourth lever. Try changing the middle key with your eyes on the beat. An unintended change to an outside key would outweigh the width saving.

## Reading the drawings

The bare view uses the central white contours, logo and Jost Bold on grounded 1.5 mm black anodised aluminium. The upper right and lower left slots keep their full Ø6 head sweeps. Black nuts take signals and red nuts send them. Cyan outlines in the plugged view show the asymmetric rear envelopes, amber shows grip travel and grey shows Ø10 plugs with Ø4 hanging leads. The three red bars per slot show one moving lamp at three heights. Use the cutout view to check the openings and the 50 mm reference on each scale sheet before judging the hand movement at 100%.

The [panel screens](../panel-tools/README.md) assume 10 mm setback, 109.8 mm support height and 0.05 mm registration allowance per body. Keep a 1 mm opening web except for the standard 0.8 mm slot edge allowance. Ordinary names use 2.4 mm type. Switch names use 2 mm, with 2 mm single-letter or 1.65 mm longer state labels. Print limits are 0.6 mm to the edge and a 0.15 mm feature test. The A position on AWINS and KEY switches just meets the 0.05 mm clearance from the modelled tip. Inspect both lever ends, real washer height, 1.4 mm spacer and low-current switching before trusting that result.

[Panel dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [open holds](../../doc/src/content/docs/verification/holds.mdx) govern the trial. In particular, check jack identity, neck and washer engagement, plug drape, support stiffness, shaft seating and protrusion. Each PTL30 uses the 3 × 38 mm window, 30.5 mm maximum travel and 9.5 × 45.5 mm rear reservation. The second of adjoining tracks is inverted. Exchange 1 and 3 for that track, leave 2 as wiper, B positive, E negative and L open. Up increases the setting. Check lamp contrast and endpoint direction on samples. There are no signed or detented controls and no exposed trims. FADE and NEED take the full Ø12 knob screen and 9 mm pinch radius. No small shaft uses the 28.7 mm below-slider allowance.

### Where to put the cables

Keep the fingers that change a decision together, then trace the outgoing result with every plug fitted. Compact borrows MIX4’s contiguous bank without its 9.6 mm pitch or Ø9 plug exception. The narrowest fader pair here is 11.55 mm. VCF’s depth-to-CV alignment and SEL-V’s paired controls inform the G-to-USE strips. These strips justify sockets below the bank. Play puts leads on the left, stacks related events like SH and separates opposed decisions like AR’s two slopes. In Choke Latch the two life limits frame a lower break control.

**Limit of the rule.** Alignment helps until one lead covers the next name. In a 9 HP Gate Vote trial preserving the outside sockets, both COUNT and GROUP lost ink under the upper leads although the motion screen passed. The 10 HP version staggers the results between the input axes. A bent cable could still cross those labels. Try the third switch with one hand on NEED before accepting either arrangement. The [trial test](test.py) repeats that failure.

### Gate Vote scale

For each Gate Vote front a separate NEED comparison includes four 2.4 mm numerals centred at 8.6 mm radius. The [100 kΩ pot record](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) gives 280° mechanical travel. Assuming symmetry about noon, the [proposed target fractions](../C05/engineering.md) map to −112°, −42°, 42° and 112° clockwise from noon. The supplemental drawings preserve the shared cutouts and names, clear contour space for the numbers and repeat the thin-feature check. They illustrate the settings. The standard renderer and its four checked views retain the continuous NEED legend. Electrical travel, angular offset, thresholds, hysteresis and incorporation of the scale into the common print require review.

## Reproduce

Run from the repository root with the [panel dependencies](../panel-tools/README.md). The first command regenerates the study from [the front coordinates](fronts.py) and [listening tests](notes.py). The remaining commands check the local guide and drawings, shared generator and circuit joins.

```sh
python3 -m prototype.D05.build
python3 prototype/D05/test.py
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D05
```

The join checks 173 front roles across fifteen alternatives, comprising 51 inputs, 53 outputs, 34 illuminated faders, 31 toggles and four continuous knobs. Each proposal uses its own population once across both drawings. The signal paths in each study describe selected functional branches for the contours. Use the corresponding C05 diagram for all logic, power paths and timing qualifications. In particular, retain the [command deadline hold](../C05/engineering.md#command-deadline). Neither a drawing nor a calculated width authorizes physical development.
