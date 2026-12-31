# Spectral Voices

**Proposals only. Physical hold. Hardware, bench and listening NOT RUN.** Read one row per instrument. Both variations start from Core. Open counts identities with gaps beyond assembly. Route counts instances missing process approval. Rails are estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P231-Core](P231-Core.md) | Peak Orchard | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P231-A](P231-A.md) | Peak Orchard | 8 | 186 | 12 | 21 | 10 | 7 | 15 | 186 | 71.32 | 14.0 |
| [P231-B](P231-B.md) | Peak Orchard | 8 | 178 | 12 | 17 | 14 | 7 | 16 | 178 | 71.38 | 14.0 |
| [P232-Core](P232-Core.md) | Vowel Compass | 6 | 168 | 11 | 16 | 13 | 6 | 15 | 168 | 70.32 | 13.0 |
| [P232-A](P232-A.md) | Vowel Compass | 8 | 188 | 12 | 21 | 10 | 7 | 15 | 188 | 71.32 | 14.0 |
| [P232-B](P232-B.md) | Vowel Compass | 8 | 183 | 11 | 18 | 11 | 7 | 15 | 183 | 70.38 | 13.0 |
| [P233-Core](P233-Core.md) | Noise Census | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P233-A](P233-A.md) | Noise Census | 8 | 186 | 12 | 21 | 10 | 7 | 15 | 186 | 71.32 | 14.0 |
| [P233-B](P233-B.md) | Noise Census | 8 | 178 | 12 | 17 | 14 | 7 | 16 | 178 | 71.38 | 14.0 |
| [P234-Core](P234-Core.md) | Missing Root | 7 | 180 | 12 | 20 | 11 | 7 | 15 | 180 | 71.32 | 14.0 |
| [P234-A](P234-A.md) | Missing Root | 9 | 195 | 13 | 23 | 12 | 7 | 15 | 195 | 72.32 | 15.0 |
| [P234-B](P234-B.md) | Missing Root | 9 | 188 | 12 | 21 | 10 | 7 | 16 | 188 | 71.38 | 14.0 |
| [P235-Core](P235-Core.md) | Chord Fossil | 7 | 178 | 12 | 17 | 14 | 7 | 15 | 178 | 71.32 | 14.0 |
| [P235-A](P235-A.md) | Chord Fossil | 9 | 190 | 12 | 20 | 11 | 7 | 15 | 190 | 71.32 | 14.0 |
| [P235-B](P235-B.md) | Chord Fossil | 9 | 186 | 12 | 18 | 13 | 7 | 16 | 186 | 71.38 | 14.0 |

[Application receipts](receipts.json) · [Actions and sources](traces.md) · [Calculations](engineering.md) · [Contracts](interfaces.json) · [Digest map](digests.json) · [Records](records.json) · [Recipes](recipes.json) · [Numerical checks](test.py)

Run from root with the pinned interpreter. Use build without the flag only to regenerate.

```sh
python3 -B -m prototype.C47.build --check
python3 -B -m prototype.C47.test
python3 prototype/shared/check.py --circuit C47
```
