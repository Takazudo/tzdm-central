# Tone sources · circuits and proposed parts

Choose a row to follow the gesture through its states, signal flow, proposed population and first rejection test. Core, A and B are independent instruments. Compact and Play use the same parts for a given instrument.

**Physical hold. Hardware tests NOT RUN.** Rail columns are calculated mA magnitudes. “Over” fails the preliminary warm protection screen. Active and idle count IC sections. Every group still needs assembly verification. Gaps counts distinct part numbers with open fields beyond assembly.

| Version | Instrument | Front | Fitted | ICs | Active | Idle | Pairs | Groups | Gaps | +12 | −12 | 96 mA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P026-Core](P026-Core.md) | Alternating Sync Duet | 13 | 246 | 24 | 61 | 11 | 9 | 208 | 11 | 91.018 | 82.0 | Within |
| [P026-A](P026-A.md) | Alternating Sync Duet | 14 | 261 | 27 | 66 | 14 | 9 | 221 | 12 | 92.948 | 82.0 | Within |
| [P026-B](P026-B.md) | Alternating Sync Duet | 14 | 265 | 24 | 68 | 4 | 9 | 227 | 11 | 92.723 | 82.0 | Within |
| [P027-Core](P027-Core.md) | Vowel Packets | 10 | 206 | 21 | 54 | 11 | 7 | 170 | 11 | 84.588 | 71.05 | Within |
| [P027-A](P027-A.md) | Vowel Packets | 11 | 213 | 21 | 55 | 10 | 8 | 171 | 11 | 84.588 | 71.05 | Within |
| [P027-B](P027-B.md) | Vowel Packets | 11 | 216 | 23 | 58 | 13 | 8 | 178 | 12 | 85.128 | 71.05 | Within |
| [P028-Core](P028-Core.md) | Drawn Cycle | 13 | 190 | 21 | 51 | 12 | 9 | 165 | 11 | 79.006 | 58.0 | Within |
| [P028-A](P028-A.md) | Drawn Cycle | 14 | 203 | 23 | 57 | 14 | 9 | 178 | 12 | 85.596 | 64.05 | Within |
| [P028-B](P028-B.md) | Drawn Cycle | 15 | 249 | 33 | 90 | 14 | 10 | 217 | 11 | 89.419 | 64.05 | Within |
| [P029-Core](P029-Core.md) | Harmonic Lock | 10 | 159 | 18 | 45 | 14 | 8 | 126 | 12 | 65.006 | 46.05 | Within |
| [P029-A](P029-A.md) | Harmonic Lock | 11 | 172 | 19 | 50 | 11 | 8 | 137 | 12 | 66.936 | 46.05 | Within |
| [P029-B](P029-B.md) | Harmonic Lock | 11 | 200 | 20 | 57 | 10 | 8 | 164 | 12 | 73.941 | 52.05 | Within |
| [P030-Core](P030-Core.md) | Mutual Pull Drone | 13 | 206 | 19 | 50 | 12 | 9 | 175 | 12 | 83.143 | 62.05 | Within |
| [P030-A](P030-A.md) | Mutual Pull Drone | 14 | 214 | 20 | 51 | 15 | 9 | 176 | 12 | 89.143 | 68.05 | Within |
| [P030-B](P030-B.md) | Mutual Pull Drone | 14 | 216 | 19 | 55 | 7 | 9 | 185 | 12 | 83.683 | 62.05 | Within |

[Design rationale and evidence](engineering.md) · [Front assignments](interfaces.json) · [Full records](records.json) · [Independent build plans](recipes.json) · [Local identities](identities.json)

Edit the panel assignments in front.py, retaining each original key. Physical roles and candidate parts apply to either layout. Each CSV row represents one proposed installed package. Group quantity is descriptive. Finishing items and hardware are separate in the population tables. No purchase, placement or release is authorized.

Run from the repository root. Omit --check only to regenerate this directory.

```sh
python3 -B -m prototype.C06.build --check
python3 -B -m prototype.C06.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C06
```
