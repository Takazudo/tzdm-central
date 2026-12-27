# Contours and motion · five ways to shape a note or phrase

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Identity counts the subset with manufacturer, order, model, suffix, pin, key or contact evidence gaps. Route counts individual parts awaiting process confirmation. Neither number describes stock.

| Study | Name | Front | Fitted | IC | Used | Parked | Pairs | Open | Identity | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P051-Core](P051-Core.md) | Voice Handover | 10 | 232 | 26 | 65 | 21 | 7 | 13 | 9 | 232 | 76.74 | 52.15 |
| [P051-A](P051-A.md) | Voice Handover | 11 | 244 | 29 | 77 | 17 | 7 | 13 | 9 | 244 | 77.87 | 52.15 |
| [P051-B](P051-B.md) | Voice Handover | 11 | 312 | 31 | 92 | 10 | 7 | 13 | 9 | 312 | 92.26 | 64.2 |
| [P052-Core](P052-Core.md) | Accumulating Accent | 8 | 161 | 19 | 48 | 12 | 8 | 11 | 7 | 161 | 56.6 | 30.05 |
| [P052-A](P052-A.md) | Accumulating Accent | 9 | 184 | 23 | 63 | 11 | 8 | 11 | 7 | 184 | 58.78 | 30.1 |
| [P052-B](P052-B.md) | Accumulating Accent | 10 | 186 | 22 | 59 | 13 | 8 | 11 | 7 | 186 | 63.25 | 36.1 |
| [P053-Core](P053-Core.md) | Held-time Release | 8 | 178 | 19 | 46 | 16 | 8 | 11 | 7 | 178 | 59.62 | 35.15 |
| [P053-A](P053-A.md) | Held-time Release | 9 | 191 | 20 | 51 | 15 | 8 | 12 | 8 | 191 | 60.16 | 35.15 |
| [P053-B](P053-B.md) | Held-time Release | 9 | 197 | 22 | 56 | 18 | 8 | 12 | 8 | 197 | 60.21 | 35.2 |
| [P054-Core](P054-Core.md) | Breathing Sustain | 11 | 251 | 45 | 130 | 15 | 8 | 13 | 8 | 251 | 81.23 | 48.15 |
| [P054-A](P054-A.md) | Breathing Sustain | 12 | 261 | 48 | 138 | 17 | 8 | 14 | 9 | 261 | 81.77 | 48.15 |
| [P054-B](P054-B.md) | Breathing Sustain | 13 | 271 | 50 | 145 | 16 | 8 | 14 | 9 | 271 | 83.1 | 48.15 |
| [P055-Core](P055-Core.md) | Dwell Oscillator | 10 | 256 | 36 | 104 | 13 | 8 | 13 | 8 | 256 | 78.29 | 48.15 |
| [P055-A](P055-A.md) | Dwell Oscillator | 11 | 272 | 41 | 116 | 15 | 8 | 13 | 8 | 272 | 79.52 | 48.15 |
| [P055-B](P055-B.md) | Dwell Oscillator | 11 | 263 | 37 | 106 | 12 | 8 | 13 | 8 | 263 | 84.29 | 54.15 |

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C11.build --check
python3 -B -m prototype.C11.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C11
```
