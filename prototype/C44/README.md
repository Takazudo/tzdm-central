# C44 · drive-effects

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P216-Core](P216-Core.md) | Knee Ladder | 7 | 170 | 11 | 17 | 12 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P216-A](P216-A.md) | Knee Ladder | 9 | 191 | 11 | 21 | 8 | 7 | 15 | 191 | 70.78 | 13.0 |
| [P216-B](P216-B.md) | Knee Ladder | 9 | 182 | 11 | 18 | 11 | 8 | 16 | 182 | 70.85 | 13.0 |
| [P217-Core](P217-Core.md) | Ash Mixer | 7 | 170 | 11 | 18 | 11 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P217-A](P217-A.md) | Ash Mixer | 9 | 191 | 11 | 22 | 7 | 7 | 15 | 191 | 70.78 | 13.0 |
| [P217-B](P217-B.md) | Ash Mixer | 9 | 182 | 11 | 19 | 10 | 8 | 16 | 182 | 70.85 | 13.0 |
| [P218-Core](P218-Core.md) | Paper Tape | 7 | 170 | 11 | 17 | 12 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P218-A](P218-A.md) | Paper Tape | 9 | 192 | 11 | 22 | 7 | 7 | 15 | 192 | 70.78 | 13.0 |
| [P218-B](P218-B.md) | Paper Tape | 9 | 182 | 11 | 18 | 11 | 8 | 16 | 182 | 70.85 | 13.0 |
| [P219-Core](P219-Core.md) | Fold Shadow | 7 | 170 | 11 | 17 | 12 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P219-A](P219-A.md) | Fold Shadow | 9 | 191 | 11 | 21 | 8 | 7 | 15 | 191 | 70.78 | 13.0 |
| [P219-B](P219-B.md) | Fold Shadow | 9 | 182 | 11 | 18 | 11 | 8 | 16 | 182 | 70.85 | 13.0 |
| [P220-Core](P220-Core.md) | Sag Pair | 8 | 179 | 11 | 21 | 8 | 6 | 15 | 179 | 70.78 | 13.0 |
| [P220-A](P220-A.md) | Sag Pair | 10 | 204 | 12 | 26 | 7 | 7 | 15 | 204 | 71.78 | 14.0 |
| [P220-B](P220-B.md) | Sag Pair | 10 | 191 | 11 | 22 | 7 | 8 | 16 | 191 | 70.85 | 13.0 |

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.C44.build --check
python3 -B -m prototype.C44.test
python3 prototype/shared/check.py --circuit C44
```
