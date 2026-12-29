# Timbre · five ways to reshape a sound

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

| Study | Name | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P041-Core](P041-Core.md) | Wave Splice | 9 | 207 | 28 | 78 | 12 | 6 | 11 | 207 | 77.7 | 57.1 |
| [P041-A](P041-A.md) | Wave Splice | 10 | 217 | 29 | 79 | 15 | 7 | 11 | 217 | 83.7 | 63.1 |
| [P041-B](P041-B.md) | Wave Splice | 10 | 226 | 30 | 82 | 16 | 6 | 11 | 226 | 84.7 | 64.1 |
| [P042-Core](P042-Core.md) | Sideband Pair | 9 | 134 | 12 | 30 | 7 | 5 | 11 | 134 | 74.3 | 68.0 |
| [P042-A](P042-A.md) | Sideband Pair | 11 | 149 | 13 | 32 | 9 | 6 | 11 | 149 | 80.3 | 74.0 |
| [P042-B](P042-B.md) | Sideband Pair | 10 | 147 | 13 | 34 | 7 | 5 | 11 | 147 | 78.23 | 69.0 |
| [P043-Core](P043-Core.md) | Phase Ladder | 10 | 212 | 17 | 53 | 12 | 7 | 10 | 212 | 68.04 | 53.0 |
| [P043-A](P043-A.md) | Phase Ladder | 11 | 241 | 21 | 62 | 16 | 9 | 11 | 241 | 77.09 | 53.05 |
| [P043-B](P043-B.md) | Phase Ladder | 11 | 219 | 17 | 54 | 11 | 8 | 10 | 219 | 68.04 | 53.0 |
| [P044-Core](P044-Core.md) | Spectral Imprint | 11 | 352 | 35 | 117 | 7 | 9 | 10 | 352 | 86.64 | 52.45 |
| [P044-A](P044-A.md) | Spectral Imprint | 12 | 370 | 38 | 127 | 9 | 10 | 11 | 370 | 86.74 | 52.55 |
| [P044-B](P044-B.md) | Spectral Imprint | 12 | 388 | 40 | 133 | 9 | 10 | 12 | 388 | 89.87 | 53.55 |
| [P045-Core](P045-Core.md) | Slope Distortion | 10 | 136 | 14 | 33 | 13 | 7 | 10 | 136 | 71.21 | 51.05 |
| [P045-A](P045-A.md) | Slope Distortion | 11 | 170 | 19 | 49 | 15 | 8 | 11 | 170 | 79.27 | 57.05 |
| [P045-B](P045-B.md) | Slope Distortion | 11 | 151 | 16 | 36 | 18 | 8 | 10 | 151 | 83.74 | 63.05 |

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C09.build --check
python3 -B -m prototype.C09.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C09
```
