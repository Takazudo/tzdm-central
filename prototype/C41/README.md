# C41 · echo-motion

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P201-Core](P201-Core.md) | Corner Echo | 8 | 184 | 12 | 20 | 11 | 7 | 15 | 184 | 71.78 | 14.0 |
| [P201-A](P201-A.md) | Corner Echo | 10 | 207 | 13 | 25 | 10 | 7 | 15 | 207 | 72.78 | 15.0 |
| [P201-B](P201-B.md) | Corner Echo | 10 | 195 | 12 | 22 | 9 | 7 | 15 | 195 | 71.85 | 14.0 |
| [P202-Core](P202-Core.md) | Magnet Trail | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P202-A](P202-A.md) | Magnet Trail | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.78 | 14.0 |
| [P202-B](P202-B.md) | Magnet Trail | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P203-Core](P203-Core.md) | Skip Stone | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P203-A](P203-A.md) | Skip Stone | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.78 | 14.0 |
| [P203-B](P203-B.md) | Skip Stone | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P204-Core](P204-Core.md) | Echo Stencil | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P204-A](P204-A.md) | Echo Stencil | 9 | 193 | 12 | 22 | 9 | 7 | 15 | 193 | 71.78 | 14.0 |
| [P204-B](P204-B.md) | Echo Stencil | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.85 | 14.0 |
| [P205-Core](P205-Core.md) | Vanishing Dub | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P205-A](P205-A.md) | Vanishing Dub | 9 | 195 | 12 | 22 | 9 | 7 | 15 | 195 | 71.78 | 14.0 |
| [P205-B](P205-B.md) | Vanishing Dub | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.C41.build --check
python3 -B -m prototype.C41.test
python3 prototype/shared/check.py --circuit C41
```
