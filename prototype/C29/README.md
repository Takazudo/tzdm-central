# Pitch quantizers P141 to P145

Five ways to choose a note. Each version is one instrument, for either of its two fronts. A and B each start from Core.

**Proposals only. Physical work is on hold and hardware tests are NOT RUN.**

| Version | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P141-Core](P141-Core.md) | Twelve Doors | 15 | 167 | 8 | 13 | 1 | 10 | 14 | 167 | 31.73 | 13.4 |
| [P141-A](P141-A.md) | Twelve Doors | 16 | 180 | 9 | 14 | 2 | 11 | 15 | 180 | 33.07 | 13.4 |
| [P141-B](P141-B.md) | Twelve Doors | 17 | 195 | 10 | 16 | 6 | 11 | 15 | 195 | 43.83 | 25.0 |
| [P142-Core](P142-Core.md) | Thinning Scale | 6 | 148 | 9 | 16 | 2 | 6 | 16 | 148 | 38.51 | 18.6 |
| [P142-A](P142-A.md) | Thinning Scale | 7 | 155 | 9 | 16 | 2 | 8 | 17 | 155 | 38.68 | 18.6 |
| [P142-B](P142-B.md) | Thinning Scale | 8 | 169 | 10 | 20 | 2 | 7 | 16 | 169 | 46.16 | 26.0 |
| [P143-Core](P143-Core.md) | Leaning Snap | 8 | 155 | 9 | 17 | 1 | 8 | 17 | 155 | 39.74 | 19.6 |
| [P143-A](P143-A.md) | Leaning Snap | 9 | 167 | 9 | 18 | 0 | 9 | 17 | 167 | 39.99 | 19.6 |
| [P143-B](P143-B.md) | Leaning Snap | 9 | 162 | 9 | 18 | 0 | 9 | 17 | 162 | 40.05 | 19.6 |
| [P144-Core](P144-Core.md) | Patient Note | 7 | 152 | 9 | 16 | 2 | 8 | 17 | 152 | 41.54 | 18.6 |
| [P144-A](P144-A.md) | Patient Note | 9 | 168 | 10 | 18 | 2 | 8 | 17 | 168 | 43.89 | 19.6 |
| [P144-B](P144-B.md) | Patient Note | 8 | 164 | 9 | 17 | 1 | 9 | 17 | 164 | 41.79 | 18.6 |
| [P145-Core](P145-Core.md) | Octave Tiles | 7 | 163 | 10 | 18 | 4 | 7 | 16 | 163 | 45.16 | 25.0 |
| [P145-A](P145-A.md) | Octave Tiles | 8 | 170 | 10 | 18 | 4 | 9 | 17 | 170 | 45.33 | 25.0 |
| [P145-B](P145-B.md) | Octave Tiles | 8 | 173 | 10 | 20 | 2 | 7 | 16 | 173 | 46.16 | 26.0 |

Fitted, IC, Used, Parked and Pairs count parts, packages, IC sections and connector pairs. Open counts part numbers with an open question besides assembly. Route counts parts without an assembly route. +12 and −12 are estimates in mA.

| Read | For |
| --- | --- |
| [Engineering notes](engineering.md) | The common pitch path, both error budgets, the five decisions as pseudocode, calibration, rejected ideas |
| [Research](research.md) | Five real quantizers from their makers' pages, and what differs here |
| [decide.py](decide.py) | The note decisions as a small offline model |
| [studies.py](studies.py) · [hardware.py](hardware.py) | Texts and circuit that everything else is made from |
| [records.json](records.json) · [recipes.json](recipes.json) · [interfaces.json](interfaces.json) · [digests.json](digests.json) | Generated data |

Do not edit the generated files. Change the Python files, then run from the repository root:

```sh
python3 -B -m prototype.C29.build
python3 -B -m prototype.C29.build --check
python3 -B -m prototype.C29.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C29
```
