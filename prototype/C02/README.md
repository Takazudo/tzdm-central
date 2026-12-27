# Step memory · chords, accents, routes, patterns and intervals

Each instrument starts with a patch. Follow its link to the state table, signal paths, controls, calculation, experiment, package allocation and quantity-one parts list. A and B each change Core independently. Both proposed fronts share one population per version.

**Physical hold. Hardware tests NOT RUN.** Rail figures are estimated continuous mA. Open counts distinct MPNs with missing manufacturer evidence. Route counts individual parts awaiting assembly acceptance. Other gaps remain in the expanded CSV and [candidate notes](engineering.md).

| Version | Instrument | Controls | Parts | Groups | ICs | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P006-Core](P006-Core.md) | Sorted Arpeggio | 11 | 200 | 151 | 15 | 37 | 6 | 9 | 10 | 200 | 84.521 | 44.15 |
| [P006-A](P006-A.md) | Sorted Arpeggio | 12 | 208 | 159 | 16 | 43 | 4 | 9 | 10 | 208 | 84.571 | 44.2 |
| [P006-B](P006-B.md) | Sorted Arpeggio | 16 | 234 | 164 | 18 | 49 | 6 | 10 | 10 | 234 | 90.621 | 50.25 |
| [P007-Core](P007-Core.md) | Peak Loop | 11 | 214 | 160 | 18 | 50 | 8 | 11 | 10 | 214 | 86.8 | 50.3 |
| [P007-A](P007-A.md) | Peak Loop | 13 | 237 | 178 | 20 | 57 | 4 | 12 | 10 | 237 | 89.163 | 50.3 |
| [P007-B](P007-B.md) | Peak Loop | 13 | 224 | 170 | 19 | 53 | 9 | 11 | 10 | 224 | 95.11 | 56.3 |
| [P008-Core](P008-Core.md) | Fork Map | 14 | 177 | 133 | 32 | 99 | 11 | 9 | 6 | 177 | 71.4 | 44.1 |
| [P008-A](P008-A.md) | Fork Map | 16 | 209 | 161 | 34 | 110 | 8 | 11 | 7 | 209 | 79.5 | 50.15 |
| [P008-B](P008-B.md) | Fork Map | 16 | 193 | 141 | 35 | 108 | 10 | 9 | 6 | 193 | 73.85 | 44.1 |
| [P009-Core](P009-Core.md) | Gate Fingerprint | 13 | 179 | 134 | 27 | 77 | 11 | 9 | 7 | 179 | 73.208 | 44.05 |
| [P009-A](P009-A.md) | Gate Fingerprint | 14 | 187 | 142 | 29 | 82 | 14 | 9 | 7 | 187 | 74.068 | 44.05 |
| [P009-B](P009-B.md) | Gate Fingerprint | 16 | 199 | 152 | 29 | 85 | 9 | 10 | 7 | 199 | 74.971 | 44.05 |
| [P010-Core](P010-Core.md) | Grid Intervals | 14 | 185 | 156 | 32 | 91 | 11 | 7 | 6 | 185 | 77.675 | 44.1 |
| [P010-A](P010-A.md) | Grid Intervals | 16 | 206 | 169 | 36 | 104 | 12 | 8 | 6 | 206 | 85.285 | 50.1 |
| [P010-B](P010-B.md) | Grid Intervals | 16 | 200 | 166 | 34 | 97 | 11 | 9 | 6 | 200 | 85.278 | 50.1 |

[Interface manifest](interfaces.json) carries the stable IDs, editable legends and proposed parts for both fronts. Edit the assignments in [surface.py](surface.py) before rebuilding. [Functional obligations](recipes.json) expand into [complete version records](records.json). Inspect one CSV per version and count its rows once each, even where the group quantity repeats.

From the repository root run `python3 -B -m prototype.C02.build --check` for byte comparison or omit the flag to rebuild. Run `python3 -B -m prototype.C02.test`, `python3 prototype/circuit-tools/test.py` and `python3 prototype/shared/check.py --circuit C02`. The builder imports the reviewed step-memory package allocator and finishing hardware helper read-only. The logic, analog obligations, operating decisions and experiments here are local.
