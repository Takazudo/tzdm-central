# Pitch, contours and shared modulation

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

| Study | Name | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P066-Core](P066-Core.md) | Octave Corral | 6 | 189 | 19 | 49 | 15 | 6 | 9 | 189 | 72.85 | 53.2 |
| [P066-A](P066-A.md) | Octave Corral | 7 | 205 | 24 | 66 | 18 | 7 | 10 | 205 | 73.39 | 53.2 |
| [P066-B](P066-B.md) | Octave Corral | 7 | 237 | 34 | 109 | 13 | 6 | 9 | 237 | 72.85 | 53.2 |
| [P067-Core](P067-Core.md) | Elastic Unison | 7 | 134 | 15 | 40 | 12 | 8 | 9 | 134 | 64.76 | 47.05 |
| [P067-A](P067-A.md) | Elastic Unison | 8 | 164 | 17 | 47 | 13 | 9 | 10 | 164 | 71.3 | 53.05 |
| [P067-B](P067-B.md) | Elastic Unison | 8 | 150 | 16 | 46 | 8 | 9 | 11 | 150 | 66.89 | 47.05 |
| [P068-Core](P068-Core.md) | Bend Table | 9 | 194 | 15 | 45 | 7 | 10 | 9 | 194 | 56.29 | 32.0 |
| [P068-A](P068-A.md) | Bend Table | 10 | 220 | 18 | 54 | 10 | 11 | 9 | 220 | 60.82 | 33.05 |
| [P068-B](P068-B.md) | Bend Table | 10 | 219 | 19 | 54 | 12 | 11 | 11 | 219 | 58.47 | 32.05 |
| [P069-Core](P069-Core.md) | Interval Magnet | 8 | 201 | 13 | 25 | 10 | 7 | 17 | 201 | 74.33 | 41.05 |
| [P069-A](P069-A.md) | Interval Magnet | 9 | 222 | 15 | 27 | 11 | 8 | 17 | 222 | 86.0 | 41.05 |
| [P069-B](P069-B.md) | Interval Magnet | 9 | 208 | 13 | 27 | 8 | 7 | 17 | 208 | 77.27 | 41.05 |
| [P070-Core](P070-Core.md) | Motion Budget | 12 | 203 | 15 | 46 | 6 | 11 | 10 | 203 | 67.04 | 44.0 |
| [P070-A](P070-A.md) | Motion Budget | 13 | 229 | 19 | 52 | 16 | 12 | 11 | 229 | 68.63 | 45.05 |
| [P070-B](P070-B.md) | Motion Budget | 14 | 244 | 19 | 56 | 9 | 11 | 11 | 244 | 82.29 | 58.0 |

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `surface.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C14.build --check
python3 -B -m prototype.C14.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C14
```
