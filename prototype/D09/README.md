# Timbre · five ways to reshape a sound

Pick the change you want to hear. Each link gives a patch, a movement to try and two fronts for exactly the same circuit. A and B each start from Core. Compare [widths and grip limits](widths.md), [drawing observations](review.md) and [circuit studies](../C09/README.md).

| Instrument | Core | A | B |
| --- | --- | --- | --- |
| Wave Splice | [Replace part of a cycle](P041-Core/README.md) | [Time it from a third source](P041-A/README.md) | [Hear the discarded material](P041-B/README.md) |
| Sideband Pair | [Pull a note in two directions](P042-Core/README.md) | [Reverse the external carrier](P042-A/README.md) | [Grow a rising series](P042-B/README.md) |
| Phase Ladder | [Draw a moving notch](P043-Core/README.md) | [Turn a dip into an accent](P043-A/README.md) | [Give a second voice the last three stages](P043-B/README.md) |
| Spectral Imprint | [Let speech open noise](P044-Core/README.md) | [Send a kick to the highest band](P044-A/README.md) | [Rework a frozen vowel](P044-B/README.md) |
| Slope Distortion | [Reverse the steep edge](P045-Core/README.md) | [Gate the returning rasp](P045-A/README.md) | [Mark upward limiting](P045-B/README.md) |

**Physical hold.** These are proposed listening and hand tests. No powered test, physical print, patch, build or assembly has been qualified. For each proposal start muted through startup, keep source peaks within 3 V, respect the individual CV ranges in the linked diagrams and reduce level before switching. Red nuts send and black nuts receive. Red fader light can mean manual setting or positive contribution. Check each version before interpreting a dark lamp.

## Read the four drawings

The bare view uses the central logo and signal contours in one white print on grounded 1.5 mm black anodised aluminium. Each cut view removes the ink. The patched drawing shows the full grip in amber, rear reserves in cyan, vertical cables in grey and three positions of each moving lamp. The sheet adds a 50 mm reference. Print at 100% without fitting and measure the reference in both orientations before judging reach. A browser check cannot establish printer scale.

The [screen definitions](../panel-tools/README.md) give the width sources and assumptions. Use 128.5 mm height, a 10 mm setback and a 109.8 mm support inset 0.1 mm per side. Keep all nets except ground away from the metal. Check two diagonal M3 slots throughout the Ø6 head sweep. Leave 1 mm between openings and to the edge with the stated 0.8 mm exception for the standard slots. Check 0.05 mm registration per rear body, label separation, 0.6 mm print margins and 0.15 mm minimum features. Jost Bold names stay at 2.4 mm with the central 2 mm toggle names and 1.65 mm states. A tick and signs appear only on the two families of signed SHIFT. Test click offset. Spectral Imprint has a direct centre region and two outer selections with hysteresis.

| Panel role | Identity retained from the circuit | What still needs a sample |
| --- | --- | --- |
| Fader | [Bourns PTL30-10R0-103B2](../../.claude/skills/component-bourns-ptl30-10r0-103b2/facts.json) · C17590043 | Check the 30.5 mm stroke in a 3 × 38 mm round-ended opening, end clearance and visibility at low lamp current. |
| Dial | [Bourns PTV09A-4025F-B104 or signed PTV09A-4225F-B103](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) · C5830005 or C5440403 respectively | Verify Jtung LS10125ZW seating, pointer direction and the Ø12 rotation and 9 mm pinch radius. Both remain full knobs. There is no small shaft under a fader to invoke the 28.7 mm rule. |
| Jack | [HOAUC HYCW-PJ301CM-146B](../../.claude/skills/component-hoauc-hycw-pj301cm-146b/facts.json) · C56407603 | Match the exact drawing, shoulder, switched contact and washer. Test Ø10 plugs and Ø4 leads at full occupancy. Check the 13.68 mm column minimum and rigidity under the furthest grip. |
| Lever | [Dailywell 2MS1T1B1M2QES-5](../../.claude/skills/component-dailywell-2ms-toggles/facts.json) · C908280 | Test both ends of the assumed ±3.2 mm throw with the 1.4 mm spacer, Ø7.87 washer and 8 mm nut corners. Confirm labels by continuity. |

Use the logical lower and upper functions from the circuit table. The numbered end assignments there describe the upright track. For alternate bodies turned 180°, read the upper function on 1 and the lower on 3. Upright has upper 3 and lower 1. Wiper 2, B positive, E negative and dummy L open stay unchanged. Each study file records this proposed reversal. Verify polarity and rising action before lifting the hold. Do not infer wiring or the complete fan-out from the contours. For example, Sideband Pair draws a return through the send block because LOOP samples UP before the output resistor. With both external phases inserted, RATE and RANGE affect only the internal oscillator.

## A rule to try on another instrument

Follow a control with the same finger from its extremes to the place a cable changes its meaning. Keep that connection below the track when a crossed pair would reverse the intended action. The near-aligned CV row on Slope Distortion borrows VCF’s vertical pairing and AR’s opposing movements. Park a shared setting elsewhere, as on SH’s narrow stack. For a bank, keep levels contiguous as on MIX4 and separate a companion setting by height as on SEL-V. Try shared leads on the left first.

There are two limits. A 5.5 mm finger radius on each track plus 0.1 mm clearance needs 11.1 mm pitch while travel overlaps. MIX4’s exceptional 9.6 mm pitch leaves no worst-case body room and limits aligned plugs to Ø9. Also, one column can hide what lies below it. On Slope Distortion B a third socket beside MIX put its SIGN lead across EDGES. Moving SIGN up to the left of GAIN keeps the two lower names between the hanging leads. Check that the displaced U-CV name still leads back to the left socket. Reject the rule if real leads bend across that opening.

## Reproduce

Use the [pinned panel tools and local comparison instructions](../panel-tools/README.md) from the repository root, with this directory as the design input. The playing text and coordinates are authored in [playing.py](playing.py), [pages.py](pages.py) and [fronts.py](fronts.py). Regenerate version pages, width decisions, study files, SVGs and records together.

```sh
python3 -B -m prototype.D09.build
python3 -B -m prototype.D09.test
python3 -B -m prototype.D09.trials
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D09
```
