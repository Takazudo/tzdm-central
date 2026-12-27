# Delay and ambience · five ways to play a tail

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

| Study | Name | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P091-Core](P091-Core.md) | Echo Relay | 12 | 274 | 19 | 49 | 12 | 8 | 13 | 274 | 90.88 | 33 |
| [P091-A](P091-A.md) | Echo Relay | 13 | 289 | 21 | 53 | 14 | 9 | 14 | 289 | 93.02 | 34 |
| [P091-B](P091-B.md) | Echo Relay | 13 | 293 | 20 | 54 | 11 | 8 | 13 | 293 | 91.88 | 34 |
| [P092-Core](P092-Core.md) | Spring Brake | 12 | 181 | 17 | 37 | 16 | 9 | 14 | 181 | 88.59 | 67 |
| [P092-A](P092-A.md) | Spring Brake | 13 | 195 | 17 | 41 | 12 | 9 | 14 | 195 | 89.73 | 67 |
| [P092-B](P092-B.md) | Spring Brake | 13 | 185 | 17 | 39 | 14 | 10 | 14 | 185 | 88.59 | 67 |
| [P093-Core](P093-Core.md) | Hiss Freeze | 11 | 221 | 14 | 27 | 12 | 8 | 17 | 221 | 91.46 | 31 |
| [P093-A](P093-A.md) | Hiss Freeze | 12 | 227 | 14 | 28 | 11 | 8 | 17 | 227 | 91.46 | 31 |
| [P093-B](P093-B.md) | Hiss Freeze | 12 | 229 | 15 | 29 | 14 | 8 | 17 | 229 | 92.46 | 32 |
| [P094-Core](P094-Core.md) | Moving Null | 10 | 200 | 13 | 23 | 14 | 8 | 16 | 200 | 88.46 | 28 |
| [P094-A](P094-A.md) | Moving Null | 11 | 207 | 13 | 25 | 12 | 8 | 16 | 207 | 91.4 | 28 |
| [P094-B](P094-B.md) | Moving Null | 11 | 209 | 13 | 24 | 13 | 8 | 16 | 209 | 88.46 | 28 |
| [P095-Core](P095-Core.md) | Afterimage Reverb | 11 | 209 | 14 | 29 | 12 | 7 | 15 | 209 | 89.52 | 29 |
| [P095-A](P095-A.md) | Afterimage Reverb | 12 | 222 | 15 | 30 | 13 | 8 | 15 | 222 | 90.52 | 30 |
| [P095-B](P095-B.md) | Afterimage Reverb | 12 | 227 | 15 | 34 | 11 | 8 | 15 | 227 | 90.52 | 30 |

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C19.build --check
python3 -B -m prototype.C19.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C19
```
