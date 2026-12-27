# Playing register, contour and shared motion

Choose a gesture, then open the [width and reach table](choices.md) for both fronts, the patch, print sheets and the limiting measurements. Every alternative is a single proposed instrument. The two arrangements for a version use the same [circuit and parts](../C14/README.md). Physical development and assembly remain on hold.

* **Octave Corral** keeps the pitch class while changing register. Try [Core](P066-Core/README.md) for a close bass line, [A](P066-A/README.md) to preserve larger leaps or [B](P066-B/README.md) to accent a wrap.
* **Elastic Unison** makes a following voice harder to shake off than to catch. [Core](P067-Core/README.md) separates the distances, [A](P067-A/README.md) follows a fifth and [B](P067-B/README.md) lets the pitch rest while the latch keeps listening.
* **Bend Table** draws four points across one sweep. Hear the [same path both ways](P068-Core/README.md), a [different return](P068-A/README.md) or a [pause inside a curve](P068-B/README.md).
* **Interval Magnet** leaves part of the bend intact. Compare [continuous pull](P069-Core/README.md), [sampled destinations](P069-A/README.md) and [different correction by sign](P069-B/README.md).
* **Motion Budget** trades depth among three voices. [Core](P070-Core/README.md) shares a fixed ceiling. [B](P070-B/README.md) moves it from a separate envelope.

## Open design decision

P070-A would give the lead first claim. Send 2 V to each lane, bring the weights up, set LIMIT at 3 V and monitor all three outputs and FREE. Moving LOCK from ALL to lead priority should change equal 1 V shares to 2, 0.5 and 0.5 V. Test recovery after reducing the budget below A alone. The [circuit](../C14/P070-A.md) calls the lower state A. The letter clears the moving tip by 0.012 mm, below the shared 0.05 mm limit. The proposed 9 and 15 HP arrangements in [fronts.py](fronts.py) both fail. Neither has a selected width or a passing record. See [the review](review.md) before comparing this option.

## Fitting a hand

Print both alternatives at 100% without fitting to paper. Measure the 50 mm line first. Mount paper copies side by side at equal height with adjacent obstacles flush to the seams. Use mock leads at every jack. Try the named simultaneous reach at opposite stops, then change one setting while checking neighbouring marks. Repeat from the other side with a lead sloping across the panel. Reject a hidden state, an accidental touch or a required second grip. Repeat with different hands and measure the actual lever, plug, fastener and knob envelopes before relying on the drawing.

The proposed grounded panel is 128.5 × 1.5 mm in height and thickness, black anodised aluminium with one white print. Keep all other nets isolated. The [shared screen](../panel-tools/README.md) models a 109.8 mm support 10 mm back with 0.1 mm side insets, 0.05 mm registration per body, asymmetric terminals and at least 12 mm between supporting shoulders. It sweeps a Ø6 screw head, Ø12 knob with 9 mm pinch radius, Ø10 plugs with Ø4 vertical leads, both toggle positions and the full 30.5 mm fader stroke. Check the proposed 1.4 mm switch spacer, 6 × 9 × 0.5 mm jack washer, nut engagement and stiffness separately. Inputs wear black nuts and outputs red.

Only FINE, SHIFT on Bend Table, TRIM and DEPTH receive a detent and signed marks. Every PTL30 rises toward more. At 0° connect the high end to 3 and low end to 1. At 180° exchange 1 and 3, retaining wiper 2, B positive, E negative and L open. The normal terminal numbering in the circuit tables describes the upright case. Use each study's orientation list for the inverted cases. The 28.7 mm bare-shaft rule does not shorten the space needed for the full knobs fitted here.

## A rule to reuse

Start paired parallel tracks at 11.1 mm pitch or more when the assumed finger radius is 5.5 mm and the required residual is 0.1 mm. Reserve another 5.55 mm from each outside axis to a flush neighbour. Four in-line tracks then need at least 44.4 mm, five need 55.5 mm. The proposed 11 HP width is 55.48 mm, just short even before accommodating other controls. This bound applies only to a straight simultaneous bank. Split rows, different hands or a sideways approach require a new trial.

MIX4 keeps the four levels together but its 9.6 mm spacing would overlap these grips by 1.4 mm, even before the extra reserve. Its Ø9 lead exception does not carry over. There is a second failure in the opposite direction. A straight row of four jacks on P069-A at 10.033 mm centres has only 0.033 mm between Ø10 plugs. Moving alternating centres down 3 mm leaves about 0.472 mm. The labels must still clear both leads and neighbouring plugs.

## Reproduction

Use the [pinned renderer](../panel-tools/README.md) and the reviewed C14 records. Edit the coordinate and playing sources, then rebuild from the repository root. The generation and group tests intentionally stop on incomplete or unsafe proposals. No independent review or physical qualification is implied.

```sh
python3 -B -m prototype.D14.build
python3 -B -m prototype.D14.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D14
```
