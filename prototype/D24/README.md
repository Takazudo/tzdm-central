# Five ways to articulate a clock

Choose by the part of the sound you want to move. The [comparison table](choices.md) links to every patch, both front arrangements, the complete width history and the individual circuit study. **All are proposals. Physical development is on hold.**

| What you want to play | Core | Change A | Change B |
| --- | --- | --- | --- |
| Keep one sound under the next | [Afterglow · stretch a tail](P116-Core/README.md) | [Cut its predecessor](P116-A/README.md) | [Accent the arriving stage](P116-B/README.md) |
| Put a roll inside a beat | [Needlework · count and mute](P117-Core/README.md) | [Bunch the middle hits](P117-A/README.md) | [Reverse the accents](P117-B/README.md) |
| Make a bend earn an attack | [Bowline · chase a target](P118-Core/README.md) | [Force the landing](P118-A/README.md) | [Accept a near miss](P118-B/README.md) |
| Split a stream between voices | [Letterpress · open five windows](P119-Core/README.md) | [Catch a pickup](P119-A/README.md) | [Exchange the destinations](P119-B/README.md) |
| Play a question and an answer | [Heelprint · press and release](P120-Core/README.md) | [Rest the answer](P120-A/README.md) | [Save the latest answer](P120-B/README.md) |

Core, A and B are separate choices for each instrument. Start with a low clock and the [startup and reset conditions for that version](../C24/README.md). Hold RST for at least 10 ms after the 500 ms startup interval and leave it low for 5 ms before clocking. Allow processor boot and stable scans where applicable. Each fresh sequence begins at one. Use the specified loads and accept the actual trigger levels. In particular the two scheduled instruments target 3.2 V pulses. Check receiver thresholds first.

For the first listening session try **Afterglow A** against Core. With the same six long decays, the change from six to one makes a single cut easy to hear. **Letterpress Core** is a second short test because two distinct sounds expose a split or lost strike. Reserve **Heelprint B** for a deliberate comparison of held voltages, cable sensing and replacement timing.

## How to read the comparisons

Compact keeps the number of HP low by moving plugs below the bank and, for full-size paired knobs, by staggering alternate grips. Play separates the timing bundle from the main hand. Follow each group on the bare front, check the cutouts and then trace the plugged view. Amber shows hand space, cyan shows rear envelopes and grey shows a model of vertically hanging leads. Black input and red output nuts show direction. Check the 50 mm line at actual size on each scale sheet before trying either front. No ruler, hand or hardware trial has been performed.

**Needlework** shows five counts beside every REP slot on the bare, plugged and scale views. Set the lever at a number, lift your finger and count the strikes at HIT. Only A has the continuous LEAN control. Use its upper tick for even spacing. Check the pointer against the sound because there is no detent. The linked reference proofs preserve the same ink for comparison.

**Afterglow Compact** needs a cable trial. The six ENV cords run between lower labels in projection, but straight drops can catch the lower plugs. Bring the cords forward, then down. If the bend pulls on the lower row or blocks a fader, compare Play with its separate left column.

## A rule for paired rows

Keep the live adjustment on the same x axis as its stage. If the next full-size knob cannot share the same height, stagger alternate knobs before moving a label or breaking the pair. For a 9 mm pinch radius plus 0.10 mm clearance, the centre distance must reach 18.1 mm. At a horizontal pitch of 12.226 mm, a 14 mm stagger gives about 18.59 mm. Test the two outer seams as well. A fingertip still needs to reach the stop on the adjacent track.

This trick ends when the added row steals a socket or a name. In an earlier Heelprint trial, a second shaft at y = 81 and RST at 94 left 13 mm vertically where the asymmetric bodies need 7.85 + 6.30 + 0.10 = 14.25 mm. At y = 79.5 and 96 there is room for both bodies. The label and finger tests still matter. On Heelprint A a full row of six plugs sets a stronger width constraint than the tuning bank. For frequent repatching compare Play first.

## Reproduce

Use the [pinned panel tools](../panel-tools/README.md) at the repository root. The builder writes only the local study outputs. The two checks reconstruct the drawings and join the control, population, diagram and width records.

```sh
python3 -m prototype.D24.build
python3 -m prototype.D24.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D24
```

For local inspection follow the [comparison workflow](../panel-tools/README.md#local-review) with `--design-dir prototype/D24`. See the [visual review](review.md) for risks, limits and outstanding work.
