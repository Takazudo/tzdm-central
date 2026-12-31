# C43 · phase-effects

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P211-Core](P211-Core.md) | Orbit Shift | 8 | 183 | 11 | 20 | 9 | 6 | 15 | 183 | 72.02 | 14.3 |
| [P211-A](P211-A.md) | Orbit Shift | 10 | 212 | 13 | 26 | 9 | 7 | 15 | 212 | 74.02 | 16.3 |
| [P211-B](P211-B.md) | Orbit Shift | 10 | 195 | 11 | 21 | 8 | 8 | 16 | 195 | 72.08 | 14.3 |
| [P212-Core](P212-Core.md) | Barber Steps | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P212-A](P212-A.md) | Barber Steps | 9 | 191 | 12 | 22 | 9 | 7 | 15 | 191 | 71.78 | 14.0 |
| [P212-B](P212-B.md) | Barber Steps | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P213-Core](P213-Core.md) | Split Vibrato | 7 | 172 | 11 | 17 | 12 | 6 | 15 | 172 | 70.78 | 13.0 |
| [P213-A](P213-A.md) | Split Vibrato | 9 | 193 | 11 | 21 | 8 | 7 | 15 | 193 | 70.78 | 13.0 |
| [P213-B](P213-B.md) | Split Vibrato | 9 | 184 | 11 | 18 | 11 | 8 | 16 | 184 | 70.85 | 13.0 |
| [P214-Core](P214-Core.md) | Chorus Drift | 8 | 184 | 12 | 20 | 11 | 7 | 15 | 184 | 71.78 | 14.0 |
| [P214-A](P214-A.md) | Chorus Drift | 10 | 210 | 13 | 26 | 9 | 7 | 15 | 210 | 72.78 | 15.0 |
| [P214-B](P214-B.md) | Chorus Drift | 10 | 192 | 12 | 21 | 10 | 7 | 16 | 192 | 71.85 | 14.0 |
| [P215-Core](P215-Core.md) | Polarity Rotor | 8 | 184 | 12 | 20 | 11 | 7 | 15 | 184 | 71.78 | 14.0 |
| [P215-A](P215-A.md) | Polarity Rotor | 10 | 203 | 13 | 25 | 10 | 7 | 15 | 203 | 72.78 | 15.0 |
| [P215-B](P215-B.md) | Polarity Rotor | 10 | 192 | 12 | 21 | 10 | 7 | 16 | 192 | 71.85 | 14.0 |

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.C43.build --check
python3 -B -m prototype.C43.test
python3 prototype/shared/check.py --circuit C43
```
