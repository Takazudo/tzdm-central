# D31 · Thirty fronts for the chord quantizers P151 to P155

**Proposal on hold. Paper fit, real hands, printing and hardware tests NOT RUN.**

Two fronts for each of the 15 [C31](../C31/README.md) versions. Both carry the same parts. Compact is the smaller case and is selected everywhere. Play moves the parts so that the main gesture gets its own space.

Widths in HP, Compact / Play:

| Study | Core | A | B | The hand on Play |
| --- | --- | --- | --- | --- |
| P151 | [6 / 10](P151-Core/) | [6 / 10](P151-A/) | [6 / 10](P151-B/) | Left hand on SPREAD, right hand on ROOT |
| P152 | [6 / 10](P152-Core/) | [6 / 10](P152-A/) | [6 / 10](P152-B/) | Right hand rides STRICT, cables come from the left and the bottom |
| P153 | [6 / 10](P153-Core/) | [6 / 10](P153-A/) | [6 / 10](P153-B/) | Hand between two curtains of cables, voices in the order of their pitch |
| P154 | [8 / 12](P154-Core/) | [9 / 12](P154-A/) | [9 / 12](P154-B/) | Three fingers on three faders, each output below its finger |
| P155 | [6 / 10](P155-Core/) | [6 / 10](P155-A/) | [6 / 10](P155-B/) | SWEET between the two melodies |

Each version page has the gesture, a try that can reject the front, the positions, the tightest places and the narrower trials. [review.md](review.md) says what the images show.

## Rules on every front of this group

- **ROOT** has twelve zones with the note names from C to B. The five sharps are ticks.
- **MINOR** is up for minor and down for major. The name and the upper state are the same word because the control ID gives the name. It reads twice, but both states are printed.
- **Zone numbers** stand right of a fader and are part of the instrument: SPREAD counts voices moved up an octave, ADD counts scale steps, SWEET names the narrowest interval that still passes.
- **STRICT and REACH** have no marks. STRICT changes prices and not zones. REACH is a limit in semitones that the ear judges by the size of the jump.
- The red lamp of a fader gets brighter as the fader goes up. It is not a readout of the zone.
- Compact puts all cables on one line at the left edge, except P154-Core. No cable hangs over a control name on any front. On most Play fronts cables hide a part of the module name at the bottom. The pages say how much.

The zone marks are provisional. Their angle and height assume a linear part and the end values of the data sheet, not a measured one.

## Parts on the front

| Function | Part | Record |
| --- | --- | --- |
| Fader with red lamp | Bourns PTL30-10R0-103B2 · C17590043 | [Owner record](../../.claude/skills/component-bourns-ptl30-10r0-103b2/facts.json) |
| Dial | Bourns PTV09A-4025F-B104 · C5830005 | [Owner record](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) |
| Switch | Dailywell 2MS1T1B1M2QES-5 · C908280 | [Owner record](../../.claude/skills/component-dailywell-2ms-toggles/facts.json) |
| Jack | HOAUC HYCW-PJ301CM-146B · C56407603 | [Owner record](../../.claude/skills/component-hoauc-hycw-pj301cm-146b/facts.json) |

## Build and check

Needs `panels/requirements.txt`.

```sh
python3 -B -m prototype.D31.build           # draw again
python3 -B -m prototype.D31.build --check   # compare with the files
python3 -B -m prototype.D31.test            # read the files back
python3 prototype/shared/check.py --design D31
```

The build stops if C31 changed after its digests were written.
