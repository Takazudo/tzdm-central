# Grain Instruments

**Proposals only. Physical hold. Hardware, bench and listening NOT RUN.** Read one row per instrument. Both variations start from Core. Open counts identities with gaps beyond assembly. Route counts instances missing process approval. Rails are estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P236-Core](P236-Core.md) | Grain Sieve | 7 | 176 | 12 | 17 | 14 | 7 | 15 | 176 | 71.32 | 14.0 |
| [P236-A](P236-A.md) | Grain Sieve | 9 | 190 | 12 | 20 | 11 | 7 | 15 | 190 | 71.32 | 14.0 |
| [P236-B](P236-B.md) | Grain Sieve | 9 | 184 | 12 | 18 | 13 | 7 | 16 | 184 | 71.38 | 14.0 |
| [P237-Core](P237-Core.md) | Splice Loom | 7 | 178 | 12 | 18 | 13 | 7 | 15 | 178 | 71.32 | 14.0 |
| [P237-A](P237-A.md) | Splice Loom | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.32 | 14.0 |
| [P237-B](P237-B.md) | Splice Loom | 9 | 186 | 12 | 19 | 12 | 7 | 16 | 186 | 71.38 | 14.0 |
| [P238-Core](P238-Core.md) | Cloud Magnet | 7 | 179 | 12 | 19 | 12 | 7 | 15 | 179 | 71.32 | 14.0 |
| [P238-A](P238-A.md) | Cloud Magnet | 9 | 200 | 13 | 24 | 11 | 7 | 15 | 200 | 72.32 | 15.0 |
| [P238-B](P238-B.md) | Cloud Magnet | 9 | 187 | 12 | 20 | 11 | 7 | 16 | 187 | 71.38 | 14.0 |
| [P239-Core](P239-Core.md) | Sentence Dice | 7 | 176 | 12 | 17 | 14 | 7 | 15 | 176 | 71.32 | 14.0 |
| [P239-A](P239-A.md) | Sentence Dice | 9 | 190 | 13 | 20 | 13 | 7 | 15 | 190 | 72.32 | 15.0 |
| [P239-B](P239-B.md) | Sentence Dice | 9 | 184 | 12 | 18 | 13 | 7 | 16 | 184 | 71.38 | 14.0 |
| [P240-Core](P240-Core.md) | Ink Wheel | 7 | 178 | 12 | 17 | 14 | 7 | 15 | 178 | 71.32 | 14.0 |
| [P240-A](P240-A.md) | Ink Wheel | 9 | 190 | 12 | 20 | 11 | 7 | 15 | 190 | 71.32 | 14.0 |
| [P240-B](P240-B.md) | Ink Wheel | 9 | 186 | 12 | 18 | 13 | 7 | 16 | 186 | 71.38 | 14.0 |

[Application receipts](receipts.json) · [Actions and sources](traces.md) · [Calculations](engineering.md) · [Contracts](interfaces.json) · [Digest map](digests.json) · [Records](records.json) · [Recipes](recipes.json) · [Numerical checks](test.py)

Run from root with the pinned interpreter. Use build without the flag only to regenerate.

```sh
python3 -B -m prototype.C48.build --check
python3 -B -m prototype.C48.test
python3 prototype/shared/check.py --circuit C48
```
