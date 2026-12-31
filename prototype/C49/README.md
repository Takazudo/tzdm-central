# Numeric Oscillators

**Proposals only. Physical hold. Hardware, bench and listening NOT RUN.** Read one row per instrument. Both variations start from Core. Open counts identities with gaps beyond assembly. Route counts instances missing process approval. Rails are estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P241-Core](P241-Core.md) | Chord Braid | 7 | 175 | 12 | 16 | 15 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P241-A](P241-A.md) | Chord Braid | 9 | 190 | 12 | 20 | 11 | 7 | 15 | 190 | 71.38 | 14.0 |
| [P241-B](P241-B.md) | Chord Braid | 9 | 183 | 12 | 17 | 14 | 7 | 16 | 183 | 71.45 | 14.0 |
| [P242-Core](P242-Core.md) | Orbit Table | 8 | 184 | 12 | 19 | 12 | 7 | 15 | 184 | 71.38 | 14.0 |
| [P242-A](P242-A.md) | Orbit Table | 10 | 198 | 12 | 22 | 9 | 7 | 15 | 198 | 71.38 | 14.0 |
| [P242-B](P242-B.md) | Orbit Table | 10 | 192 | 12 | 20 | 11 | 7 | 16 | 192 | 71.45 | 14.0 |
| [P243-Core](P243-Core.md) | Binary Bloom | 6 | 170 | 12 | 15 | 16 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P243-A](P243-A.md) | Binary Bloom | 8 | 182 | 12 | 18 | 13 | 7 | 15 | 182 | 71.32 | 14.0 |
| [P243-B](P243-B.md) | Binary Bloom | 8 | 178 | 12 | 16 | 15 | 7 | 16 | 178 | 71.38 | 14.0 |
| [P244-Core](P244-Core.md) | Phase Treaty | 7 | 173 | 11 | 18 | 11 | 6 | 15 | 173 | 70.38 | 13.0 |
| [P244-A](P244-A.md) | Phase Treaty | 9 | 193 | 12 | 23 | 8 | 7 | 15 | 193 | 71.38 | 14.0 |
| [P244-B](P244-B.md) | Phase Treaty | 9 | 185 | 11 | 19 | 10 | 8 | 16 | 185 | 70.45 | 13.0 |
| [P245-Core](P245-Core.md) | Satellite FM | 7 | 175 | 12 | 16 | 15 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P245-A](P245-A.md) | Satellite FM | 9 | 192 | 12 | 20 | 11 | 7 | 15 | 192 | 71.38 | 14.0 |
| [P245-B](P245-B.md) | Satellite FM | 9 | 183 | 12 | 17 | 14 | 7 | 16 | 183 | 71.45 | 14.0 |

[Application receipts](receipts.json) · [Actions and sources](traces.md) · [Calculations](engineering.md) · [Contracts](interfaces.json) · [Digest map](digests.json) · [Records](records.json) · [Recipes](recipes.json) · [Numerical checks](test.py)

Run from root with the pinned interpreter. Use build without the flag only to regenerate.

```sh
python3 -B -m prototype.C49.build --check
python3 -B -m prototype.C49.test
python3 prototype/shared/check.py --circuit C49
```
