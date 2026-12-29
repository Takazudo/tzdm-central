# Five ways to move a sound on the beat

[Compare all 15 versions](choices.md) · [Drawing review](review.md) · [Circuit studies](../C22/README.md)

**Proposal only. Physical development is on hold.** Open any version for a patch, a hand sequence, two panels and the reasons for rejecting narrower trials. A and B each change Core independently. The two fronts for a version use identical electronics and control counts.

| Choose by hand | Core | A | B |
| --- | --- | --- | --- |
| **Rank** · Cross two heights to trade drum positions. | [Commit every lap](P106-Core/README.md) | [Rehearse a fill](P106-A/README.md) | [Hear the height as an accent](P106-B/README.md) |
| **Tollgate** · Move a fraction of each slice to its own destination. | [Keep the rest dry](P107-Core/README.md) | [Remember eight voltages](P107-A/README.md) | [Share one effect](P107-B/README.md) |
| **Two Rooms** · Reverse one beat of a stereo pattern. | [Swap immediately](P108-Core/README.md) | [Isolate the difference](P108-A/README.md) | [Glide between positions](P108-B/README.md) |
| **Return Trip** · Ride the balance of a different loop each beat. | [Pull a return to hear dry](P109-Core/README.md) | [Hear the decays](P109-A/README.md) | [Bypass the mix while the sends run](P109-B/README.md) |
| **Hem** · Lengthen the transition leaving one source. | [Smooth the wrap](P110-Core/README.md) | [Hold the current sound](P110-A/README.md) | [Brighten the incoming side](P110-B/README.md) |

Hem has conditional concept acceptance only. Preserve all NEXT onset times and counts, including two requests at one instant. The physical specification for the single jack is unresolved in all three versions.

## What the drawings reserve

Use the [central panel study method](../panel-tools/README.md). Each cut view shows the openings alone. Bare art carries the logo and white signal contours on grounded black anodised aluminium, 1.5 mm thick. The outlines follow representative functional paths through the [C22 diagrams](../C22/README.md). An input and a control can affect the same output through separate branches. Follow the circuit diagram for the full fan-out, including switches and normals. In plugged views black nuts receive signals and red nuts send them. Cyan shows the reserved bodies, amber the grip and grey the cable. Three red positions represent one moving lamp.

Use the central Jost Bold lettering at 2.4 mm, with the master's 2.0 mm switch names and 1.65 mm state captions. Check the 0.6 mm ink edge, 0.15 mm feature threshold, full Ø6 head sweep and metal webs separately. Assume a 10 mm setback and 109.8 mm support height. Check ground contact and stiffness on real hardware before lifting any hold.

| Front role | Proposed identity and evidence | Limit to verify |
| --- | --- | --- |
| Illuminated slider | [Bourns PTL30-10R0-103B2](../../.claude/skills/component-bourns-ptl30-10r0-103b2/facts.json) · C17590043 | Vertical unipolar travel. On even columns turn the body 180° and swap ends 1 and 3. Keep 2 as wiper, B positive, E negative, L open. Test a 30.5 mm stroke and slot ends. |
| Patch jack | [HOAUC HYCW-PJ301CM-146B](../../.claude/skills/component-hoauc-hycw-pj301cm-146b/facts.json) · C56407603 | Ø10 plug, 13.68 mm minimum column pitch and Ø4 hanging lead. Check actual shoulder and nut engagement. |
| Lever | [Dailywell 2MS1T1B1M2QES-5](../../.claude/skills/component-dailywell-2ms-toggles/facts.json) · C908280 | Verify up and down by continuity, 1.4 mm spacer and the assumed ±3.2 mm throw. Check the Ø7.87 washer and 8 mm nut corners against all legends. |
| SLEW | [Bourns PTV09A-4025F-B104](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) · C5830005 | Ø12 rotation envelope and 9 mm pinch radius. No centre click or sign marks. No small pot below a slider in these proposals. |

A 0.05 mm registration allowance per body is a study assumption. Check full manufacturing tolerances, different finger sizes, curved leads, adjacent modules and printed scale on samples. None of the numbers qualifies fit, sourcing or performance.

## A rule for other banks

Keep the part a player follows in the same column through the last action. Borrow the contiguous level row from MIX4, the paired controls from SEL-V, the depth-to-jack alignment from VCF and the opposed reach from AR. SH's narrow vertical stack suits shared controls. Prefer cables left and controls right until the connection itself identifies a lane. In that case put the connection below the sweep and test the next row with every cord fitted.

This rule stops at legibility. The comparison fixture for Rank hides all six lower trigger names behind six vertical leads. Even moving the names into the gaps can fail. On Return Trip an inward shift of R4 crowded R3. Moving the whole bank left restored the same offset to all four names. A second limit is hand size. MIX4's exceptional 9.6 mm pitch and Ø9 plug restriction do not support these trials. With 5.5 mm finger radius, 0.1 mm between fingers and 0.05 mm at either seam, five aligned tracks need 55.5 mm. A proposed 11 HP gives 55.48 mm. A stagger that changes the hand motion would need its own review.

## Reproduce

Use the [pinned dependencies and local comparison procedure](../panel-tools/README.md). Generate from [playing notes](notes.py), [coordinates](fronts.py) and the reviewed C22 records. The group check rebuilds all diagrams and compares SVG bytes. The independent electronic and physical questions in C22 stay open.

```sh
python3 -B -m prototype.D22.build
python3 -B -m prototype.D22.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D22
```
