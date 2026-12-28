# A mallet, a pluck, two bodies, a bow and a breath

[Choose a version](choices.md) · [Compare the drawings](review.md) · [Circuit and population](../C10/README.md)

**Proposed fronts only. Physical development remains on hold.** Start with the action you want to hear. Each link opens a patch, a two-hand task, two arrangements at the same scale, a failure to try and the parts that would perform it.

| Action | Core | A | B |
|---|---|---|---|
| Strike a bar | [Miss one mode](P046-Core/README.md) | [Brake a tail](P046-A/README.md) | [Move the pickup](P046-B/README.md) |
| Pluck a line | [Darken the returns](P047-Core/README.md) | [Reverse the return](P047-A/README.md) | [Stop recirculation](P047-B/README.md) |
| Couple two bodies | [Hear the delayed crest](P048-Core/README.md) | [Bias the exchange](P048-A/README.md) | [Detach mid-note](P048-B/README.md) |
| Bow a mode | [Find the onset](P049-Core/README.md) | [Reverse the stroke](P049-A/README.md) | [Roughen the contact](P049-B/README.md) |
| Overblow a pipe | [Cross the register break](P050-Core/README.md) | [Change the interval](P050-A/README.md) | [Separate syllables](P050-B/README.md) |

For a first listening comparison, prioritise P048-Core and P046-B. In the first, moving BRIDGE should change where stored energy goes. In the second, moving PICK should change only what the player hears from it. Listen to both outputs of each before trusting a single summed signal. Both fail the current estimate at temperature. This is a listening priority only.

## A rule for two-handed controls

Keep the moving pair within a single reach and put a pitch control that must stay fixed beyond the stroke. Lowering that pitch knob on a diagonal can save more space than squeezing the live pair. On the 7 HP bow the pitch axes differ by 16.66 mm horizontally and 8 mm vertically. Their 18.481 mm separation clears two 9 mm grip radii with 0.481 mm left. A straight row at the same x positions overlaps by 1.34 mm. Compare the lower SPEED stop with TUNE pinched, then check the plug and name below TUNE.

This rule needs a genuine setup control and room below it. It fails for a third live knob in the same row. On P048-A the 10 HP pitch axes have 31.7 mm between them. Centring WEIGHT on that line would give each pinch pair only 15.85 mm against 18.1 required. The Compact triangle drops WEIGHT 10 mm, leaving 0.741 mm between grip envelopes. Play leaves the three level and spreads them out. Choose Play if the lower approach to WEIGHT interferes with tracing A-IN. Test the rule again with real hands, boot shapes, printed text and neighbouring equipment.

## What the drawings assume

* [MIX4, SEL-V, AR, VCF and SH](../../doc/src/components/panels.json) supply five different precedents. The bar borrows the contiguous level bank, the pluck pairs level with duration vertically, and the bridge opposes the two tails. The bow follows the depth and CV order. The pipe's Play inputs form a narrow vertical stack. Compact keeps its leads under the bank to protect the whole sweep. Play moves incoming cables left and reserves the bottom for listening.
* Follow the [panel guide](../../doc/src/content/docs/architecture/panels.mdx), [dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [screen definitions](../panel-tools/README.md). Ground the proposed 1.5 mm black anodised aluminium front and isolate all other nets. Use the common logo, white contours, Jost Bold legends, 128.5 mm height, 10 mm setback and 109.8 mm support. Keep 0.6 mm to printed edges and check the 0.15 mm feature threshold. Normal labels use 2.4 mm. Switch names, states and polarity marks use the master's fixed sizes.
* [C10](../C10/interfaces.json) has 166 front instances across alternatives. Each candidate keeps its full interface. The 53 Bourns PTL30-10R0-103B2 faders have unipolar upward travel. Alternate the bodies across each bank. In each study file the high end changes from 3 to 1 at 180°, low from 1 to 3. Keep wiper 2, lamp B positive and E negative with L unused. Verify lamps under low current and check the 3 × 38 mm openings across 30.5 mm travel. The narrowest pitch here is 11.273 mm. MIX4's 9.6 mm exception has no worst-case room and restricts plugs to Ø9.
* The 16 continuous PTV09A-4025F-B104 controls turn clockwise. Only the 12 PTV09A-4225F-B103 signed TUNE and DETUNE controls get a centre tick and −/+. Verify zero at the click. No bare secondary shafts are proposed, so the 28.7 mm small-pot rule has no instance. Check Ø12 rotation, 9 mm pinch radius and shaft seating. Three Dailywell 2MS1T1B1M2QES-5 switches use an assumed 1.4 mm spacer, Ø7.87 washer and ±3.2 mm tip travel. Check lever angle, washer and contact order on samples.
* The 49 inputs and 33 outputs use HOAUC HYCW-PJ301CM-146B, with black and red nuts respectively. See [owner identities](../../.claude/skills/component-spec-audit/references/inventory.json) and [circuit assumptions](../C10/engineering.md). Thread engagement, support, full screw access, assembly, heat and sourcing remain open. There are no new indicators. Every lamp belongs to a slider.
* For each layout, the intent in study.json follows directed paths through the named C10 blocks. The contours show selected functional relationships. See the circuit diagram for all branches, summing signs, feedback and power. PICK in P047 sets excitation level. On P046-B it weights the output after storage.
* The screen checks a Ø4 cable against hands and printed legends. It allows cords to hang in front of plug boots and assumes separate depths on a stack. On seven Compact versions the additional projected clearance to a lower plug is negative. P048-B is tightest at −2.098 mm. Fit lower leads first, bend the upper leads forward, then check strain relief and inspect the names again. If the cords cannot cross at different depths, reject that arrangement for those leads. Play needs the same depth check down the left stack. No right-angle, bundled or stackable plug allowance is implied.
* The width tables start with rear area alone and try each integer below the selection on both banks. Each trial scales only x centres. Play deliberately keeps a separate cable side and generous working space. Its comparison width is a design choice. The 7, 9, 13, 15 and 17 HP widths here use provisional pitch less 0.40 mm. Check a physical strip. No result establishes a universal minimum or proves that the proposed circuitry fits behind a panel.

## Reproduce

Use the [pinned panel tools](../../panels/README.md) and the repo's frozen pnpm installation. From the root run the following. The first command rebuilds only these studies. The others read them.

```sh
python3 -m prototype.D10.build
python3 -m prototype.D10.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D10
```

For local viewing follow the [comparison procedure](../panel-tools/README.md#local-review), passing `--design-dir prototype/D10` during collection. Open the two 1:1 sheets at 100% with fitting off. Check the 50 mm bar with a ruler before using a paper mockup. No printed or hardware measurements have been taken.
