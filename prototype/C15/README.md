# Chance and chaos

Choose where uncertainty enters the patch. Tune a wandering pitch, redirect rejected notes, share the motion of two voices, explore a continuous orbit or let a noisy threshold switch a shade. The links follow a playing event through its controls and state changes to the proposed parts.

**Physical hold. Hardware tests NOT RUN.** Each row is one complete proposal with identical electrical content for Compact and Play. A and B independently modify Core. Read [design and sourcing limits](engineering.md) and [numerical checks](review.md) with every row. A rail estimate above 96 mA fails the conservative hot screen.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 mA | −12 mA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P071-Core](P071-Core.md) | Returning Drift | 7 | 155 | 18 | 41 | 15 | 7 | 128 | 10 | 76.944 | 55.984 |
| [P071-A](P071-A.md) | Returning Drift | 8 | 164 | 18 | 43 | 13 | 8 | 134 | 10 | 76.944 | 55.984 |
| [P071-B](P071-B.md) | Returning Drift | 8 | 211 | 26 | 70 | 10 | 8 | 179 | 10 | 84.684 | 59.254 |
| [P072-Core](P072-Core.md) | Selective Redraw | 8 | 222 | 34 | 93 | 12 | 10 | 186 | 9 | 82.704 | 60.124 |
| [P072-A](P072-A.md) | Selective Redraw | 9 | 244 | 38 | 109 | 12 | 10 | 207 | 9 | 89.358 | 66.238 |
| [P072-B](P072-B.md) | Selective Redraw | 10 | 238 | 36 | 100 | 13 | 11 | 194 | 10 | 84.384 | 60.124 |
| [P073-Core](P073-Core.md) | Shared Weather | 7 | 220 | 32 | 80 | 13 | 8 | 191 | 9 | 86.904 | 64.864 |
| [P073-A](P073-A.md) | Shared Weather | 8 | 227 | 32 | 81 | 12 | 9 | 195 | 9 | 86.904 | 64.864 |
| [P073-B](P073-B.md) | Shared Weather | 8 | 280 | 44 | 122 | 11 | 9 | 246 | 9 | 92.664 | 67.234 |
| [P074-Core](P074-Core.md) | Three-state Orbit | 9 | 276 | 28 | 79 | 12 | 9 | 240 | 8 | 86.954 | 67.754 |
| [P074-A](P074-A.md) | Three-state Orbit | 11 | 305 | 33 | 89 | 16 | 11 | 259 | 8 | 94.558 | 74.818 |
| [P074-B](P074-B.md) | Three-state Orbit | 10 | 284 | 29 | 83 | 12 | 9 | 242 | 8 | 88.094 | 67.754 |
| [P075-Core](P075-Core.md) | Restless Latch | 8 | 204 | 30 | 87 | 9 | 8 | 175 | 8 | 71.094 | 46.804 |
| [P075-A](P075-A.md) | Restless Latch | 10 | 218 | 32 | 91 | 13 | 9 | 178 | 8 | 83.614 | 54.704 |
| [P075-B](P075-B.md) | Restless Latch | 9 | 217 | 32 | 91 | 10 | 8 | 184 | 8 | 83.158 | 58.868 |

Fitted includes each installed source and its separate socket. Pairs count board connectors. Open counts distinct part numbers flagged for manufacturer or suffix evidence. All assembly routes remain open. See each line for other limits and exact recovery actions.

[Editable panel handoff](interfaces.json) · [Standalone populations](records.json) · [Independent obligations](recipes.json)

Edit control copy in front.py, operating conditions in studies.py and electrical functions in cells.py and engines.py. From the repository root run the following commands, omitting `--check` to regenerate this directory.

```sh
python3 -B -m prototype.C15.build --check
python3 -B -m prototype.C15.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C15
```
