# Finding the second movement

[Choose an instrument](README.md) · [Circuit comparisons](../C11/README.md) · [Screen definitions](../panel-tools/README.md)

**Proposals only.** Keep sourcing, identity, heat, assembly, termination, insulation, stack, physical development and manufacture on hold. No measurements, hand trials, listening tests, paper checks or bench work have run. Read the [circuit limits](../C11/engineering.md) before interpreting the guides. The selected width means the smallest supported trial retained for this gesture. No global minimum or rear assembly fit is implied.

## A rule for future banks

With two or more related faders, put the frequently moved pair on one readable line and use the ends of the slots to show which controls belong together. Keep cable centres out of the projected hand strokes. Test a downward lead from each upper jack against every lower name before choosing a second row. A wider pitch alone cannot show a change of function.

* MIX4 groups five equivalent levels. Its 9.6 mm pitch has no worst-case body room and its matching row needs Ø9 plugs. Here a finger of radius 5.5 mm on each cap plus 0.1 mm separation already requires 11.1 mm between overlapping strokes. Even a body-only pass can fail the hand test.
* SEL-V pairs each lane with a secondary setting. On P052 the hand should drop from CAP to KNEE without crossing STEP. P053 similarly puts LIMIT by EXTRA. As on AR, the two ends of P051 stay opposed around the timing change.
* VCF aligns modulation depth and CV. That works when the lead falls away from the grip. P054-B Play instead puts the cue on the left and BEND at the foot. Verify the cost of reaching across to AMT with the cue already patched. SH can stack serial tasks. It cannot predict a safe two-finger reach on DIP and RETURN.
* A counterexample to a continuous row is P055. Four equal-looking caps can invite the hand to change a ramp instead of a rest. Lower TOP and FLOOR by 4 mm on Compact or 8 mm on Play. The offset is a reading aid only. Full travel still overlaps. Compact leaves just 0.15 mm between the DOWN and FLOOR grip envelopes against 0.10 required. If a glove or a larger fingertip moves DOWN, reject that width and try Play.

## What the drawings assume

[Panel rules](../../doc/src/content/docs/architecture/panels.mdx) and [dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) govern the grounded 1.5 mm black anodized aluminium face, 128.5 mm height and single white Jost Bold print. The central generator supplies logo, contours, normal 2.4 mm lettering and smaller switch marks. Contours trace functional influences through C11's time, path and sending blocks. They do not describe wiring. Grey hardware, amber grips, cyan bodies and black input or red output nuts belong to the inspection views. On a crowded patch a cord can cover part of the bottom title even if the control legends stay clear.

The geometry tables give raw distances and thresholds. Subtract the second number for reserve. Span is remaining reach within a proposed 105 mm two-finger limit, evaluated at opposite stops. For example P054 Compact places DIP and RETURN 12.8 mm apart. Their worst span is 33.08 mm across a 30.5 mm stroke, leaving 71.92 mm. The limiting grip listed for the whole panel can be a different pair.

