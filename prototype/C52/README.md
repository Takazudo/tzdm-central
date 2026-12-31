# Sound Memory

**Proposals only. Physical hold. Hardware, bench and listening NOT RUN.** Read one row per instrument. Both variations start from Core. Open counts identities with gaps beyond assembly. Route counts instances missing process approval. Rails are estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P256-Core](P256-Core.md) | Twin Convolver | 7 | 178 | 12 | 18 | 13 | 7 | 15 | 178 | 71.32 | 14.0 |
| [P256-A](P256-A.md) | Twin Convolver | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.32 | 14.0 |
| [P256-B](P256-B.md) | Twin Convolver | 9 | 186 | 12 | 19 | 12 | 7 | 16 | 186 | 71.38 | 14.0 |
| [P257-Core](P257-Core.md) | Residual Voice | 6 | 168 | 11 | 16 | 13 | 6 | 15 | 168 | 70.32 | 13.0 |
| [P257-A](P257-A.md) | Residual Voice | 8 | 187 | 12 | 20 | 11 | 7 | 15 | 187 | 71.32 | 14.0 |
| [P257-B](P257-B.md) | Residual Voice | 8 | 183 | 11 | 19 | 10 | 7 | 15 | 183 | 70.38 | 13.0 |
| [P258-Core](P258-Core.md) | Time Mosaic | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P258-A](P258-A.md) | Time Mosaic | 8 | 182 | 12 | 19 | 12 | 7 | 15 | 182 | 71.32 | 14.0 |
| [P258-B](P258-B.md) | Time Mosaic | 8 | 178 | 12 | 17 | 14 | 7 | 16 | 178 | 71.38 | 14.0 |
| [P259-Core](P259-Core.md) | Wave Dictionary | 7 | 176 | 12 | 17 | 14 | 7 | 15 | 176 | 71.32 | 14.0 |
| [P259-A](P259-A.md) | Wave Dictionary | 9 | 194 | 13 | 22 | 11 | 7 | 15 | 194 | 72.32 | 15.0 |
| [P259-B](P259-B.md) | Wave Dictionary | 9 | 184 | 12 | 18 | 13 | 7 | 16 | 184 | 71.38 | 14.0 |
| [P260-Core](P260-Core.md) | Difference Atlas | 8 | 188 | 12 | 22 | 9 | 7 | 15 | 188 | 71.32 | 14.0 |
| [P260-A](P260-A.md) | Difference Atlas | 10 | 203 | 13 | 25 | 10 | 7 | 15 | 203 | 72.32 | 15.0 |
| [P260-B](P260-B.md) | Difference Atlas | 10 | 196 | 12 | 23 | 8 | 7 | 16 | 196 | 71.38 | 14.0 |

[Application receipts](receipts.json) · [Actions and sources](traces.md) · [Calculations](engineering.md) · [Contracts](interfaces.json) · [Digest map](digests.json) · [Records](records.json) · [Recipes](recipes.json) · [Numerical checks](test.py)

Run from root with the pinned interpreter. Use build without the flag only to regenerate.

```sh
python3 -B -m prototype.C52.build --check
python3 -B -m prototype.C52.test
python3 prototype/shared/check.py --circuit C52
```
