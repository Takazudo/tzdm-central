# C46 · performance-fx

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P226-Core](P226-Core.md) | Punch Loop | 7 | 176 | 12 | 17 | 14 | 7 | 15 | 176 | 71.72 | 14.0 |
| [P226-A](P226-A.md) | Punch Loop | 9 | 194 | 13 | 22 | 11 | 7 | 15 | 194 | 72.72 | 15.0 |
| [P226-B](P226-B.md) | Punch Loop | 9 | 184 | 12 | 18 | 13 | 7 | 16 | 184 | 71.78 | 14.0 |
| [P227-Core](P227-Core.md) | Brake Pad | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P227-A](P227-A.md) | Brake Pad | 9 | 195 | 12 | 22 | 9 | 7 | 15 | 195 | 71.78 | 14.0 |
| [P227-B](P227-B.md) | Brake Pad | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P228-Core](P228-Core.md) | Band Throw | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.78 | 14.0 |
| [P228-A](P228-A.md) | Band Throw | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.78 | 14.0 |
| [P228-B](P228-B.md) | Band Throw | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.85 | 14.0 |
| [P229-Core](P229-Core.md) | Spoke Panner | 8 | 184 | 12 | 20 | 11 | 7 | 15 | 184 | 71.78 | 14.0 |
| [P229-A](P229-A.md) | Spoke Panner | 10 | 203 | 13 | 25 | 10 | 7 | 15 | 203 | 72.78 | 15.0 |
| [P229-B](P229-B.md) | Spoke Panner | 10 | 192 | 12 | 21 | 10 | 7 | 16 | 192 | 71.85 | 14.0 |
| [P230-Core](P230-Core.md) | Return Ticket | 8 | 187 | 12 | 21 | 10 | 7 | 15 | 187 | 71.72 | 14.0 |
| [P230-A](P230-A.md) | Return Ticket | 10 | 206 | 13 | 26 | 9 | 7 | 15 | 206 | 72.72 | 15.0 |
| [P230-B](P230-B.md) | Return Ticket | 10 | 195 | 12 | 22 | 9 | 7 | 16 | 195 | 71.78 | 14.0 |

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.C46.build --check
python3 -B -m prototype.C46.test
python3 prototype/shared/check.py --circuit C46
```
