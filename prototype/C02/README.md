# Step memory · chords, accents, routes, patterns and intervals

Each instrument starts with a patch. Follow its link to the state table, signal paths, controls, calculation, experiment, package allocation and quantity-one parts list. A and B each change Core independently. Both proposed fronts share one population per version.

**Physical hold. Hardware tests NOT RUN.** Rail figures are estimated continuous mA. Open counts distinct MPNs with missing manufacturer evidence. Route counts individual parts awaiting assembly acceptance. Other gaps remain in the expanded CSV and [candidate notes](engineering.md).

| Version | Instrument | Controls | Parts | Groups | ICs | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P006-Core](P006-Core.md) | Sorted Arpeggio | 11 | 200 | 140 | 15 | 37 | 6 | 9 | 10 | 200 | 84.521 | 44.15 |
| [P006-A](P006-A.md) | Sorted Arpeggio | 12 | 208 | 144 | 16 | 43 | 4 | 9 | 10 | 208 | 84.571 | 44.2 |
| [P006-B](P006-B.md) | Sorted Arpeggio | 16 | 234 | 153 | 18 | 49 | 6 | 10 | 10 | 234 | 90.621 | 50.25 |
| [P007-Core](P007-Core.md) | Peak Loop | 11 | 211 | 149 | 17 | 50 | 4 | 11 | 10 | 211 | 80.8 | 44.3 |
| [P007-A](P007-A.md) | Peak Loop | 13 | 237 | 167 | 20 | 57 | 4 | 12 | 10 | 237 | 89.163 | 50.3 |
| [P007-B](P007-B.md) | Peak Loop | 13 | 224 | 155 | 19 | 53 | 9 | 11 | 10 | 224 | 95.11 | 56.3 |
| [P008-Core](P008-Core.md) | Fork Map | 14 | 177 | 122 | 32 | 99 | 11 | 9 | 6 | 177 | 68.2 | 44.1 |
| [P008-A](P008-A.md) | Fork Map | 16 | 209 | 150 | 34 | 110 | 8 | 11 | 7 | 209 | 76.3 | 50.15 |
| [P008-B](P008-B.md) | Fork Map | 16 | 191 | 124 | 34 | 107 | 9 | 9 | 6 | 191 | 70.33 | 44.1 |
| [P009-Core](P009-Core.md) | Gate Fingerprint | 13 | 172 | 123 | 25 | 73 | 9 | 9 | 7 | 172 | 64.648 | 38.05 |
| [P009-A](P009-A.md) | Gate Fingerprint | 14 | 180 | 131 | 27 | 78 | 10 | 9 | 7 | 180 | 65.188 | 38.05 |
| [P009-B](P009-B.md) | Gate Fingerprint | 16 | 195 | 133 | 28 | 81 | 9 | 10 | 7 | 195 | 72.251 | 44.05 |
| [P010-Core](P010-Core.md) | Grid Intervals | 14 | 185 | 141 | 32 | 91 | 11 | 7 | 6 | 185 | 74.475 | 44.1 |
| [P010-A](P010-A.md) | Grid Intervals | 16 | 203 | 147 | 35 | 104 | 8 | 8 | 6 | 203 | 75.605 | 44.1 |
| [P010-B](P010-B.md) | Grid Intervals | 16 | 197 | 144 | 33 | 97 | 7 | 9 | 6 | 197 | 76.078 | 44.1 |

[Interface manifest](interfaces.json) carries the stable IDs, editable legends and proposed parts for both fronts. Edit the assignments in [surface.py](surface.py) before rebuilding. [Functional obligations](recipes.json) expand into [complete version records](records.json). Inspect one CSV per version and count its rows once each, even where the group quantity repeats.

From the repository root run `python3 -B -m prototype.C02.build --check` for byte comparison or omit the flag to rebuild. Run `python3 -B -m prototype.C02.test`, `python3 prototype/circuit-tools/test.py` and `python3 prototype/shared/check.py --circuit C02`. The builder imports the reviewed step-memory package allocator and finishing hardware helper read-only. The logic, analog obligations, operating decisions and experiments here are local.
