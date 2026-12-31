# Scale quantizers · thirty proposed fronts

**Physical work is on hold. Paper, printing, fitting, hands, listening and hardware tests NOT RUN.** Each link shows both fronts of a version with the bare view, the cuts, the view with all cables, a sheet to print, all positions and the narrower trials. The numbers are Compact / Play in HP.

| Study | Core | A | B |
| --- | --- | --- | --- |
| Twelve Doors · P141 | [6 / 15](P141-Core/) | [6 / 15](P141-A/) | [7 / 15](P141-B/) |
| Thinning Scale · P142 | [6 / 10](P142-Core/) | [6 / 10](P142-A/) | [6 / 12](P142-B/) |
| Leaning Snap · P143 | [6 / 12](P143-Core/) | [6 / 12](P143-A/) | [7 / 12](P143-B/) |
| Patient Note · P144 | [6 / 12](P144-Core/) | [6 / 12](P144-A/) | [6 / 12](P144-B/) |
| Octave Tiles · P145 | [6 / 12](P145-Core/) | [6 / 12](P145-A/) | [6 / 12](P145-B/) |

What I saw in every image is in the [review](review.md).

## How the hands work

* **P141.** Twelve levers are the whole instrument. Compact stands the octave upright like the piano roll of a sequencer, with low notes at the bottom. Play lays it down like a keyboard. ON is always up.
* **P142.** The number beside the SPARSE fader is the number of notes that are left. Higher means fewer.
* **P143.** Compact puts HYST above LEAN for one hand. Play puts it to the right for the other hand.
* **P144.** Compact holds DWELL and WIDTH 15.5 mm apart for thumb and finger. Play places them 45 mm apart, one for each hand.
* **P145.** The numbers around DIV are the steps in one octave. The short lines are the steps between them.

## Why twelve levers fit in 6 HP

One lever moves ±3.2 mm and a finger needs 4.5 mm around it. Two levers above each other therefore need 15.5 mm, and two levers side by side need 9.1 mm.

| Way to place them | Result |
| --- | --- |
| One column of twelve | 11 × 15.5 = 170.5 mm. The panel is 128.5 mm high |
| Two columns, 7 white and 5 black keys | 6 × 15.5 = 93 mm high. Leaves room for the title and the screws |
| Two columns and the jacks beside them | 4.55 + 9.1 + 9.6 + 5.05 = 28.3 mm, so 5 HP (25 mm) is too narrow and 6 HP (30 mm) fits |
| 5 HP with the columns pushed together | Tried by hand. Fails, the grips overlap. See the trials of [P141-Core](P141-Core/) |
| Keyboard, white keys in one row | 6 × 9.1 + 9.1 = 63.7 mm, so 13 HP is the limit. Play uses 11.1 mm steps and 15 HP |

P141-B needs 7 HP because the SHIFT knob does not fit beside the black keys at 6 HP.

Below 6 HP the slots of the panel generator no longer reach the holes of a threaded strip. So every 5 HP trial also fails for that reason.

## Limits of these drawings

* Zone numbers show where the zones should be. End stops, pointer and borders of real parts are not measured.
* The checks use a straight hanging cable of 4 mm. A stiff cable can lean on a hand or a name. No control name lies under a straight cable. The module name at the foot is partly covered, and each comparison gives the percentage.
* A finger on the fader covers its name at the lower end. Read it first.
* Finger radii are 4.5 mm on a lever, 5.5 mm on a fader and 9 mm around a knob. Larger hands need Play.
* All sizes of parts come from the shared [panel tools](../panel-tools/README.md) and the part records that they name.

## Reproduce

```sh
python3 -B -m prototype.D29.build
python3 -B -m prototype.D29.test
python3 prototype/shared/check.py --design D29
```

`fronts.py` holds the positions, which were set by hand. `playing.py` holds the moves and the tests that would reject a front. Everything else is generated. A changed circuit in [C29](../C29/README.md) stops the build until somebody has looked at the fronts again.
