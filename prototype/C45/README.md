# C45 · keyed-effects

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P221-Core](P221-Core.md) | Blink Gate | 7 | 170 | 11 | 18 | 11 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P221-A](P221-A.md) | Blink Gate | 9 | 193 | 12 | 23 | 8 | 7 | 15 | 193 | 71.78 | 14.0 |
| [P221-B](P221-B.md) | Blink Gate | 9 | 182 | 11 | 19 | 10 | 8 | 16 | 182 | 70.85 | 13.0 |
| [P222-Core](P222-Core.md) | Snare Lens | 7 | 170 | 11 | 18 | 11 | 6 | 15 | 170 | 70.78 | 13.0 |
| [P222-A](P222-A.md) | Snare Lens | 9 | 192 | 11 | 23 | 6 | 7 | 15 | 192 | 70.78 | 13.0 |
| [P222-B](P222-B.md) | Snare Lens | 9 | 182 | 11 | 19 | 10 | 8 | 16 | 182 | 70.85 | 13.0 |
| [P223-Core](P223-Core.md) | Parallel Dust | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P223-A](P223-A.md) | Parallel Dust | 9 | 195 | 12 | 22 | 9 | 7 | 15 | 195 | 71.78 | 14.0 |
| [P223-B](P223-B.md) | Parallel Dust | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P224-Core](P224-Core.md) | Cross Tremor | 8 | 179 | 11 | 21 | 8 | 6 | 15 | 179 | 70.78 | 13.0 |
| [P224-A](P224-A.md) | Cross Tremor | 10 | 205 | 13 | 26 | 9 | 7 | 15 | 205 | 72.78 | 15.0 |
| [P224-B](P224-B.md) | Cross Tremor | 10 | 191 | 11 | 22 | 7 | 8 | 16 | 191 | 70.85 | 13.0 |
| [P225-Core](P225-Core.md) | Flash Bulb | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P225-A](P225-A.md) | Flash Bulb | 9 | 195 | 12 | 22 | 9 | 7 | 15 | 195 | 71.78 | 14.0 |
| [P225-B](P225-B.md) | Flash Bulb | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.C45.build --check
python3 -B -m prototype.C45.test
python3 prototype/shared/check.py --circuit C45
```
