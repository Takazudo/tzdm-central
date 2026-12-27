# Interfaces and tests

Separate a knock from a scrape, bring a pedal back to rack level, listen to a processing error, follow a test burst or sort responses by delay. Each version below opens its playing instructions, circuit, test and full proposed parts.

**Physical hold · hardware tests NOT RUN.** Each row describes one instrument with either front. Both alternatives start independently from Core. Fitted counts physical items. Used and parked count IC sections. Pairs count complete links. Groups count BOM rows, all awaiting assembly qualification. Open counts distinct MPNs with manufacturer or suffix gaps. Rail allocations are mA before faults or inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P096-Core](P096-Core.md) | Contact Split | 10 | 109 | 12 | 27 | 9 | 4 | 95 | 7 | 74.52 | 60.32 |
| [P096-A](P096-A.md) | Contact Split | 11 | 114 | 13 | 28 | 12 | 4 | 95 | 7 | 80.52 | 66.32 |
| [P096-B](P096-B.md) | Contact Split | 11 | 129 | 15 | 34 | 10 | 6 | 110 | 8 | 76.72 | 60.32 |
| [P097-Core](P097-Core.md) | Pedal Compass | 11 | 151 | 12 | 38 | 7 | 5 | 127 | 7 | 89.32 | 87.32 |
| [P097-A](P097-A.md) | Pedal Compass | 12 | 174 | 16 | 45 | 13 | 7 | 145 | 7 | 99.42 | 87.42 |
| [P097-B](P097-B.md) | Pedal Compass | 12 | 158 | 12 | 39 | 6 | 6 | 128 | 7 | 89.32 | 87.32 |
| [P098-Core](P098-Core.md) | Leak Finder | 9 | 61 | 5 | 18 | 0 | 3 | 49 | 7 | 43.88 | 43.88 |
| [P098-A](P098-A.md) | Leak Finder | 10 | 65 | 5 | 18 | 0 | 3 | 53 | 7 | 43.88 | 43.88 |
| [P098-B](P098-B.md) | Leak Finder | 10 | 91 | 8 | 24 | 6 | 4 | 72 | 7 | 61.88 | 61.88 |
| [P099-Core](P099-Core.md) | Patch Beacon | 11 | 165 | 17 | 40 | 16 | 7 | 138 | 7 | 105.92 | 87.32 |
| [P099-A](P099-A.md) | Patch Beacon | 12 | 170 | 17 | 41 | 15 | 7 | 139 | 7 | 105.92 | 87.32 |
| [P099-B](P099-B.md) | Patch Beacon | 12 | 171 | 17 | 43 | 13 | 8 | 142 | 7 | 105.92 | 87.32 |
| [P100-Core](P100-Core.md) | Latency Window | 10 | 168 | 12 | 26 | 8 | 8 | 111 | 10 | 97.32 | 55.32 |
| [P100-A](P100-A.md) | Latency Window | 12 | 192 | 14 | 30 | 12 | 10 | 126 | 11 | 109.32 | 67.32 |
| [P100-B](P100-B.md) | Latency Window | 11 | 179 | 13 | 28 | 8 | 9 | 120 | 10 | 98.32 | 55.32 |

The [engineering notes](engineering.md) explain gain, timing, fault limits and remaining experiments. The [candidate register](evidence.md) separates identity evidence from proposed use. [Interface manifest](interfaces.json) maps immutable IDs to editable labels and parts. Each [expanded record](records.json) is self-contained with its own sources and obligations from the [independent plans](recipes.json). Count physical CSV rows once, even when the grouped quantity repeats.

Edit the local source modules and run the first command without `--check` to rebuild these projections.

```sh
python3 -B -m prototype.C20.build --check
python3 -B -m prototype.C20.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C20
```
