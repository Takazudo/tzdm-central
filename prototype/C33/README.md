# Timing quantizers, P161 to P165

**On paper only. No board, firmware, hardware test or listening test exists.** Five rules that move time instead of pitch. Core, A and B are separate instruments. A and B each start from Core, so their parts must never be added together.

| Version | Study | Front | Parts | ICs | Used | Parked | Pairs | Part types with open points | Unassigned assembly | +12 V mA | −12 V mA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P161-Core](P161-Core.md) | Grid Pull | 7 | 133 | 8 | 12 | 4 | 6 | 13 | 133 | 34.85 | 5.0 |
| [P161-A](P161-A.md) | Grid Pull | 8 | 138 | 8 | 12 | 4 | 7 | 14 | 138 | 34.85 | 5.0 |
| [P161-B](P161-B.md) | Grid Pull | 9 | 188 | 12 | 22 | 4 | 8 | 16 | 188 | 37.55 | 6.05 |
| [P162-Core](P162-Core.md) | Swung Catch | 8 | 138 | 8 | 13 | 3 | 6 | 13 | 138 | 34.9 | 5.0 |
| [P162-A](P162-A.md) | Swung Catch | 9 | 150 | 8 | 14 | 2 | 7 | 14 | 150 | 34.9 | 5.0 |
| [P162-B](P162-B.md) | Swung Catch | 10 | 149 | 8 | 14 | 2 | 7 | 14 | 149 | 35.05 | 5.0 |
| [P163-Core](P163-Core.md) | Tight Loop | 8 | 141 | 8 | 13 | 3 | 7 | 13 | 141 | 34.85 | 5.0 |
| [P163-A](P163-A.md) | Tight Loop | 9 | 144 | 8 | 13 | 3 | 7 | 14 | 144 | 34.85 | 5.0 |
| [P163-B](P163-B.md) | Tight Loop | 10 | 154 | 8 | 16 | 0 | 7 | 13 | 154 | 37.81 | 5.0 |
| [P164-Core](P164-Core.md) | Ratio Lock | 7 | 136 | 7 | 12 | 2 | 7 | 13 | 136 | 34.0 | 4.0 |
| [P164-A](P164-A.md) | Ratio Lock | 8 | 146 | 7 | 13 | 1 | 7 | 14 | 146 | 34.0 | 4.0 |
| [P164-B](P164-B.md) | Ratio Lock | 9 | 152 | 8 | 14 | 1 | 8 | 15 | 152 | 35.65 | 4.0 |
| [P165-Core](P165-Core.md) | Length Ruler | 7 | 130 | 7 | 12 | 2 | 6 | 13 | 130 | 33.9 | 4.0 |
| [P165-A](P165-A.md) | Length Ruler | 8 | 133 | 7 | 12 | 2 | 6 | 14 | 133 | 33.9 | 4.0 |
| [P165-B](P165-B.md) | Length Ruler | 9 | 148 | 7 | 14 | 0 | 7 | 14 | 148 | 34.05 | 4.0 |

How they differ in the hand:

* **Grid Pull** moves a whole gate and keeps its length. It works on notes.
* **Swung Catch** throws the hit away and fires a new trigger on a swung line. It works on drums.
* **Tight Loop** remembers the hits, so it is the only one that can also play earlier.
* **Ratio Lock** takes no hits. It pulls a free beat into a ratio of the clock.
* **Length Ruler** never touches the start. It rules the end.

[Rules, pseudocode and shared circuit](engineering.md) · [Comparison with real modules](research.md) · [Reference model](rules.py) · [Controls](interfaces.json) · [Circuit digests](digests.json) · [Records](records.json) · [Part plans](recipes.json)

Run from the repository root. Without `--check` the first command writes the files again.

```sh
python3 -B -m prototype.C33.build --check
python3 -B -m prototype.C33.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C33
```
