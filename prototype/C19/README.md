# Delay and ambience · five ways to play a tail

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

| Study | Name | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P091-Core](P091-Core.md) | Echo Relay | 12 | 266 | 19 | 49 | 12 | 8 | 13 | 266 | 92.74 | 33 |
| [P091-A](P091-A.md) | Echo Relay | 13 | 281 | 21 | 53 | 14 | 9 | 14 | 281 | 94.88 | 34 |
| [P091-B](P091-B.md) | Echo Relay | 13 | 285 | 20 | 54 | 11 | 8 | 13 | 285 | 93.74 | 34 |
| [P092-Core](P092-Core.md) | Spring Brake | 12 | 192 | 18 | 39 | 18 | 9 | 14 | 192 | 91.59 | 70 |
| [P092-A](P092-A.md) | Spring Brake | 13 | 206 | 18 | 43 | 14 | 9 | 14 | 206 | 92.73 | 70 |
| [P092-B](P092-B.md) | Spring Brake | 13 | 196 | 18 | 41 | 16 | 10 | 14 | 196 | 91.59 | 70 |
| [P093-Core](P093-Core.md) | Hiss Freeze | 11 | 222 | 14 | 27 | 12 | 8 | 17 | 222 | 94.2 | 31 |
| [P093-A](P093-A.md) | Hiss Freeze | 12 | 228 | 14 | 28 | 11 | 8 | 17 | 228 | 94.2 | 31 |
| [P093-B](P093-B.md) | Hiss Freeze | 12 | 230 | 15 | 29 | 14 | 8 | 17 | 230 | 95.2 | 32 |
| [P094-Core](P094-Core.md) | Moving Null | 10 | 201 | 13 | 23 | 14 | 8 | 16 | 201 | 91.2 | 28 |
| [P094-A](P094-A.md) | Moving Null | 11 | 208 | 13 | 25 | 12 | 8 | 16 | 208 | 94.14 | 28 |
| [P094-B](P094-B.md) | Moving Null | 11 | 210 | 13 | 24 | 13 | 8 | 16 | 210 | 91.2 | 28 |
| [P095-Core](P095-Core.md) | Afterimage Reverb | 11 | 210 | 14 | 29 | 12 | 7 | 15 | 210 | 92.26 | 29 |
| [P095-A](P095-A.md) | Afterimage Reverb | 12 | 223 | 15 | 30 | 13 | 8 | 15 | 223 | 93.26 | 30 |
| [P095-B](P095-B.md) | Afterimage Reverb | 12 | 228 | 15 | 34 | 11 | 8 | 15 | 228 | 93.26 | 30 |

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C19.build --check
python3 -B -m prototype.C19.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C19
```
