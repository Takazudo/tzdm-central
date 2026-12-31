# C42 · space-effects

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P206-Core](P206-Core.md) | Door Chain | 8 | 184 | 12 | 20 | 11 | 7 | 15 | 184 | 71.78 | 14.0 |
| [P206-A](P206-A.md) | Door Chain | 10 | 210 | 13 | 26 | 9 | 7 | 15 | 210 | 72.78 | 15.0 |
| [P206-B](P206-B.md) | Door Chain | 10 | 192 | 12 | 21 | 10 | 7 | 16 | 192 | 71.85 | 14.0 |
| [P207-Core](P207-Core.md) | Early Exit | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P207-A](P207-A.md) | Early Exit | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.78 | 14.0 |
| [P207-B](P207-B.md) | Early Exit | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P208-Core](P208-Core.md) | Canopy | 8 | 181 | 11 | 20 | 9 | 6 | 15 | 181 | 70.78 | 13.0 |
| [P208-A](P208-A.md) | Canopy | 10 | 209 | 12 | 26 | 7 | 7 | 15 | 209 | 71.78 | 14.0 |
| [P208-B](P208-B.md) | Canopy | 10 | 193 | 11 | 21 | 8 | 8 | 16 | 193 | 70.85 | 13.0 |
| [P209-Core](P209-Core.md) | Negative Hall | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P209-A](P209-A.md) | Negative Hall | 9 | 191 | 12 | 22 | 9 | 7 | 15 | 191 | 71.78 | 14.0 |
| [P209-B](P209-B.md) | Negative Hall | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P210-Core](P210-Core.md) | Porous Wall | 7 | 170 | 11 | 18 | 11 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P210-A](P210-A.md) | Porous Wall | 9 | 191 | 11 | 22 | 7 | 7 | 15 | 191 | 70.78 | 13.0 |
| [P210-B](P210-B.md) | Porous Wall | 9 | 182 | 11 | 19 | 10 | 8 | 16 | 182 | 70.85 | 13.0 |

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.C42.build --check
python3 -B -m prototype.C42.test
python3 prototype/shared/check.py --circuit C42
```
