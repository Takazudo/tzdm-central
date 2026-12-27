# Gestures and pitch

Play a speed accent, split two voices, scan a chord, erase a modulation or turn a melody around. Each link compares the response, state, circuit and parts for one instrument. A and B each start from Core. Compact and Play share one population.

**Physical hold · tests NOT RUN.** [Engineering decisions and candidate evidence](engineering.md) apply to every version. Each row counts a single proposed assembly. Pairs count two-ended links. Open counts distinct MPNs with unresolved primary evidence, suffix or terminal checks. Every group needs process confirmation. Rail allowances in mA exclude faults and inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P061-Core](P061-Core.md) | Fader Velocity | 7 | 131 | 10 | 30 | 7 | 8 | 100 | 6 | 71.604 | 68.88 |
| [P061-A](P061-A.md) | Fader Velocity | 9 | 196 | 19 | 54 | 10 | 11 | 153 | 8 | 92.104 | 74.98 |
| [P061-B](P061-B.md) | Fader Velocity | 9 | 178 | 16 | 47 | 9 | 10 | 138 | 6 | 89.968 | 74.98 |
| [P062-Core](P062-Core.md) | Two-finger Spread | 7 | 116 | 10 | 23 | 9 | 7 | 86 | 7 | 70.544 | 55.62 |
| [P062-A](P062-A.md) | Two-finger Spread | 8 | 120 | 10 | 24 | 8 | 7 | 90 | 8 | 70.544 | 55.62 |
| [P062-B](P062-B.md) | Two-finger Spread | 9 | 136 | 11 | 28 | 8 | 8 | 100 | 7 | 77.804 | 62.88 |
| [P063-Core](P063-Core.md) | Four-zone Sweep | 9 | 181 | 11 | 36 | 5 | 10 | 142 | 7 | 77.604 | 74.88 |
| [P063-A](P063-A.md) | Four-zone Sweep | 10 | 195 | 12 | 39 | 6 | 10 | 156 | 8 | 83.604 | 80.88 |
| [P063-B](P063-B.md) | Four-zone Sweep | 13 | 192 | 12 | 40 | 5 | 8 | 157 | 7 | 92.844 | 90.12 |
| [P064-Core](P064-Core.md) | Signed Interaction | 8 | 105 | 9 | 23 | 7 | 8 | 76 | 7 | 63.924 | 61.83 |
| [P064-A](P064-A.md) | Signed Interaction | 9 | 113 | 9 | 24 | 6 | 10 | 80 | 8 | 63.924 | 61.83 |
| [P064-B](P064-B.md) | Signed Interaction | 9 | 118 | 10 | 26 | 8 | 8 | 89 | 7 | 72.864 | 70.14 |
| [P065-Core](P065-Core.md) | Pitch Mirror | 7 | 93 | 7 | 17 | 8 | 6 | 69 | 7 | 50.664 | 48.57 |
| [P065-A](P065-A.md) | Pitch Mirror | 8 | 127 | 12 | 27 | 11 | 8 | 96 | 8 | 62.964 | 48.67 |
| [P065-B](P065-B.md) | Pitch Mirror | 8 | 111 | 7 | 19 | 6 | 6 | 87 | 8 | 50.664 | 48.57 |

The [panel manifest](interfaces.json) keeps each editable label, action, signal range, normal, priority and order code. The [plans](recipes.json) assign individual obligations before the [JSON rollup](records.json). In the expanded CSV each row represents one instance. Group totals repeat.

From the repository root, omit `--check` on the first command to regenerate the C13 files.

```sh
python3 -B -m prototype.C13.build --check
python3 -B -m prototype.C13.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C13
```
