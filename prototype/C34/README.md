# Level and filter quantizers

Five instruments that cut something continuous into steps: a voltage, a pitch, a row of gates, a loudness and a filter. Every row below is one instrument on its own. A and B each start from Core. Compact and Play use the same parts.

**Physical work is on hold. Hardware tests are NOT RUN.** The rail figures are calculated, in mA.

| Version | Name | Controls | Fitted | Chips | Sections used | Parked | Board links | MPN with questions | Assembly open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P166-Core](P166-Core.md) | Rounded Stairs | 7 | 176 | 12 | 18 | 11 | 6 | 14 | 176 | 76.81 | 33.3 |
| [P166-A](P166-A.md) | Rounded Stairs | 8 | 195 | 13 | 19 | 12 | 9 | 14 | 195 | 77.81 | 33.3 |
| [P166-B](P166-B.md) | Rounded Stairs | 8 | 186 | 12 | 20 | 9 | 7 | 14 | 186 | 76.81 | 33.3 |
| [P167-Core](P167-Core.md) | Fuzzy Note | 8 | 204 | 13 | 20 | 8 | 12 | 16 | 204 | 74.18 | 32.0 |
| [P167-A](P167-A.md) | Fuzzy Note | 9 | 214 | 13 | 21 | 7 | 12 | 16 | 214 | 74.18 | 32.0 |
| [P167-B](P167-B.md) | Fuzzy Note | 9 | 207 | 13 | 20 | 8 | 12 | 16 | 207 | 74.18 | 32.0 |
| [P168-Core](P168-Core.md) | Rung Gates | 10 | 121 | 13 | 29 | 5 | 6 | 9 | 121 | 63.87 | 38.0 |
| [P168-A](P168-A.md) | Rung Gates | 11 | 144 | 19 | 50 | 6 | 8 | 10 | 144 | 65.95 | 38.0 |
| [P168-B](P168-B.md) | Rung Gates | 11 | 140 | 16 | 37 | 11 | 8 | 9 | 140 | 64.87 | 38.0 |
| [P169-Core](P169-Core.md) | Decibel Steps | 7 | 174 | 12 | 19 | 10 | 7 | 15 | 174 | 80.7 | 40.0 |
| [P169-A](P169-A.md) | Decibel Steps | 8 | 192 | 13 | 20 | 11 | 9 | 16 | 192 | 82.24 | 40.0 |
| [P169-B](P169-B.md) | Decibel Steps | 8 | 193 | 13 | 20 | 11 | 10 | 15 | 193 | 81.7 | 40.0 |
| [P170-Core](P170-Core.md) | Scale Sweep | 8 | 198 | 11 | 25 | 5 | 8 | 17 | 198 | 79.03 | 46.0 |
| [P170-A](P170-A.md) | Scale Sweep | 9 | 226 | 14 | 28 | 9 | 10 | 17 | 226 | 89.08 | 46.05 |
| [P170-B](P170-B.md) | Scale Sweep | 10 | 223 | 14 | 29 | 8 | 10 | 17 | 223 | 95.64 | 52.0 |

[How each study works](engineering.md) · [Real modules](research.md) · [Controls](interfaces.json) · [Records](records.json) · [Part requests](recipes.json) · [Record digests](digests.json)

`rules.py` holds the decision rules as short Python. `test.py` runs them against edges, ties, noise and start-up. Nothing in this folder is firmware.

Run from the repository root. Leave out `--check` to write the files again.

```sh
python3 -B -m prototype.C34.build --check
python3 -B -m prototype.C34.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C34
```
