# Pitch quantizers · 30 proposed fronts

**Physical hold. Paper, printing, fitting, hands, cables and hardware tests NOT RUN.**

Two fronts for each of the 15 [C30 circuits](../C30/). Both use the same parts, and they ask for different hands.
Each link opens the comparison with four drawings per front, the positions, the tightest distances and the narrower
widths that failed. Numbers are Compact / Play in HP.

| Study | Core | A | B | What Compact asks | What Play asks |
| --- | --- | --- | --- | --- | --- |
| P146 Two Scale Fade | [10 / 11](P146-Core/) | [10 / 11](P146-A/) | [10 / 11](P146-B/) | one hand travels from scale A to scale B | a hand on each scale, thumb on BLEND |
| P147 Heard Scale | [9 / 11](P147-Core/) | [9 / 11](P147-A/) | [9 / 11](P147-B/) | teach left, play right, KEEP between | KEEP alone at the edge |
| P148 Bent Degrees | [10 / 17](P148-Core/) | [10 / 17](P148-A/) | [10 / 17](P148-B/) | one hand tunes and fades | left tunes a zigzag of dials, right fades |
| P149 Wide Notes | [12 / 18](P149-Core/) | [12 / 18](P149-A/) | [12 / 18](P149-B/) | push neighbours together | one finger per fader |
| P150 Vibrato Keeper | [7 / 9](P150-Core/) | [7 / 11](P150-A/) | [7 / 9](P150-B/) | two fingers of one hand | a thumb at each edge |

Compact is proposed everywhere, because the rule is to take the narrower front that passes. [review.md](review.md) says
where Play may be worth its width: P149 for thick fingers, and P147-B.

## Marks

* **ROOT** has the same twelve letters on every front: C to B, sharps as a line.
* **SCALE A and SCALE B**: PH phrygian, MI minor, DO dorian, m5 minor pentatonic, M5 major pentatonic, MX mixolydian,
  MA major, LY lydian. From dark to bright.
* **KEEP** on P147 counts notes, 1 to 12. On P150 it is an amount and has no numbers.
* **MINOR** is up, MAJOR is down, on every front. In the same way SEVEN and SLIDE are up, FIVE and STEP are down.
* On P148 the names are the degrees, 1ST to 7TH. Every dial has a click at zero.

## Parts and limits

Jacks, dials, faders and switches are the shared panel parts of the C30 parts lists, at the sizes in
[dimensions](../../doc/src/content/docs/architecture/dimensions.mdx). Every second fader of P149 Compact and KEEP of P150
Compact are mounted turned by 180°. Their two track ends are then exchanged on the board, so up is still more. The fader
records in each study.json say which end is which.

Distances come from [geometry.py](../panel-tools/geometry.py): 9 mm radius for a hand on a dial, 5.5 mm on a fader,
4.5 mm on a switch, 5 mm for a plug, 0.1 mm between them. Real plugs lean. Real fingers differ. The screen can reject a
front, and only the paper test can accept one. Widths 7, 11 and 17 HP follow [widths.py](../panel-tools/widths.py).

## Build and check

From the repository root, with the Python packages of the [panels workflow](../../.github/workflows/panels.yml):

```sh
python3 -B -m prototype.D30.build           # write everything
python3 -B -m prototype.D30.build --check   # compare, write nothing
python3 -B -m prototype.D30.test
python3 prototype/shared/check.py --design D30
```

[fronts.py](fronts.py) holds the positions, placed by hand. [playing.py](playing.py) holds the gestures and the reasons
to reject. The rest is generated.
