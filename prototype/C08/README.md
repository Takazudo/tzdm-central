# Five ways to change timbre

Use the option links to compare gestures, operating limits, experiments and parts. These are quantity-one proposals for either panel. Hardware tests are **NOT RUN**. Every option stays on physical hold. Counts across alternatives are audit totals only.

| Option | Front | Fitted | ICs | Used/all | Pairs | Missing code | Other routes | +mA | −mA magnitude | Hot PTC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P036-Core](P036-Core.md) | 9 | 125 | 12 | 26/39 | 5 | 0 | global 3, unresolved 49 | 92.46 | 90.6 | Below 96 mA screen only |
| [P036-A](P036-A.md) | 10 | 142 | 12 | 30/39 | 6 | 0 | global 3, unresolved 51 | 92.46 | 90.6 | Below 96 mA screen only |
| [P036-B](P036-B.md) | 10 | 132 | 12 | 27/39 | 6 | 0 | global 3, unresolved 55 | 92.46 | 90.6 | Below 96 mA screen only |
| [P037-Core](P037-Core.md) | 9 | 153 | 11 | 37/41 | 5 | 0 | global 1, unresolved 57 | 81.06 | 73.25 | Below 96 mA screen only |
| [P037-A](P037-A.md) | 10 | 177 | 13 | 43/49 | 6 | 0 | global 2, unresolved 59 | 95.06 | 87.25 | Below 96 mA screen only |
| [P037-B](P037-B.md) | 10 | 187 | 16 | 44/56 | 6 | 0 | global 1, unresolved 74 | 109.96 | 79.35 | HOLD above 96 mA |
| [P038-Core](P038-Core.md) | 10 | 223 | 18 | 48/63 | 5 | 0 | global 3, hand 1, unresolved 66 | 146.01 | 107.25 | HOLD above 120 and 96 mA |
| [P038-A](P038-A.md) | 11 | 239 | 18 | 52/63 | 6 | 0 | global 3, hand 1, unresolved 68 | 150.21 | 111.45 | HOLD above 120 and 96 mA |
| [P038-B](P038-B.md) | 11 | 246 | 20 | 53/66 | 6 | 0 | global 4, hand 1, unresolved 79 | 152.81 | 113.25 | HOLD above 120 and 96 mA |
| [P039-Core](P039-Core.md) | 9 | 141 | 14 | 40/46 | 4 | 0 | unresolved 54 | 97.89 | 69.45 | HOLD above 96 mA |
| [P039-A](P039-A.md) | 10 | 168 | 16 | 44/54 | 5 | 0 | unresolved 56 | 109.89 | 81.45 | HOLD above 96 mA |
| [P039-B](P039-B.md) | 10 | 161 | 17 | 45/52 | 5 | 0 | unresolved 67 | 92.69 | 63.45 | Below 96 mA screen only |
| [P040-Core](P040-Core.md) | 9 | 146 | 10 | 31/37 | 6 | 0 | global 1, unresolved 58 | 78.14 | 67.35 | Below 96 mA screen only |
| [P040-A](P040-A.md) | 10 | 190 | 15 | 45/54 | 6 | 0 | global 1, unresolved 62 | 112.24 | 79.45 | HOLD above 96 mA |
| [P040-B](P040-B.md) | 11 | 167 | 13 | 36/49 | 6 | 0 | global 1, unresolved 65 | 100.34 | 89.55 | HOLD above 96 mA |

[Engineering decisions and source review](engineering.md) · [Panel handoff](interfaces.json) · [Independent needs plans](recipes.json) · [Expanded circuits](records.json) · [Local candidate evidence](components.json)

The panel handoff retains every original key and legend. Edit the authored control definitions in paths.py and regenerate after review. No added indicators or trims. Keep the two versions of each front electrically identical. A and B each start from Core. The two choices of panel are independent of the circuit changes.

Run `python3 -B prototype/C08/build.py` to regenerate, or add `--check` for a byte comparison. Run `python3 -B prototype/C08/test.py` for arithmetic and failure probes. Validate with `python3 prototype/circuit-tools/test.py` and `python3 prototype/shared/check.py --circuit C08`. The latter checks only these 15 records.
