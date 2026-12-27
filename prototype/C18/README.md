# Dynamics and analysis · five ways to read a note

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

| Study | Name | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P086-Core](P086-Core.md) | Ghost Window | 8 | 166 | 18 | 46 | 16 | 8 | 11 | 166 | 89.26 | 72.4 |
| [P086-A](P086-A.md) | Ghost Window | 9 | 174 | 18 | 48 | 14 | 10 | 12 | 174 | 89.26 | 72.4 |
| [P086-B](P086-B.md) | Ghost Window | 9 | 178 | 18 | 49 | 13 | 9 | 11 | 178 | 89.26 | 72.4 |
| [P087-Core](P087-Core.md) | Attack Share | 10 | 147 | 12 | 35 | 10 | 5 | 11 | 147 | 73.35 | 69.55 |
| [P087-A](P087-A.md) | Attack Share | 11 | 160 | 13 | 37 | 12 | 7 | 12 | 160 | 79.35 | 75.55 |
| [P087-B](P087-B.md) | Attack Share | 12 | 175 | 15 | 42 | 10 | 7 | 12 | 175 | 89.95 | 75.55 |
| [P088-Core](P088-Core.md) | Tide Compressor | 10 | 156 | 13 | 37 | 12 | 5 | 10 | 156 | 68.7 | 64.9 |
| [P088-A](P088-A.md) | Tide Compressor | 11 | 179 | 17 | 42 | 18 | 6 | 11 | 179 | 80.1 | 64.95 |
| [P088-B](P088-B.md) | Tide Compressor | 11 | 174 | 14 | 42 | 11 | 5 | 10 | 174 | 70.8 | 66.9 |
| [P089-Core](P089-Core.md) | Spectral Balance | 8 | 186 | 17 | 48 | 10 | 7 | 10 | 186 | 81.97 | 65.2 |
| [P089-A](P089-A.md) | Spectral Balance | 10 | 221 | 20 | 58 | 12 | 8 | 10 | 221 | 89.09 | 72.25 |
| [P089-B](P089-B.md) | Spectral Balance | 9 | 211 | 20 | 54 | 14 | 9 | 12 | 211 | 85.37 | 66.25 |
| [P090-Core](P090-Core.md) | Cycle Evidence | 8 | 152 | 19 | 50 | 12 | 6 | 10 | 152 | 69.25 | 52.95 |
| [P090-A](P090-A.md) | Cycle Evidence | 9 | 157 | 19 | 51 | 11 | 6 | 10 | 157 | 69.25 | 52.95 |
| [P090-B](P090-B.md) | Cycle Evidence | 9 | 163 | 20 | 54 | 12 | 8 | 11 | 163 | 70.25 | 53.95 |

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C18.build --check
python3 -B -m prototype.C18.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C18
```