* Allow 0.05 mm per obstacle, 0.1 mm between pairs, a continuous neighbour at each seam, 1 mm metal between openings and the generator's M3 exceptions at the edge. Sweep Ø6 screw heads through slot travel. Require 0.6 mm print inset and 0.15 mm minimum feature. Zero reserve at the nominal print limits needs a real process check.
* Centre the proposed 109.8 mm support height behind a 10 mm setback. Check asymmetric bodies and at least 12 mm between supporting jack shoulders. A long free end above lower jacks still needs a flex test. Use Ø10 plugs, 13.68 mm minimum column pitch and straight Ø4 hanging leads. Compact trades left-side sockets for black inputs above staggered red returns so cables drop away from the hand. Play keeps the first two leads at the left and splits the remaining sockets along the bottom. Retest cable bows, angled boots and insertion order.
* Use Bourns PTL30-10R0-103B2 (C17590043), 9.5 × 45.5 mm, 3 × 38 mm slots. Alternate tight neighbours. Each study records the upward high terminal as 3 normally or 1 after 180° rotation, with the other end low, wiper 2, B positive, E negative and L open. C11 describes the nominal electrical direction. Exchange the two track ends on the turned body, including signal-fed dividers. Verify increasing light or contribution with a positive source before accepting the orientation.
* Use PTV09A-4025F-B104 (C5830005) for continuous controls and PTV09A-4225F-B103 (C5440403) for signed DEPTH and AMT. Only the latter have a centre mark and −/+. Allow Ø12 rotation and a 9 mm pinch radius. No small shafts are substituted. Keep the 28.7 mm minimum if a future version places a small pot below a track.
* Use HOAUC HYCW-PJ301CM-146B (C56407603) and Dailywell 2MS1T1B1M2QES-5 (C908280) trial envelopes. Check washer seating and contact sense on real samples. A ±3.2 mm throw with 4.5 mm finger radius is an assumption. For P053-A/B and P054-A/B read the upper and lower states before moving the lever, then verify the intended electrical order against the C11 manifest. Never infer a contact from the drawn lever.

## What a hanging lead can hide

The drape and legend checks do not test cable depth against another plug. In front view a straight Ø4 mm lead needs 7 mm lateral separation from the centre of a Ø10 mm plug just to touch its outline. On Compact, P051-Core, P052-A and P052-B give 6.14 mm, leaving 0.86 mm of projected overlap. P051-A gives 5.94 mm and 1.06 mm of overlap. For example, the TAKE lead passes between HIT and BOW and intrudes into both outlines.

The upper lead would have to pass in front of the lower boot. Its outward clearance, bend radius, insertion order and removal access are unresolved. The projected overlap does not specify how far out to bend the cable. Try both patch orders with the intended boots, all adjacent jacks occupied and no side load. Reopen the selection if either order blocks a plug or finger. Keep these four Compact choices conditional even when the grip and label screens pass.

## Hearing the high rest

For [P055-Core](../C11/P055-Core.md), the [nominal timer](../C11/engineering.md#p055) with SPEED at minimum and zero PACE contribution gives a high rest of −ln(1 − (3q + 10)/35) seconds, where q is the TOP voltage in volts. The 0 to 5 V sweep predicts 0.336 to 1.253 s, a difference of ln(25/10) ≈ 0.916 s before offsets and clock decisions. Keep FLOOR, UP and DOWN fixed and compare both FLAT intervals against WAVE. The longer interval should coincide with the high plateau. These figures are calculated. No timing has been measured.

## How to repeat the review

From the root with the [pinned panel tools](../panel-tools/README.md), run the following.

```sh
python3 -m prototype.D11.build
python3 -m prototype.D11.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D11
```

The local audit compares every label, message, state, lamp, exact front identity, count and physical instance with the C11 interface and population. Both layouts cover every control in directed paths. Each record binds its exact circuit digest. The shared check rebuilds the four views and every width witness, including odd widths. Each narrower trial holds y and scales x alone unless study.json gives a regrouping. Start at the first width whose support rectangle can hold the summed body area ignoring all gaps. At 7 HP on P051-A, even moving the outer jack axes to 5.1 mm from the edges and staggering the knobs leaves GATE and TAKE 9.984 mm apart. The plugs overlap by 0.016 mm before clearance. BOW and BOTH also lose ink behind leads. At 8 HP the plug gap becomes 1.88 mm.

Use the [local comparison](../panel-tools/README.md#local-review) with `--design-dir prototype/D11`. At 4 px/mm inspect Compact and Play beside the 15 references. Compare bare names, cuts, full stroke and both switch positions, then trace every lead. Use the two 100% sheets with fitting disabled and measure each 50 mm line before trying opposite stops with mock leads. Repeat each guide's rejection task with adjacent controls marked and neighbours populated. Any displaced mark, mistaken function or unreadable state reopens the selection.
