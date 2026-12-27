# Five ways to steer uncertainty

Choose an instrument by the motion you want to hear. Every link opens one patch, two full-size front proposals, a way to disprove the playing assumption and the corresponding [circuit and proposed parts](../C15/README.md). A and B each change Core independently.

| Playing question | Core | A | B |
| --- | --- | --- | --- |
| How quickly should pitch return? | [Returning Drift](P071-Core/README.md) | [Move the resting note](P071-A/README.md) | [Stay at the edge](P071-B/README.md) |
| Which jumps deserve a second voice? | [Selective Redraw](P072-Core/README.md) | [Admit a late draw](P072-A/README.md) | [Climb, then start again](P072-B/README.md) |
| Should the voices move together? | [Shared Weather](P073-Core/README.md) | [Conduct the shared motion](P073-A/README.md) | [Delay the second entrance](P073-B/README.md) |
| When should a loop break into accents? | [Three-state Orbit](P074-Core/README.md) | [Trigger on the rise](P074-A/README.md) | [Suspend all three axes](P074-B/README.md) |
| How often should the texture change? | [Restless Latch](P075-Core/README.md) | [Tune each shade](P075-A/README.md) | [Favour an early return](P075-B/README.md) |

[Width and reach ledger](choices.md) · [Visual review](review.md) · [Electrical limits](../C15/engineering.md)

**Physical hold.** The panel studies are calculations. No paper ruler, sample, hand, patch or bench result has been obtained. The proposed patches assume clean 0/5 V gates, at least 5 s after startup and buffered destinations within each circuit’s limits. Attenuate pitch and modulation at the receiver. Keep audio levels down while patching. Check voltages at a meter or scope before connecting an unknown input.

## Read the drawings

Both fronts use the central panel generator with Jost Bold, the project mark and white contours on grounded 1.5 mm black anodised aluminium. Keep all other nets isolated. The contours follow functional influences in each study file. Follow the linked diagram for direction, timing and branch conditions. Red nuts identify outputs, black nuts inputs. The only signed dials are HOME, LINK, PUSH and BIAS where listed as centre-click controls. The PUSH socket on the latch receives a voltage. It has no detent.

A vertical PTL30 increases upwards. At 0° wire terminal 3 high and 1 low. At 180° exchange 1 and 3. Keep 2 as wiper, B positive, E negative and dummy L open. The three red positions in the overlay show one lamp at three possible heights. Keep switch throws clear and allow the 1.4 mm spacer. No small bare shafts are used. Preserve the 28.7 mm spacing rule if a lower small shaft is ever considered.

Use the [mechanical screen](../panel-tools/README.md#width-and-motion-assumptions) and [central dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) with every comparison. The 128.5 mm face assumes a 109.8 mm support 10 mm behind it. Reserve 0.05 mm per body, 0.6 mm to the print edge, 0.15 mm features, normal 2.4 mm names and the complete Ø6 screw sweep. The model includes asymmetric bodies, opening webs, Ø10 plugs, Ø12 knobs with 9 mm pinch radius, full fader strokes, adjacent modules at both seams, vertical Ø4 leads and 105 mm maximum paired reach. Oblique boots, lead bundles, moving fingers and mounting tolerances still need samples. In particular a vertical line can miss every name while running directly across another plug. Dress the higher leads to the left and test insertion from both directions.

## A rule to reuse

Reserve the hand at both ends of the stroke before aligning the controls beneath it. Borrow MIX4’s uninterrupted bank for equal roles, SEL-V’s vertical pairing and VCF’s depth-to-input alignment for related settings. AR’s opposed controls work for two endpoints. SH’s narrow stack works for a traceable sequence of ports. Keep timing and reset off the active sweep. A lower row is useful when the left stack would split a gesture or hide the input feeding it.

For two parallel, overlapping strokes the 5.5 mm finger radii plus a 0.1 mm gap require at least 11.1 mm pitch. Alternate the bodies under 14 mm and check both end connections. MIX4’s exceptional 9.6 mm pitch has zero worst-case body margin and its aligned Ø9 plug limit does not transfer here. A stagger can change the answer. On P075-A Play, HIGH and GLIDE are only 10.2744 mm apart horizontally but their strokes are separated vertically. Conversely, a nearby knob defeats a simple bank rule. P075-A at 8 HP can clear LOW against HIGH while LOCK overlaps HIGH. Check the actual distance to the swept segment, then check text and leads independently.

## Reproduce

Use the [pinned panel environment](../panel-tools/README.md#first-run). From the repository root run the following. The first command rewrites only these study outputs. The scoped join independently renders both fronts against the exact C15 records.

```sh
python3 -m prototype.D15.build
python3 -m prototype.D15.test
python3 -m prototype.D15.test_copy
python3 prototype/shared/check.py --design D15
python3 prototype/panel-tools/test.py
```

For local comparison use the [review harness](../panel-tools/README.md#local-review) with `--design-dir prototype/D15`. Select the same view on both fronts at 4 px/mm. In the print view disable fitting and check the 50 mm reference before judging hand positions.
