# Thirty fronts for five melody quantizers

**Physical hold. Print, fitting and hand tests NOT RUN.** Each link compares Compact with Play, in HP.

| Study | Core | A | B |
| --- | --- | --- | --- |
| Slope Runner | [7 / 10](P156-Core/README.md) | [7 / 12](P156-A/README.md) | [8 / 12](P156-B/README.md) |
| Degree Walk | [7 / 12](P157-Core/README.md) | [7 / 12](P157-A/README.md) | [8 / 12](P157-B/README.md) |
| Phrase Stamp | [7 / 12](P158-Core/README.md) | [7 / 12](P158-A/README.md) | [7 / 12](P158-B/README.md) |
| Ornament | [7 / 10](P159-Core/README.md) | [7 / 12](P159-A/README.md) | [8 / 13](P159-B/README.md) |
| Stair Echo | [7 / 10](P160-Core/README.md) | [8 / 12](P160-A/README.md) | [8 / 13](P160-B/README.md) |

## Compact is for one hand, Play for two

Compact keeps all cables in a column at the left, and the main controls of a study lie under one hand. Play puts them far enough apart for two hands. How that is done differs from study to study and is written in [playing.py](playing.py):

- **Slope Runner:** a pair of faders, or one fader at each edge.
- **Degree Walk:** LEAP above HOME in one line, or both next to each other.
- **Phrase Stamp:** MOVE low beside the levers, or between cables that hang left and right.
- **Ornament:** speed and side for finger and thumb, or figure left and speed right.
- **Stair Echo:** STEP above two faders, or between them.

## Rules used on every front

- 128.5 mm high, white on black, drawn by the shared generator through the [panel tools](../panel-tools/README.md). Both fronts of a version carry the same parts from the same [C32 record](../C32/README.md).
- All faders rise upwards. Two faders closer than 14 mm are mounted head to tail with swapped track ends, listed as "turned".
- The upper throw is what the switch is named after: MINOR, ABOVE and REV are on when the lever is up. MINOR had to be on top anyway, because the J of MAJOR would touch the lever there.
- ROOT carries the same twelve marks everywhere. LEAP, MOVE, LENGTH, TURNS and REPEAT print their numbers, DELAY of P160-A its eight clock ratios. The marks show nominal positions, the real travel is not measured.
- No cable covers a control name. Cables of Play cover part of the module name at the bottom, with the share given on each page.
- 7 and 13 HP are widths calculated as 5.08 × HP − 0.40 mm. Try them on a real strip first.

## Widths come from failed trials

One size below each Compact front was placed again by hand, with jacks at the edge and controls pushed as far right as they can go. All fifteen fail, and the measured clash is on each page. P160-A was also tried at 7 HP and failed there, because the ratio marks ran into the REPEAT fader. P156-B and P159-B began at 10 HP and became 8 HP when their lower corner was used.

Play fronts are not narrowed. They are as wide as two hands ask for, their pages list only the same front with less room, and a tighter Play is possible.

## Files and checks

[fronts.py](fronts.py) holds every position, [playing.py](playing.py) the hand sequences, [build.py](build.py) draws, [test.py](test.py) reads the finished drawings back. [What I saw in the pictures](review.md). The panel packages are pinned in [panels.yml](../../.github/workflows/panels.yml).

```sh
python3 prototype/panel-tools/test.py
python3 -B -m prototype.D32.build
python3 -B -m prototype.D32.test
python3 prototype/shared/check.py --design D32
```
