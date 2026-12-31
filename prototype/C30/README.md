# Scale quantizers

Five ways to put a melody on notes. **Physical hold. Hardware and listening tests NOT RUN.**

| Study | What the hand does |
| --- | --- |
| P146 Two Scale Fade | One fader hands the notes of scale A over to scale B, one at a time |
| P147 Heard Scale | A played line teaches the scale, and old notes are forgotten |
| P148 Bent Degrees | Five or seven click knobs bend single degrees, one fader blends the bends in |
| P149 Wide Notes | Five faders set how much of the octave each note catches |
| P150 Vibrato Keeper | The slow melody is corrected, the vibrato rides on top |

Each version is a complete module of its own. A and B both start from Core. Never add their quantities.

| Version | Study | Front parts | All parts | ICs | Sections used | Parked | Connector pairs | Part types with open questions | Parts without assembly source | +12 V mA | −12 V mA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P146-Core](P146-Core.md) | Two Scale Fade | 8 | 153 | 10 | 17 | 9 | 5 | 14 | 153 | 63.07 | 31.1 |
| [P146-A](P146-A.md) | Two Scale Fade | 9 | 168 | 11 | 18 | 10 | 7 | 14 | 168 | 64.07 | 32.1 |
| [P146-B](P146-B.md) | Two Scale Fade | 9 | 157 | 10 | 19 | 7 | 5 | 14 | 157 | 63.07 | 31.1 |
| [P147-Core](P147-Core.md) | Heard Scale | 8 | 170 | 10 | 20 | 4 | 6 | 14 | 170 | 58.07 | 26.1 |
| [P147-A](P147-A.md) | Heard Scale | 9 | 178 | 11 | 21 | 5 | 6 | 14 | 178 | 59.07 | 27.1 |
| [P147-B](P147-B.md) | Heard Scale | 9 | 175 | 10 | 21 | 3 | 7 | 14 | 175 | 58.07 | 26.1 |
| [P148-Core](P148-Core.md) | Bent Degrees | 10 | 153 | 10 | 21 | 5 | 6 | 14 | 153 | 59.05 | 25.2 |
| [P148-A](P148-A.md) | Bent Degrees | 11 | 163 | 10 | 22 | 4 | 6 | 14 | 163 | 59.05 | 25.2 |
| [P148-B](P148-B.md) | Bent Degrees | 13 | 166 | 10 | 23 | 3 | 9 | 15 | 166 | 59.8 | 25.2 |
| [P149-Core](P149-Core.md) | Wide Notes | 10 | 179 | 11 | 20 | 7 | 8 | 15 | 179 | 70.01 | 31.1 |
| [P149-A](P149-A.md) | Wide Notes | 11 | 187 | 11 | 21 | 6 | 8 | 16 | 187 | 70.01 | 31.1 |
| [P149-B](P149-B.md) | Wide Notes | 12 | 190 | 11 | 23 | 4 | 8 | 15 | 190 | 70.01 | 31.1 |
| [P150-Core](P150-Core.md) | Vibrato Keeper | 8 | 169 | 10 | 19 | 4 | 7 | 15 | 169 | 58.81 | 25.1 |
| [P150-A](P150-A.md) | Vibrato Keeper | 9 | 182 | 11 | 20 | 7 | 7 | 16 | 182 | 64.81 | 31.1 |
| [P150-B](P150-B.md) | Vibrato Keeper | 9 | 172 | 10 | 19 | 4 | 7 | 15 | 172 | 58.81 | 25.1 |

[Design notes](engineering.md) · [Other quantizers](research.md) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

The files [notes.py](notes.py) and [sums.py](sums.py) hold the note decisions and the arithmetic as plain Python. They are desk models, not firmware. Run from the repository root:

```sh
python3 -B -m prototype.C30.build --check
python3 -B -m prototype.C30.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C30
```

Leave out `--check` to write the files again.
