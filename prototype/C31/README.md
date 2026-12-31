# Five chord quantizers

Five ways to make notes belong together. All of them take 1 V/oct and give 1 V/oct, and all have ROOT and a MINOR/MAJOR switch. They differ in what the hand does:

| Study | One sentence |
| --- | --- |
| P151 Open Triad | One note becomes a chord, and the fader opens it octave by octave |
| P152 Chord Magnet | A free melody is pulled towards a chord, as strictly as the fader says |
| P153 Short Steps | Chords change with the smallest movement of each voice |
| P154 Parallel Degrees | One melody moves three voices, each at its own scale distance |
| P155 Sweet Second | Two free melodies meet only at intervals that the fader allows |

Core, A and B are three separate instruments. A and B are both built from Core. Compact and Play fronts use the same parts.

**Physical hold. Hardware tests NOT RUN.** The two rail columns are estimates in mA. "Open" counts parts with an open question beyond assembly, "Route" counts parts without a confirmed assembly route.

| Version | Name | Front | Fitted | ICs | Used | Parked | Pairs | Open | Route | +12 V | −12 V |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P151-Core](P151-Core.md) | Open Triad | 8 | 194 | 13 | 23 | 12 | 9 | 17 | 194 | 80.23 | 41 |
| [P151-A](P151-A.md) | Open Triad | 9 | 205 | 13 | 26 | 9 | 10 | 17 | 205 | 80.23 | 41 |
| [P151-B](P151-B.md) | Open Triad | 9 | 205 | 13 | 25 | 10 | 9 | 17 | 205 | 80.23 | 41 |
| [P152-Core](P152-Core.md) | Chord Magnet | 8 | 177 | 11 | 21 | 11 | 8 | 17 | 177 | 69.1 | 41 |
| [P152-A](P152-A.md) | Chord Magnet | 9 | 198 | 13 | 23 | 12 | 10 | 17 | 198 | 80.23 | 41 |
| [P152-B](P152-B.md) | Chord Magnet | 9 | 186 | 11 | 24 | 8 | 8 | 17 | 186 | 69.1 | 41 |
| [P153-Core](P153-Core.md) | Short Steps | 9 | 203 | 13 | 25 | 10 | 10 | 17 | 203 | 80.23 | 41 |
| [P153-A](P153-A.md) | Short Steps | 10 | 211 | 13 | 26 | 9 | 10 | 17 | 211 | 81.36 | 41 |
| [P153-B](P153-B.md) | Short Steps | 10 | 208 | 13 | 26 | 9 | 10 | 17 | 208 | 80.29 | 41 |
| [P154-Core](P154-Core.md) | Parallel Degrees | 10 | 198 | 12 | 27 | 9 | 9 | 17 | 198 | 80.97 | 47 |
| [P154-A](P154-A.md) | Parallel Degrees | 11 | 219 | 14 | 29 | 10 | 11 | 17 | 219 | 92.1 | 47 |
| [P154-B](P154-B.md) | Parallel Degrees | 12 | 216 | 12 | 32 | 8 | 9 | 17 | 216 | 80.97 | 47 |
| [P155-Core](P155-Core.md) | Sweet Second | 8 | 177 | 11 | 21 | 11 | 8 | 17 | 177 | 69.1 | 41 |
| [P155-A](P155-A.md) | Sweet Second | 9 | 180 | 11 | 21 | 11 | 8 | 17 | 180 | 69.1 | 41 |
| [P155-B](P155-B.md) | Sweet Second | 9 | 188 | 11 | 23 | 9 | 8 | 17 | 188 | 69.1 | 41 |

[Engineering notes](engineering.md) · [Real quantizers compared](research.md) · [Controls](interfaces.json) · [Records](records.json) · [Recipe plans](recipes.json) · [Digests](digests.json)

[notes.py](notes.py) is the note choice, [frames.py](frames.py) its timing. Both are reference models for later firmware, which does not exist. [test.py](test.py) runs them against the cases in the version pages. [figures.py](figures.py) calculates the numbers from the same model.

```sh
python3 -B -m prototype.C31.build --check
python3 -B -m prototype.C31.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C31
```

Run the first command without `--check` to write the files again.
