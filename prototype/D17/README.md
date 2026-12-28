# Mix and space · listening with both hands

**Draft proposals. Physical hold.** Start with the sound in the first paragraph of a guide. Try the reach with every lead in place. Read the two arrangements at the same height before choosing how much rail to reserve. Each version stands alone. A and B change Core independently.

| Operation | Core | A | B | Play HP |
| --- | --- | --- | --- | --- |
| Remove a shared voice | [Mean · 10 HP](P081-Core/README.md) | [Reference bus · 11 HP](P081-A/README.md) | [Leave C out · 10 HP](P081-B/README.md) | 20 |
| Split stereo width | [Native side · 9 HP](P082-Core/README.md) | [Side insert · 10 HP](P082-A/README.md) | [Reverse highs · 9 HP](P082-B/README.md) | 17 |
| Reverse a return | [Two loops · 11 HP](P083-Core/README.md) | [Series option · 11 HP](P083-A/README.md) | [Duck the tails · 11 HP](P083-B/README.md) | 20 |
| Move through four corners | [Single voice · 8 HP](P084-Core/README.md) | [Opposite source · 9 HP](P084-A/README.md) | [Stereo audition · 10 HP](P084-B/README.md) | 14 |
| Choose a foreground | [Live requests · 10 HP](P085-Core/README.md) | [Freeze the decision · 11 HP](P085-A/README.md) | [Recover the background · 11 HP](P085-B/README.md) | 20 |

The linked front studies favour Compact. These are the narrowest passing alternatives tested here. Play buys a different cable route or hand position. No width is proven optimal. All listening, paper, cable, sample and mechanical tests are proposals.

**Reading the polarity switches.** On INVA and INVB the upper NOR keeps the sign and the lower INV reverses it. The proposed contacts are throw 3 open and throw 1 grounded respectively. Check the actual throw direction and contact sequence on a sample. The 11 HP arrangement keeps all three dials in a single row. The 20 HP panel puts both switches above the trims and keeps leads to the left for frequent reversals.

## What to compare

* **Common Ground.** The three source strokes borrow MIX4’s contiguous levels. In Compact a gap and the TRIM column distinguish the fourth stroke. Play drops REJECT by 24 mm. If it still reads as a voice, fail the arrangement before judging a cancellation.
* **Hinge Stereo.** Compare a two-finger fan with the opposed motion of AR. Play places SPLIT in between. With LEAN at centre, check both switch positions without nudging the width pair. Keep even instantaneous L, R and SIDEIN peaks within ±2 V at the sockets. MONO and TRIM cannot protect the early stages.
* **Parallel Returns.** Compare each wet level with the related send trim, much like the fader and shaft pairs of SEL-V. Here the full knobs need a 9 mm grip radius. Polarity is independent of drive. Test both loops together before accepting either route.
* **Turntable Field.** VCF relates a depth control to its input by alignment. Here the competing requirement is the corner map. Compare the staggered rear row with the straight west and east columns. Check that a hand can change SW while ANGLE remains still. CURVE changes the glide time.
* **Queue Mixer.** Play repeats SH’s vertical stack twice, putting requests beside tracks. Compact keeps inputs below the faders so the keys cannot drape across ORDER. The time dials stay apart from the three live levels. FADE has two speed regions with hysteresis, so verify the change near mid-travel by ear. The nominal 95.268 mA positive estimate for B is only 0.732 mA below the 96 mA design target at 50 °C. Hold for actual current, startup and hotter enclosures.

## A rule for the next bank

Place two related rows below a live bank when a hanging cable would cross its stroke. Offset the lower row by half a pitch **only if the names remain between the leads**. For vertical Ø4 mm leads on 12 mm centres that leaves 8 mm of clear strip. Centre a 6 mm label there and the ideal reserve is 1 mm per side. Check the actual glyphs, partner shapes and plug barrels as well. Read the lower row before patching the upper one.

The rule fails for a 9 mm word on that pitch and for a 6 mm word if each lead bows inward more than 1 mm. A literal square map can also matter more than lane density. In the first straight-column Turntable Field trial the vertical leads hid all of SE and part of SW. Play keeps the column geometry and moves the two rear legends 5 mm right. Try the map again with opaque leads and a real hand. Reject a mistaken corner even with perfect clearance numbers.

## Scale, parts and limits

Read the [comparison log](review.md), [project dimensions](../../doc/src/content/docs/architecture/dimensions.mdx), [panel guide](../../doc/src/content/docs/architecture/panels.mdx), [calculation assumptions](../panel-tools/README.md#width-and-motion-assumptions) and [electrical limits](../C17/engineering.md). Each guide gives both cable orders, pairs, all limiting distances and every intervening whole HP through the area bound. The bound packs the full asymmetric body rectangles in a 109.8 mm high strip with 0.1 mm inset at each side. Odd 9 and 11 HP widths use 5.08 × HP less 0.40 mm and need rail confirmation.

Use a grounded 128.5 × 1.5 mm black anodised panel, width as marked. Keep other nets isolated. Print Jost Bold and the master’s logo and signal contours in white. Keep 0.6 mm print margins and 0.15 mm features. Ordinary names use 2.4 mm type with the master’s switch and state sizes. Check both Ø6 screw head sweeps and the 1.4 mm switch spacer. The jack shoulders carry the 10 mm setback. Check stiffness and thread engagement on samples. Black nuts denote inputs and red nuts outputs.

The [C17 manifest](../C17/interfaces.json) gives manufacturer part numbers and supplier codes per control. The builder checks literal names, signed roles, indicators, fitted identities and counts, washers, posts, knobs, nuts and fasteners. Each circuit uses one front at a time. No additional indicators are assumed.

* Use Bourns PTL30-10R0-103B2 on the unipolar strokes. Alternate close tracks. The four-hole end normally faces down. At 0° put high on 3, low on 1 and at 180° interchange them. Keep 2 as wiper, B positive, E negative and L open. Each study records both orientations. Test actual upward increase, brightness and slot ends separately.
* Use Bourns PTV09A-4025F-B104 for continuous settings and PTV09A-4225F-B103 only for signed LEAN and DEPTH. Verify centre zero at the click. No small bare shafts are fitted. A future substitution would also require the 28.7 mm lower-shaft check.
* Dailywell 2MS1T1B1M2QES-5 travel and HOAUC HYCW-PJ301CM-146B plug and normal contacts need sample checks. Plans assume Ø10 plugs and Ø12 rotating knob envelopes. No MIX4 exception for Ø9 plugs or zero body allowance at 9.6 mm pitch applies.

## Reproduction

Run from the project root with the [pinned tools](../panel-tools/README.md). The complete build stops at the first failed screen. The audit also checks whether the next smaller width can hold the same grip spacing with the whole bank shifted sideways. If it can, try that arrangement before reducing pitch. Only a complete group can pass the last check.

```sh
python3 -m prototype.D17.audit
python3 -m prototype.D17.build
python3 -m prototype.D17.build --check
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D17
```
